#!/usr/bin/env python3
"""Conservative structural readiness checks for the v1.0.0 release.

This tool never treats templates, maintainer statements, or synthetic
fixtures as evidence of completed independent external review.
"""

from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "CHANGELOG.md",
    "requirements-dev.txt",
    "schemas/prompt.schema.json",
    "scripts/validate_catalogs.py",
    "scripts/validate_evaluations.py",
    "docs/review/EXTERNAL-REVIEW-GUIDE.md",
    "docs/review/REVIEW-CHECKLIST.md",
    "docs/review/REVIEW-RECORD-TEMPLATE.md",
    "docs/release/RELEASE-CHECKLIST.md",
]

def check_repository():
    checks = []

    for relative in REQUIRED_FILES:
        checks.append({
            "name": f"Required file: {relative}",
            "passed": (ROOT / relative).is_file(),
        })

    workflow_dir = ROOT / ".github" / "workflows"
    workflows = (
        list(workflow_dir.glob("*.yml"))
        + list(workflow_dir.glob("*.yaml"))
    ) if workflow_dir.is_dir() else []

    checks.append({
        "name": "GitHub Actions workflow exists",
        "passed": bool(workflows),
    })

    review_dir = ROOT / "docs" / "review" / "records"
    actual_records = []

    if review_dir.is_dir():
        for path in review_dir.glob("*.md"):
            if path.name.upper() in {
                "README.MD",
                "TEMPLATE.MD",
                "REVIEW-RECORD-TEMPLATE.MD",
            }:
                continue

            content = path.read_text(encoding="utf-8")
            required_evidence = [
                "Reviewer:",
                "Review date:",
                "Commit SHA:",
                "Review outcome:",
            ]

            if all(item in content for item in required_evidence):
                actual_records.append(path)

    checks.append({
        "name": "Independent review evidence record exists",
        "passed": bool(actual_records),
        "evidence": [str(p.relative_to(ROOT)) for p in actual_records],
    })

    return checks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Return non-zero if any release gate remains incomplete.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print machine-readable JSON.",
    )
    args = parser.parse_args()

    checks = check_repository()
    passed = sum(bool(item["passed"]) for item in checks)
    total = len(checks)

    report = {
        "project": "Deterministic Prompt Audit Handbook",
        "target_version": "1.0.0",
        "structural_checks_passed": passed,
        "structural_checks_total": total,
        "checks": checks,
        "external_review_completed": any(
            item["name"] == "Independent review evidence record exists"
            and item["passed"]
            for item in checks
        ),
        "release_authorized": False,
        "note": (
            "Structural checks are not a substitute for successful CI, "
            "independent review, maintainer approval, or release verification."
        ),
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("\n=== RELEASE READINESS REPORT ===")
        for item in checks:
            status = "PASS" if item["passed"] else "PENDING"
            print(f"[{status}] {item['name']}")

        print(f"\nStructural checks: {passed}/{total}")
        print("External review: "
              + ("EVIDENCE FOUND" if report["external_review_completed"]
                 else "PENDING"))
        print("v1.0.0 release authorization: NOT GRANTED")
        print(report["note"])

    if args.strict and passed != total:
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
