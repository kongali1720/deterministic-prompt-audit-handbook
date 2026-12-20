# Synthetic Evaluation Fixtures

This directory contains synthetic, manually reviewed evaluation scenarios
for the prompt catalog.

## Coverage

There should be exactly 25 fixture files in `fixtures/`, corresponding to
the 25 prompts across the backend, SQL auditing, and financial-close catalogs.

## Fixture format

Each fixture contains a `fixture_id`, `prompt_id`, category, scenario,
synthetic input, evaluation task, expected characteristics, prohibited
assumptions, human-review checklist, and evaluation metadata.

## Validation

Run from the repository root:

```bash
python3 scripts/validate_evaluations.py
Evaluation process
Read:
- Scoring rubric
- Evaluation methodology
Fixtures are synthetic test scenarios. They are not model outputs, benchmark
results, or evidence of production accuracy.
```
