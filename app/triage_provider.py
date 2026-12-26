import json
from collections import deque
from typing import Protocol

from app.triage import RuleBasedClassifier


class ProviderUnavailable(Exception):
    pass


class LLMProvider(Protocol):
    def generate(self, prompt: str) -> str:
        ...


class MockLLM:
    def __init__(
        self,
        responses: list[str | Exception] | None = None,
    ):
        self.responses = deque(responses or [])
        self.prompts: list[str] = []
        self.calls = 0

    def generate(self, prompt: str) -> str:
        self.calls += 1
        self.prompts.append(prompt)

        if not self.responses:
            raise ProviderUnavailable(
                "No mock response configured"
            )

        response = self.responses.popleft()

        if isinstance(response, Exception):
            raise response

        return response


class DemoMockLLM:
    def __init__(self, agent=False):
        self.agent = agent
        self.classifier = RuleBasedClassifier()

    def generate(self, prompt: str) -> str:
        context = json.loads(
            prompt[prompt.index("{"):]
        )

        suggestion = self.classifier.classify(
            context["title"],
            context["description"],
        )

        if not self.agent:
            return suggestion.model_dump_json()

        if (
            "card" not in context
            and suggestion.category == "account"
        ):
            return json.dumps({
                "action": "lookup_card",
                "card_id": "C-ACCOUNT",
            })

        return json.dumps(
            {
                "action": "finish",
                "suggestion": suggestion.model_dump(),
            },
            ensure_ascii=False,
        )
