# Independent Reviewer Checklist

Reviewer reference: ____________________
Review date: ___________________________
Domain: ________________________________

## A. Scope and independence

- [ ] Review scope is explicitly identified.
- [ ] Relevant experience is described.
- [ ] Potential conflicts of interest are disclosed.
- [ ] Repository revision or commit SHA is recorded.
- [ ] Review is based on actual repository contents.

## B. Prompt quality

- [ ] Prompt identifiers are unique and stable.
- [ ] Roles and responsibilities are clear.
- [ ] Inputs and assumptions are explicit.
- [ ] Output requirements are testable.
- [ ] Error and exception handling is addressed.
- [ ] Verification criteria are meaningful.

## C. Technical correctness

- [ ] Backend assumptions are technically defensible.
- [ ] SQL examples are safe and understandable.
- [ ] Database assumptions are documented.
- [ ] Financial examples distinguish assumptions from facts.
- [ ] Reconciliation logic is independently reviewable.
- [ ] Examples do not imply unsupported guarantees.

## D. Security and governance

- [ ] Sensitive data requirements are clear.
- [ ] Credentials and secrets are excluded.
- [ ] Untrusted input is addressed.
- [ ] Destructive operations require human approval.
- [ ] Access-control assumptions are documented.
- [ ] Security limitations are disclosed.

## E. Evaluation quality

- [ ] Evaluation fixtures match their prompt identifiers.
- [ ] Expected characteristics are assessable.
- [ ] Prohibited assumptions are meaningful.
- [ ] Human-review criteria are sufficiently clear.
- [ ] Synthetic data is correctly identified.
- [ ] No unsupported benchmark claims are made.

## F. Reproducibility

- [ ] Installation instructions are usable.
- [ ] Catalog validation completes.
- [ ] Evaluation validation completes.
- [ ] Unit tests complete.
- [ ] Relevant limitations are recorded.

## G. Findings

For every finding, include:
- Severity.
- Affected file and section.
- Reproduction steps or supporting evidence.
- Expected behavior.
- Observed behavior.
- Recommended remediation.

## H. Recommendation

- [ ] Accepted.
- [ ] Accepted with follow-up.
- [ ] Changes requested.
- [ ] Inconclusive.

Reviewer comments:

________________________________________________

________________________________________________

________________________________________________
