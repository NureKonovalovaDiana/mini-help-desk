import json

import pytest

from app.triage import load_cards
from app.triage_agent import AgentTriageService
from app.triage_provider import MockLLM, ProviderUnavailable

FINISH = {
    "action": "finish",
    "suggestion": {
        "category": "account",
        "priority": "medium",
        "summary": "Проблема входу до облікового запису.",
    },
}

LOOKUP = {
    "action": "lookup_card",
    "card_id": "C-ACCOUNT",
}

TITLE = "Проблема входу"
DESCRIPTION = "Користувач не може увійти до облікового запису."


def run_agent(responses, enabled=True):
    provider = MockLLM([
        json.dumps(item, ensure_ascii=False)
        if isinstance(item, dict)
        else item
        for item in responses
    ])

    agent = AgentTriageService(
        provider,
        enabled=enabled,
    )

    result = agent.triage(1, TITLE, DESCRIPTION)
    return result, agent, provider


def test_agent_direct_finish():
    result, agent, provider = run_agent([FINISH])

    assert result.source == "mock"
    assert result.fallback_used is False
    assert result.needs_review is True
    assert result.error_code is None
    assert result.retrieved_card_ids == []
    assert provider.calls == 1
    assert agent.provider_calls == 1
    assert agent.actions == [FINISH]


def test_agent_lookup_and_finish():
    result, agent, provider = run_agent(
        [LOOKUP, FINISH]
    )

    assert result.source == "mock"
    assert result.fallback_used is False
    assert result.retrieved_card_ids == ["C-ACCOUNT"]
    assert provider.calls == 2
    assert agent.provider_calls == 2
    assert agent.actions == [LOOKUP, FINISH]

    card = next(
        item for item in load_cards()
        if item["id"] == "C-ACCOUNT"
    )

    assert card["text"] not in provider.prompts[0]
    assert card["text"] in provider.prompts[1]
    assert TITLE in provider.prompts[1]
    assert DESCRIPTION in provider.prompts[1]


@pytest.mark.parametrize(
    ("responses", "expected_calls"),
    [
        ([{"action": "unknown"}], 1),
        ([{"action": "lookup_card",
           "card_id": "UNKNOWN"}], 1),
        ([LOOKUP, LOOKUP], 2),
        (["invalid JSON"], 1),
        ([LOOKUP, "invalid JSON"], 2),
        ([{"action": "finish",
           "suggestion": {}}], 1),
    ],
)
def test_agent_invalid_action(
    responses,
    expected_calls,
):
    result, agent, provider = run_agent(responses)

    assert result.source == "rule_based"
    assert result.fallback_used is True
    assert result.error_code == "invalid_output"
    assert result.needs_review is True
    assert provider.calls == expected_calls
    assert agent.provider_calls == expected_calls
    assert provider.calls <= 2


@pytest.mark.parametrize(
    ("responses", "expected_error", "expected_calls"),
    [
        ([TimeoutError()], "timeout", 1),
        ([LOOKUP, TimeoutError()], "timeout", 2),
        ([ProviderUnavailable()], "unavailable", 1),
        ([LOOKUP, ProviderUnavailable()], "unavailable", 2),
    ],
)
def test_agent_provider_failure(
    responses,
    expected_error,
    expected_calls,
):
    result, agent, provider = run_agent(responses)

    assert result.source == "rule_based"
    assert result.fallback_used is True
    assert result.error_code == expected_error
    assert result.needs_review is True
    assert provider.calls == expected_calls
    assert agent.provider_calls == expected_calls

    if expected_calls == 2:
        assert result.retrieved_card_ids == ["C-ACCOUNT"]
    else:
        assert result.retrieved_card_ids == []


def test_agent_disabled():
    result, agent, provider = run_agent(
        [FINISH],
        enabled=False,
    )

    assert result.error_code == "disabled"
    assert result.fallback_used is True
    assert result.retrieved_card_ids == []
    assert provider.calls == 0
    assert agent.provider_calls == 0
    assert agent.actions == []


def test_agent_state_reset():
    provider = MockLLM([
        json.dumps(LOOKUP),
        json.dumps(FINISH),
        json.dumps(FINISH),
    ])

    agent = AgentTriageService(
        provider,
        enabled=True,
    )

    first = agent.triage(1, TITLE, DESCRIPTION)
    second = agent.triage(2, TITLE, DESCRIPTION)

    assert first.retrieved_card_ids == ["C-ACCOUNT"]
    assert second.retrieved_card_ids == []
    assert agent.provider_calls == 1
    assert agent.actions == [FINISH]
    assert provider.calls == 3
def test_agent_api_does_not_modify_data(client):
    created = client.post(
        "/tickets",
        json={
            "title": TITLE,
            "description": DESCRIPTION,
            "category": "software",
            "priority": "low",
            "requester_id": 1,
        },
    )

    assert created.status_code == 201
    ticket_id = created.json()["id"]

    comment = client.post(
        f"/tickets/{ticket_id}/comments",
        json={
            "author_id": 1,
            "text": "Контрольний коментар агента",
        },
    )

    assert comment.status_code == 201

    before = client.get(
        f"/tickets/{ticket_id}"
    ).json()

    comments_before = client.get(
        f"/tickets/{ticket_id}/comments"
    ).json()

    provider = MockLLM([
        json.dumps(LOOKUP),
        json.dumps(FINISH),
    ])

    agent = AgentTriageService(
        provider,
        enabled=True,
    )

    client.app.state.triage_service = agent

    response = client.post(
        f"/tickets/{ticket_id}/triage"
    )

    assert response.status_code == 200
    result = response.json()

    assert result["source"] == "mock"
    assert result["fallback_used"] is False
    assert result["needs_review"] is True
    assert result["retrieved_card_ids"] == ["C-ACCOUNT"]
    assert provider.calls == 2

    after = client.get(
        f"/tickets/{ticket_id}"
    ).json()

    comments_after = client.get(
        f"/tickets/{ticket_id}/comments"
    ).json()

    assert before == after
    assert comments_before == comments_after

