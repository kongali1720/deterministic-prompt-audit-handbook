SELECT
h.period_ym,
h.journal_no,
h.entity_code,
COALESCE(h.total_debit, 0) AS hdr_debit,
COALESCE(h.total_credit, 0) AS hdr_credit,
COALESCE(SUM(l.debit_amt), 0) AS line_debit,
COALESCE(SUM(l.credit_amt), 0) AS line_credit,
ROUND(COALESCE(h.total_debit, 0) - COALESCE(SUM(l.debit_amt), 0), 2) AS diff_debit,
ROUND(COALESCE(h.total_credit, 0) - COALESCE(SUM(l.credit_amt), 0), 2) AS diff_credit,
ROUND(COALESCE(SUM(l.debit_amt), 0) - COALESCE(SUM(l.credit_amt), 0), 2) AS line_imbalance
FROM gl_journal_hdr h
LEFT JOIN gl_journal_line l
ON l.journal_id = h.id
WHERE h.period_ym = '2026-11'
GROUP BY h.id, h.period_ym, h.journal_no, h.entity_code, h.total_debit, h.total_credit
HAVING
ABS(diff_debit) > 0.01
OR ABS(diff_credit) > 0.01
OR ABS(line_imbalance) > 0.01;
