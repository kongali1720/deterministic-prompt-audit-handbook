#!/usr/bin/env python3
"""Validate synthetic evaluation fixtures against the prompt catalogs."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DIR = ROOT / "evaluations" / "fixtures"
CATALOG_DIR = ROOT / "prompts"

REQUIRED_FIELDS = {
    "fixture_id",
    "prompt_id",
    "category",
    "title",
    "scenario",
    "synthetic_input",
    "evaluation_task",
    "expected_characteristics",
    "prohibited_assumptions",
    "human_review_checklist",
    "evaluation_mode",
    "data_classification",
    "requires_live_llm",
    "notes",
}


def fail(message):
    print(f"[ERROR] {message}", file=sys.stderr)
    return False


def main():
    if not FIXTURE_DIR.is_dir():
        return 1 if fail("Fixture directory does not exist.") else 1

    catalogs = sorted(CATALOG_DIR.glob("*.json"))
    if len(catalogs) != 3:
        return 1 if fail(f"Expected 3 prompt catalogs, found {len(catalogs)}.") else 1

    prompt_ids = set()
    for path in catalogs:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return 1 if fail(f"Cannot read {path.name}: {exc}") else 1

        prompts = data if isinstance(data, list) else data.get("prompts", [])
        for prompt in prompts:
            if not isinstance(prompt, dict) or not prompt.get("id"):
                return 1 if fail(f"Invalid prompt entry in {path.name}.") else 1
            prompt_ids.add(prompt["id"])

    files = sorted(FIXTURE_DIR.glob("*.json"))
    if len(files) != 25:
        return 1 if fail(f"Expected 25 fixture JSON files, found {len(files)}.") else 1

    seen_fixture_ids = set()
    seen_prompt_ids = set()
    errors = []

    for path in files:
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue

        if not isinstance(item, dict):
            errors.append(f"{path.name}: root must be a JSON object")
            continue

        missing = REQUIRED_FIELDS - item.keys()
        if missing:
            errors.append(f"{path.name}: missing fields {sorted(missing)}")
            continue

        fixture_id = item["fixture_id"]
        prompt_id = item["prompt_id"]

        if not isinstance(fixture_id, str) or not fixture_id.strip():
            errors.append(f"{path.name}: fixture_id must be a non-empty string")
        elif fixture_id in seen_fixture_ids:
            errors.append(f"{path.name}: duplicate fixture_id {fixture_id}")
        else:
            seen_fixture_ids.add(fixture_id)

        if prompt_id not in prompt_ids:
            errors.append(f"{path.name}: unknown prompt_id {prompt_id}")
        elif prompt_id in seen_prompt_ids:
            errors.append(f"{path.name}: duplicate fixture for prompt_id {prompt_id}")
        else:
            seen_prompt_ids.add(prompt_id)

        for field in ("expected_characteristics", "prohibited_assumptions",
                      "human_review_checklist"):
            if not isinstance(item[field], list) or not item[field]:
                errors.append(f"{path.name}: {field} must be a non-empty list")

        for field in ("title", "scenario", "evaluation_task"):
            if not isinstance(item[field], str) or not item[field].strip():
                errors.append(f"{path.name}: {field} must be a non-empty string")

        synthetic_input = item["synthetic_input"]
        if not isinstance(synthetic_input, dict) or not synthetic_input:
            errors.append(
                f"{path.name}: synthetic_input must be a non-empty JSON object"
            )
        else:
            if synthetic_input.get("dataset") != "synthetic-only":
                errors.append(
                    f"{path.name}: synthetic_input.dataset must be synthetic-only"
                )
            if not isinstance(synthetic_input.get("records"), list):
                errors.append(
                    f"{path.name}: synthetic_input.records must be a list"
                )

        if item["evaluation_mode"] != "manual_review":
            errors.append(f"{path.name}: evaluation_mode must be manual_review")

        if item["data_classification"] != "synthetic":
            errors.append(f"{path.name}: data_classification must be synthetic")

        if item["requires_live_llm"] is not False:
            errors.append(f"{path.name}: requires_live_llm must be false")

    missing_prompts = prompt_ids - seen_prompt_ids
    if missing_prompts:
        errors.append(f"Prompts without fixtures: {sorted(missing_prompts)}")

    if errors:
        for error in errors:
            print(f"[ERROR] {error}", file=sys.stderr)
        return 1

    print(f"[OK] Validated {len(files)} synthetic fixtures.")
    print(f"[OK] Every one of {len(prompt_ids)} catalog prompts has a fixture.")
    print("[OK] Fixture IDs are unique; no live LLM evaluation is required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
