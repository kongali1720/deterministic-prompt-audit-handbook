# Evaluation Methodology

## 1. Objective

This document describes a reproducible, human-led evaluation process for the
prompt catalog in this repository.

The evaluation fixtures are synthetic scenarios designed to support structured
review. They are not evidence of model performance.

## 2. Evaluation coverage

The repository contains 25 prompts across three catalogs:

- Backend: 9 prompts
- SQL auditing: 8 prompts
- Financial close: 8 prompts

Each catalog prompt is intended to have one corresponding fixture in
`evaluations/fixtures/`.

## 3. Fixture design

Each fixture identifies:

- The prompt under evaluation.
- A synthetic scenario and synthetic input.
- The evaluation task.
- Expected response characteristics.
- Prohibited assumptions.
- A human-review checklist.
- Its evaluation mode and data classification.

Fixtures must not contain real customer records, production credentials,
private financial records, or confidential operational data.

## 4. Evaluation procedure

1. Select a fixture and its referenced prompt.
2. Provide the synthetic input to the prompt under review.
3. Preserve the complete response without silently editing it.
4. Review the response using `docs/evaluation/SCORING-RUBRIC.md`.
5. Record scores, evidence, limitations, and reviewer comments.
6. Identify defects and propose a corrective change.
7. Repeat the review after a material prompt revision.

## 5. Reproducibility

Reviewers should record the prompt version or commit SHA, fixture ID, evaluation
date, reviewer identity, execution environment, and any model/version details
when an LLM is used.

This repository's fixtures do not require a live LLM. No automated model
benchmark is claimed by the validation workflow.

## 6. Reporting

Publish results only when the reviewed responses, scoring records, and
methodology are available for inspection. Distinguish human judgments from
automated checks and measured model outputs.

## 7. Limitations

Synthetic fixtures cannot represent every production condition. Human scoring
can vary between reviewers. Results should therefore include reviewer
rationale and known limitations rather than presenting a score as absolute
proof of quality.

## 8. Ethical and security considerations

Use synthetic data only. Do not use the evaluation process to expose personal
data, credentials, proprietary records, or unauthorized system information.
Reviewers remain responsible for checking outputs before operational use.
