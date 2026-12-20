# External Review Guide

## Purpose

This guide defines a transparent process for independent review of the
Deterministic Prompt Audit Handbook.

The project contains deterministic prompt catalogs for:
- Backend engineering.
- SQL and database auditing.
- Financial close and consolidation.

The review evaluates documentation quality, technical soundness,
reproducibility, safety, and limitations.

## Reviewer Independence

Reviewers should:
- Have relevant experience in the domain they review.
- Disclose material conflicts of interest.
- Review the actual repository contents.
- Provide evidence for significant findings.
- Distinguish observed defects from recommendations.
- Avoid endorsing claims that were not independently tested.

Project authors and maintainers must not represent their own review
as independent external validation.

## Review Scope

Reviewers may assess:

1. Prompt clarity and completeness.
2. Input and output contract quality.
3. JSON Schema compatibility.
4. Technical correctness of examples.
5. SQL safety and database assumptions.
6. Financial reconciliation assumptions.
7. Security and privacy safeguards.
8. Evaluation fixture relevance.
9. Reproducibility and documentation.
10. Known limitations and unsupported claims.

## Suggested Review Procedure

1. Read README.md and CONTRIBUTING.md.
2. Inspect the prompt catalogs and schema.
3. Inspect evaluation fixtures and scoring rubric.
4. Run the repository validation commands.
5. Select representative prompts in the reviewer's domain.
6. Record findings with file paths and reproducible evidence.
7. Complete the review checklist.
8. Submit a review report through a GitHub Issue or Pull Request.
9. Discuss findings with maintainers.
10. Record the disposition of each finding.

## Reproducibility Commands

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-dev.txt

python3 scripts/validate_catalogs.py
python3 scripts/validate_evaluations.py
python3 -m unittest discover -s tests -v

git diff --check
```

## Evaluation Limitations

The 25 evaluation fixtures are synthetic scenarios intended for
structured human review.

They are not:
- Automated LLM benchmark results.
- Evidence of production accuracy.
- Proof of superiority over another model.
- A substitute for domain expert judgment.
- A certification of security or accounting compliance.

Any model-based experiment must document model/version, settings,
test inputs, scoring method, sample size, limitations, and results.

## Finding Severity

- Critical: severe safety, security, integrity, or data exposure issue.
- High: material technical defect or misleading project claim.
- Medium: reproducibility, correctness, or usability issue.
- Low: minor documentation or presentation issue.
- Informational: optional improvement or observation.

## Review Outcome

Use one of these outcomes:

- Accepted: review completed; no blocking findings remain.
- Accepted with follow-up: non-blocking findings are documented.
- Changes requested: material findings require remediation.
- Inconclusive: evidence or scope is insufficient.

A review outcome does not constitute a certification or guarantee.

## Publication and Attribution

Reviewers choose whether their name and affiliation may be published.
Obtain permission before publicly attributing a review.

Do not publish private contact information or confidential material.

## Review Records

Copy `REVIEW-RECORD-TEMPLATE.md` for each completed review.
Preserve the original report and document maintainer responses.
