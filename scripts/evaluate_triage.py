import json
from pathlib import Path
from statistics import median

from app.triage import (
    PROMPT_VERSION,
    RuleBasedClassifier,
    retrieve_cards,
)
from app.triage_provider import MockLLM
from app.triage_service import TriageService

DATA_PATH = Path("data/triage-test.jsonl")
REPORT_DIR = Path("reports/lr4")

classifier = RuleBasedClassifier()

cases = [
    json.loads(line)
    for line in DATA_PATH.read_text(
        encoding="utf-8"
    ).splitlines()
    if line.strip()
]

assert len(cases) == 20

REPORT_DIR.mkdir(parents=True, exist_ok=True)

all_metrics = {}

for mode in ("disabled", "mock"):
    records = []

    for index, case in enumerate(cases, start=1):
        title = case["title"]
        description = case["description"]

        selected_ids = [
            card["id"]
            for card in retrieve_cards(
                title, description
            )
        ]

        provider = None

        if mode == "mock":
            suggestion = classifier.classify(
                title, description
            )

            provider = MockLLM([
                suggestion.model_dump_json()
            ])

        service = TriageService(
            provider=provider,
            enabled=(mode == "mock"),
        )

        result = service.triage(
            index, title, description
        )

        expected_category = case["expected_category"]
        expected_priority = case["expected_priority"]

        category_correct = (
            result.suggestion.category
            == expected_category
        )

        priority_correct = (
            result.suggestion.priority
            == expected_priority
        )

        expected_card = (
            f"C-{expected_category.upper()}"
        )

        record = {
            "run_id": f"lr4-initial-{mode}",
            "id": case["id"],
            "mode": mode,
            "provider": (
                "MockLLM" if provider else "none"
            ),
            "model": None,
            "prompt_version": PROMPT_VERSION,
            "expected_category": expected_category,
            "expected_priority": expected_priority,
            "category": result.suggestion.category,
            "priority": result.suggestion.priority,
            "category_correct": category_correct,
            "priority_correct": priority_correct,
            "joint_correct": (
                category_correct and priority_correct
            ),
            "summary": result.suggestion.summary,
            "source": result.source,
            "raw_valid": (
                not result.fallback_used
                if provider else None
            ),
            "fallback_used": result.fallback_used,
            "error_code": result.error_code,
            "needs_review": result.needs_review,
            "provider_calls": (
                provider.calls if provider else 0
            ),
            "selected_card_ids": selected_ids,
            "retrieved_card_ids": (
                result.retrieved_card_ids
            ),
            "hit_at_2": expected_card in selected_ids,
            "latency_ms": result.latency_ms,
        }

        records.append(record)

        status = (
            "PASS" if record["joint_correct"]
            else "MISMATCH"
        )

        print(
            f"{mode} | {case['id']} | "
            f"{record['category']}/"
            f"{record['priority']} | "
            f"expected={expected_category}/"
            f"{expected_priority} | {status}"
        )

    total = len(records)

    calls = sum(
        item["provider_calls"]
        for item in records
    )

    latencies = [
        item["latency_ms"]
        for item in records
    ]

    metrics = {
        "total": total,
        "category_accuracy": sum(
            item["category_correct"]
            for item in records
        ) / total,
        "priority_accuracy": sum(
            item["priority_correct"]
            for item in records
        ) / total,
        "joint_accuracy": sum(
            item["joint_correct"]
            for item in records
        ) / total,
        "hit_at_2": sum(
            item["hit_at_2"]
            for item in records
        ) / total,
        "valid_response_rate": (
            sum(
                item["raw_valid"] is True
                for item in records
            ) / calls
            if calls else None
        ),
        "fallback_rate": sum(
            item["fallback_used"]
            for item in records
        ) / total,
        "provider_calls": calls,
        "median_latency_ms": median(latencies),
        "max_latency_ms": max(latencies),
    }

    output_path = (
        REPORT_DIR / f"evaluation-{mode}.jsonl"
    )

    output_path.write_text(
        "\n".join(
            json.dumps(item, ensure_ascii=False)
            for item in records
        ) + "\n",
        encoding="utf-8",
    )

    all_metrics[mode] = metrics

    print(f"\nMETRICS: {mode}")

    for key, value in metrics.items():
        if key.endswith("_accuracy") or key in {
            "hit_at_2",
            "valid_response_rate",
            "fallback_rate",
        }:
            formatted = (
                f"{value:.2%}"
                if value is not None
                else "N/A"
            )
        else:
            formatted = str(value)

        print(f"{key}: {formatted}")

    print()

metrics_path = REPORT_DIR / "metrics.json"

metrics_path.write_text(
    json.dumps(
        all_metrics,
        ensure_ascii=False,
        indent=2,
    ) + "\n",
    encoding="utf-8",
)

print(f"Saved metrics: {metrics_path}")