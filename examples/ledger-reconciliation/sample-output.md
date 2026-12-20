
Synthetic Ledger Reconciliation Output
journal_no	entity_code	diff_debit	diff_credit	line_imbalance	Flag
JRN-202611-042	UNIT-A	1500.00	0.00	-1500.00	Header vs Line mismatch
JRN-202611-089	UNIT-C	0.00	0.00	250.00	Unbalanced journal lines
EOF					
cat <<'EOF' > examples/intercompany-elim/workpaper.md

Synthetic Intercompany Elimination Workpaper
Code	Account	Entity	Debit (IDR)	Credit (IDR)	Note
ELIM-IC-01	2110-IC AP Intercompany	SUB-01	100,000,000	—	Eliminate IC payable
ELIM-IC-01	1130-IC AR Intercompany	HOLDING	—	100,000,000	Eliminate IC receivable
ELIM-IC-02	4200-IC IC Service Revenue	HOLDING	100,000,000	—	Eliminate internal revenue
ELIM-IC-02	5200-IC IC Service Expense	SUB-01	—	100,000,000	Eliminate internal expense
EOF					
cat <<'EOF' > CITATION.cff
cff-version: 1.2.0
message: "If you use this handbook, please cite it as below."
title: "Deterministic Prompt Audit Handbook"
version: 1.0.0
date-released: 2026-12-21
authors:

alias: "kongali1720"
repository-code: "https://github.com/kongali1720/deterministic-prompt-audit-handbook"
license: MIT
