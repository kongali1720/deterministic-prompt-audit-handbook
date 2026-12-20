import json
import sys
from pathlib import Path
from collections import Counter
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "schemas/prompt.schema.json").read_text())
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)

files = sorted((ROOT / "prompts").glob("*.json"))
if len(files) != 3:
    raise SystemExit(f"Expected 3 prompt catalogs, found {len(files)}")

all_ids = []
counts = Counter()

for path in files:
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    if errors:
        for error in errors:
            print(f"FAIL {path}: {error.message}")
        raise SystemExit(1)

    for item in data:
        all_ids.append(item["id"])
        counts[item["category"]] += 1

if len(all_ids) != 25:
    raise SystemExit(f"Expected 25 prompts, found {len(all_ids)}")

if len(all_ids) != len(set(all_ids)):
    raise SystemExit("Duplicate prompt identifiers found")

expected = {
    "backend": 9,
    "sql-auditing": 8,
    "financial-close": 8
}

if dict(counts) != expected:
    raise SystemExit(f"Category mismatch: {dict(counts)}")

print("PROMPT CATALOG VALIDATION PASSED")
print(f"Total prompts: {len(all_ids)}")
for category, count in sorted(counts.items()):
    print(f"{category}: {count}")
