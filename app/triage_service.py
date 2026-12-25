from time import perf_counter
from typing import Literal

from pydantic import BaseModel

from app.triage import (
    RuleBasedClassifier,
    Suggestion,
    build_prompt,
    retrieve_cards,
    validate_response,
)
from app.triage_provider import LLMProvider, ProviderUnavailable

ErrorCode = Literal[
    "disabled", "timeout", "invalid_output", "unavailable"
]


class TriageResult(BaseModel):
    ticket_id: int
    suggestion: Suggestion
    source: Literal["rule_based", "mock", "llm"]
    fallback_used: bool
    error_code: ErrorCode | None
    needs_review: Literal[True] = True
    retrieved_card_ids: list[str]
    latency_ms: float


class TriageService:
    def __init__(
        self,
        provider: LLMProvider | None = None,
        enabled: bool = False,
        provider_source: Literal["mock", "llm"] = "mock",
    ):
        self.provider = provider
        self.enabled = enabled
        self.provider_source = provider_source
        self.classifier = RuleBasedClassifier()

    def triage(
        self,
        ticket_id: int,
        title: str,
        description: str,
    ) -> TriageResult:
        started = perf_counter()
        retrieved_ids = []
        error_code: ErrorCode | None = None
        suggestion = None
        source = "rule_based"

        if not self.enabled:
            error_code = "disabled"

        elif self.provider is None:
            error_code = "unavailable"

        else:
            cards = retrieve_cards(title, description)
            prompt = build_prompt(title, description, cards)
            retrieved_ids = [card["id"] for card in cards]

            try:
                raw = self.provider.generate(prompt)
                suggestion = validate_response(raw)
                source = self.provider_source

            except TimeoutError:
                error_code = "timeout"

            except ProviderUnavailable:
                error_code = "unavailable"

            except (ValueError, TypeError):
                error_code = "invalid_output"

        fallback_used = suggestion is None

        if fallback_used:
            suggestion = self.classifier.classify(
                title, description
            )

        return TriageResult(
            ticket_id=ticket_id,
            suggestion=suggestion,
            source=source,
            fallback_used=fallback_used,
            error_code=error_code,
            retrieved_card_ids=retrieved_ids,
            latency_ms=round(
                (perf_counter() - started) * 1000, 3
            ),
        )
