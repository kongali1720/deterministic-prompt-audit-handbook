# Independent Reviewer Quickstart

Thank you for considering a review of this repository.

## 1. Select a review scope

Choose one or more areas:

- Backend engineering prompts.
- SQL and database auditing.
- Financial close and consolidation.
- JSON Schema and catalog structure.
- Evaluation methodology and synthetic fixtures.
- Security, privacy and reproducibility.

## 2. Record the revision

Record the exact commit SHA reviewed. Do not report findings against
an unspecified moving branch.

## 3. Reproduce local validation

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt

python3 scripts/validate_catalogs.py
python3 scripts/validate_evaluations.py
python3 -m unittest discover -s tests -v
python3 scripts/check_release_readiness.py
git diff --check
```

## 4. Submit evidence-based findings

Each finding should include severity, affected file, evidence,
reproduction steps, expected behavior and recommended remediation.

## 5. Publish only with permission

Reviewer name, affiliation and report attribution must not be published
without permission. Do not include confidential information.

The synthetic fixtures are not production benchmark results.
A review is not a certification or professional audit opinion.
