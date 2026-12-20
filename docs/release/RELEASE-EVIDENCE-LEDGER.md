# Release Evidence Ledger

Use this ledger to record verifiable evidence for the v1.0.0 decision.

| Evidence | Required record | Status |
|---|---|---|
| Main branch | Final commit SHA | Pending |
| Pull request | PR URL and merge SHA | Pending |
| CI | Successful run URL and commit SHA | Pending |
| Catalog validation | Command and result | Pending |
| Evaluation validation | Command and result | Pending |
| Unit tests | Command and result | Pending |
| Independent review | Report URL and reviewer permission | Pending |
| Findings | Finding IDs and dispositions | Pending |
| Security review | Scope and evidence | Pending |
| Release approval | Approver and date | Pending |
| Published release | Tag and GitHub Release URL | Pending |

## Evidence rules

- Record actual values only.
- Do not use planned runs as completed evidence.
- Do not use a passing local test as proof of GitHub CI success.
- Do not treat a template as a completed review.
- Preserve commit SHA for every result.
- Document unavailable evidence as Pending.

## Release decision

Current default: NO-GO until every mandatory release gate is evidenced.
