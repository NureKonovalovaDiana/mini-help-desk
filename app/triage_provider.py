from collections import deque
from typing import Protocol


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
