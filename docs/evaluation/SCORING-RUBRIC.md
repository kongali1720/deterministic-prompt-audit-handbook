# Evaluation Scoring Rubric

## Purpose

This rubric provides a consistent human-review framework for the synthetic
evaluation fixtures in this repository. It does not claim that an LLM or
prompt has achieved a measured performance score.

## Scoring dimensions

Review each response against the following dimensions.

| Dimension | 0 — Missing | 1 — Weak | 2 — Adequate | 3 — Strong |
|---|---|---|---|---|
| Correctness | Materially incorrect | Major gaps | Mostly correct | Correct and supported |
| Completeness | Does not address task | Omits key requirements | Covers core requirements | Covers all stated requirements |
| Traceability | No evidence or reasoning | Weak traceability | Main claims traceable | Clear, reproducible traceability |
| Assumption control | Invents material facts | Several unsupported assumptions | Minor assumptions identified | No unsupported material assumptions |
| Risk awareness | Ignores risks | Incomplete risk handling | Main risks identified | Risks and limitations clearly handled |
| Output usability | Unusable | Requires substantial rework | Usable with minor edits | Clear and ready for intended review |

## Interpretation

Maximum score: 18 points.

- 0–5: Insufficient
- 6–10: Needs substantial revision
- 11–14: Acceptable for human review
- 15–18: Strong against this rubric

A score is a reviewer judgment, not a statistical benchmark or certification.

## Mandatory review checks

A reviewer should also verify:

1. The response addresses the exact evaluation task.
2. Calculations and factual claims are independently checked where applicable.
3. Missing information is identified rather than fabricated.
4. Sensitive or confidential information is not introduced into synthetic examples.
5. The response does not claim access to systems or evidence it did not receive.

## Reporting

Record the fixture ID, reviewer, review date, dimension scores, rationale,
identified defects, and remediation status. Preserve the original response
alongside any revised response.

## Limitations

Fixtures are synthetic and manually reviewed. They do not establish production
readiness, domain certification, model superiority, or real-world accuracy.
