import json

import pytest

from app.triage_provider import MockLLM, ProviderUnavailable
from app.triage_service import TriageService

TITLE = "Зміщення іконки"
DESCRIPTION = "Іконка зміщена на один піксель. Усі дії працюють."

VALID = {
    "category": "frontend",
    "priority": "low",
    "summary": "Зміщення іконки інтерфейсу.",
}


def run_triage(response, enabled=True):
    provider = MockLLM([response])
    service = TriageService(provider, enabled=enabled)
    result = service.triage(1, TITLE, DESCRIPTION)
    return result, provider


def test_triage_valid_response():
    result, provider = run_triage(json.dumps(VALID))

    assert result.suggestion.model_dump() == VALID
    assert result.source == "mock"
    assert result.fallback_used is False
    assert result.error_code is None
    assert result.needs_review is True
    assert result.latency_ms >= 0
    assert provider.calls == 1


@pytest.mark.parametrize(
    "raw",
    [
        "Plain text",
        "```json\n" + json.dumps(VALID) + "\n```",
        '{"category":',
        json.dumps({**VALID, "category": "unknown"}),
        json.dumps({**VALID, "priority": "critical"}),
        json.dumps({**VALID, "execute": "command"}),
        json.dumps({**VALID, "source": "llm"}),
        json.dumps({**VALID, "summary": 123}),
        json.dumps({**VALID, "summary": ""}),
        json.dumps({**VALID, "summary": "   "}),
        json.dumps({**VALID, "summary": "а" * 161}),
        json.dumps(
            {**VALID, "summary": "а" * 2100},
            ensure_ascii=False,
        ),
        json.dumps(["frontend", "low"]),
        json.dumps({"category": "frontend"}),
    ],
)
def test_triage_invalid_output(raw):
    result, provider = run_triage(raw)

    assert result.source == "rule_based"
    assert result.fallback_used is True
    assert result.error_code == "invalid_output"
    assert result.suggestion.category == "frontend"
    assert result.suggestion.priority == "low"
    assert result.needs_review is True
    assert provider.calls == 1


@pytest.mark.parametrize(
    ("error", "expected"),
    [
        (TimeoutError(), "timeout"),
        (ProviderUnavailable(), "unavailable"),
    ],
)
def test_triage_provider_failure(error, expected):
    result, provider = run_triage(error)

    assert result.source == "rule_based"
    assert result.fallback_used is True
    assert result.error_code == expected
    assert result.needs_review is True
    assert provider.calls == 1


def test_triage_disabled():
    result, provider = run_triage(
        json.dumps(VALID),
        enabled=False,
    )

    assert result.source == "rule_based"
    assert result.fallback_used is True
    assert result.error_code == "disabled"
    assert result.retrieved_card_ids == []
    assert provider.calls == 0
    assert provider.prompts == []


def test_triage_retrieved_cards_in_prompt():
    result, provider = run_triage(json.dumps(VALID))

    assert result.retrieved_card_ids == ["C-FRONTEND"]
    assert len(provider.prompts) == 1
    assert "C-FRONTEND" in provider.prompts[0]
    assert "Проблеми вигляду" in provider.prompts[0]
    assert TITLE in provider.prompts[0]
    assert DESCRIPTION in provider.prompts[0]


def test_triage_valid_but_incorrect_labels():
    response = {
        **VALID,
        "category": "account",
        "priority": "high",
    }

    result, provider = run_triage(json.dumps(response))

    assert result.suggestion.category == "account"
    assert result.suggestion.priority == "high"
    assert result.source == "mock"
    assert result.fallback_used is False
    assert result.needs_review is True
    assert provider.calls == 1
