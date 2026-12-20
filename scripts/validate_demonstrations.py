#!/usr/bin/env python3

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = {
    "docs/demonstrations/README.md": [
        "synthetic",
        "Limitations",
        "Backend Architecture Review",
        "SQL Ledger Audit",
        "Financial Close Reconciliation",
    ],
    "docs/community/RESEARCH-AND-CITATION-GUIDE.md": [
        "Citation requirements",
        "Reproducibility",
    ],
    "docs/community/FEEDBACK-LIFECYCLE.md": [
        "Submission",
        "Assessment",
        "Transparency",
    ],
    "docs/community/INDEPENDENT-REVIEW-OUTREACH-TRACKER.md": [
        "Not contacted",
        "Evidence requirements",
    ],
    "examples/demonstrations/backend-architecture-review.md": [
        "Synthetic scenario",
        "Limitations",
    ],
    "examples/demonstrations/sql-ledger-audit.md": [
        "Synthetic scenario",
        "Limitations",
    ],
    "examples/demonstrations/financial-close-reconciliation.md": [
        "Synthetic scenario",
        "Limitations",
    ],
}


def main():
    errors = []

    for filename, terms in REQUIRED.items():
        path = ROOT / filename

        if not path.is_file():
            errors.append(f"Missing file: {filename}")
            continue

        content = path.read_text(encoding="utf-8")

        if not content.strip():
            errors.append(f"Empty file: {filename}")
            continue

        for term in terms:
            if term.casefold() not in content.casefold():
                errors.append(f"{filename}: missing {term!r}")

    if errors:
        print("Demonstration validation FAILED:")
        for error in errors:
            print("-", error)
        return 1

    print(f"Demonstration validation PASSED: {len(REQUIRED)} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
