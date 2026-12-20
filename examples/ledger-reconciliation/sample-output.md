# Synthetic Ledger Reconciliation Output

> Illustrative test data only. Amounts are not real financial records.

| Journal | Entity | Debit Difference | Credit Difference | Line Imbalance | Finding |
|---|---|---:|---:|---:|---|
| JRN-202611-042 | UNIT-A | 1,500.00 | 0.00 | -1,500.00 | Header vs line mismatch |
| JRN-202611-089 | UNIT-C | 0.00 | 0.00 | 250.00 | Unbalanced journal lines |

## Interpretation

- `JRN-202611-042`: investigate the difference between journal header debit and detail debit.
- `JRN-202611-089`: investigate the debit-credit imbalance in journal detail lines.
- These findings are exceptions for human review, not automatic accounting adjustments.

## Verification

1. Confirm source journal records.
2. Recalculate debit and credit totals.
3. Review posting status and period.
4. Document the resolution and reviewer approval.
