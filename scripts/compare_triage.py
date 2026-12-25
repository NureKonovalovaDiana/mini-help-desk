import json
from pathlib import Path

from app.triage import RuleBasedClassifier, load_cards
from app.triage_agent import AgentTriageService
from app.triage_provider import MockLLM
from app.triage_service import TriageService

DATA_PATH = Path("data/triage-test.jsonl")
OUTPUT_PATH = Path("reports/lr4/agent-comparison.jsonl")

classifier = RuleBasedClassifier()

cases = [
    json.loads(line)
    for line in DATA_PATH.read_text(
        encoding="utf-8"
    ).splitlines()
    if line.strip()
]

records = []

for case in cases:
    if case["id"] not in {"TRI-03", "TRI-13"}:
        continue

    title = case["title"]
    description = case["description"]

    suggestion = classifier.classify(
        title, description
    ).model_dump()

    finish = {
        "action": "finish",
        "suggestion": suggestion,
    }

    agent_responses = [finish]

    if case["id"] == "TRI-13":
        agent_responses.insert(
            0,
            {
                "action": "lookup_card",
                "card_id": "C-ACCOUNT",
            },
        )

    for mode in ("baseline", "agent"):
        if mode == "baseline":
            provider = MockLLM([
                json.dumps(
                    suggestion,
                    ensure_ascii=False,
                )
            ])

            service = TriageService(
                provider,
                enabled=True,
            )

        else:
            provider = MockLLM([
                json.dumps(
                    item,
                    ensure_ascii=False,
                )
                for item in agent_responses
            ])

            service = AgentTriageService(
                provider,
                enabled=True,
            )

        result = service.triage(
            1, title, description
        )

        card = next(
            item for item in load_cards()
            if item["id"] == "C-ACCOUNT"
        )

        record = {
            "id": case["id"],
            "mode": mode,
            "provider": "MockLLM",
            "expected_category": case["expected_category"],
            "expected_priority": case["expected_priority"],
            "category": result.suggestion.category,
            "priority": result.suggestion.priority,
            "summary": result.suggestion.summary,
            "source": result.source,
            "fallback_used": result.fallback_used,
            "error_code": result.error_code,
            "needs_review": result.needs_review,
            "provider_calls": provider.calls,
            "retrieved_card_ids": result.retrieved_card_ids,
            "card_count": len(result.retrieved_card_ids),
            "actions": getattr(service, "actions", []),
            "latency_ms": result.latency_ms,
            "account_card_in_first_prompt": (
                card["text"] in provider.prompts[0]
            ),
            "account_card_in_second_prompt": (
                len(provider.prompts) == 2
                and card["text"] in provider.prompts[1]
            ),
        }

        records.append(record)

        print(
            f"{case['id']} | {mode} | "
            f"{record['category']}/{record['priority']} | "
            f"calls={provider.calls} | "
            f"cards={result.retrieved_card_ids} | "
            f"fallback={result.fallback_used} | "
            f"{result.latency_ms} ms"
        )

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True,
)

OUTPUT_PATH.write_text(
    "\n".join(
        json.dumps(record, ensure_ascii=False)
        for record in records
    ) + "\n",
    encoding="utf-8",
)

print(f"\nSaved: {OUTPUT_PATH}")
print(f"Total records: {len(records)}")
