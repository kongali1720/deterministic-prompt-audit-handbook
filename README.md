<p align="center">
<img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Cybersecurity and Engineering Banner">
</p>

<div align="center">

# Deterministic Prompt Audit Handbook

**Auditable LLM Workflows for Backend Engineering, SQL/MariaDB Auditing, and Financial Consolidation**

[![Version](https://img.shields.io/badge/Version-v1.0.0-0A66C2?style=for-the-badge&logo=semanticrelease&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook)
[![License: MIT](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Schema](https://img.shields.io/badge/Schema-JSON_Draft_2020--12-F59E0B?style=for-the-badge&logo=json&logoColor=black)](schemas/prompt.schema.json)
[![Database](https://img.shields.io/badge/SQL-MariaDB_/_MySQL-003545?style=for-the-badge&logo=mariadb&logoColor=white)](examples/ledger-reconciliation/query.sql)
[![Node.js](https://img.shields.io/badge/Node.js-22.x-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](prompts/backend.json)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](.github/workflows/validate.yml)
[![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/validate.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-8A2BE2?style=for-the-badge&logo=github&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook/pulls)

</div>

---

## Overview

A reproducible technical paper and versioned catalog of **25 core deterministic prompts**, SQL reconciliation fixtures, and intercompany elimination workpapers designed with **human-in-the-loop controls**.

Rather than collecting generic, unverified prompt lists, this handbook enforces:
1. **Explicit Role & System Context** — domain boundaries, database engine, and runtime assumptions.
2. **Structured Input Contracts** — sanitized variables and bounded raw inputs.
3. **Deterministic Output Rules** — Markdown tables, JSON schemas, SQL queries, and explicit exception flags.
4. **Verification Criteria** — mandatory audit checks before posting journals or applying migrations.

## Repository Structure

```text
deterministic-prompt-audit-handbook/
├── README.md
├── LICENSE
├── CITATION.cff
├── paper/
│   └── methodology.md
├── prompts/
│   ├── backend.json
│   ├── sql-auditing.json
│   └── financial-close.json
├── examples/
│   ├── ledger-reconciliation/
│   │   ├── query.sql
│   │   └── sample-output.md
│   └── intercompany-elim/
│       └── workpaper.md
├── schemas/
│   └── prompt.schema.json
└── .github/
    └── workflows/
        └── validate.yml
Quick Validation (WSL / Local)
Bash
python3 - <<'PY'
import json, glob
for path in sorted(glob.glob("prompts/*.json")):
    data = json.load(open(path, encoding="utf-8"))
    assert isinstance(data, list) and len(data) > 0, f"Invalid catalog: {path}"
    for item in data:
        for key in ("id", "category", "title", "prompt", "output_rules"):
            assert key in item and item[key], f"Missing {key} in {path}"
print("All prompt catalogs validated successfully.")
PY
Safety & Governance
Zero production secrets: All SQL fixtures and consolidation tables use synthetic data.

Human-in-the-loop: LLM outputs are audit aids, never automated posting or schema-drop authorities.

☕ Support the Project
If this project has helped your research, learning, or security operations, consider supporting its continued development.

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

BUILD · SECURE · ANALYZE · INNOVATE
KONGALI1720 — Open Source Ecosystem

cat <<'EOF' > paper/methodology.md

Methodology: Deterministic Prompt Engineering for Technical Auditing
1. Abstract
Unstructured prompts produce inconsistent outputs in high-stakes engineering and financial close workflows. This paper defines a four-part contract—Context, Input, Output Schema, and Verification Gate—applied to backend security reviews, MariaDB/MySQL ledger auditing, and multi-entity consolidation.

2. Prompt Anatomy
Role & Scope: Specify exact runtime (e.g., Node.js 22, MariaDB 10.x) and forbidden assumptions.

Input Envelope: Provide bounded DDL, log snippets, or trial balance rows.

Output Contract: Require prioritized tables, unified diffs, or balanced journal entries.

Control Check: Force explicit exception flags and human sign-off notes.

3. Limitations & Risk Mitigation
Always verify SQL execution plans (EXPLAIN) in staging before production.

Never feed unredacted credentials, PII, or live financial ledgers to external LLMs.

Treat intercompany elimination outputs as draft workpapers requiring accounting sign-off.
