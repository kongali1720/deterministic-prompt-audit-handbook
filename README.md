 <p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Letterhead">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Cybersecurity and Engineering Banner">
</p>

<div align="center">

# DETERMINISTIC PROMPT AUDIT HANDBOOK

### Auditable LLM Workflows for Backend Engineering, SQL/MariaDB Auditing, and Financial Consolidation

**A Structured Research Handbook for Reliable, Reproducible, and Human-Verified AI-Assisted Engineering**

[![Version](https://img.shields.io/badge/Version-v1.0.0-0A66C2?style=for-the-badge&logo=semanticrelease&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook)
[![License](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Schema](https://img.shields.io/badge/Schema-JSON_Draft_2020--12-F59E0B?style=for-the-badge&logo=json&logoColor=black)](schemas/prompt.schema.json)
[![Database](https://img.shields.io/badge/SQL-MariaDB_/_MySQL-003545?style=for-the-badge&logo=mariadb&logoColor=white)](examples/ledger-reconciliation/query.sql)
[![Node.js](https://img.shields.io/badge/Node.js-22.x-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](prompts/backend.json)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](.github/workflows/validate.yml)
[![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/validate.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-8A2BE2?style=for-the-badge&logo=github&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook/pulls)

**BUILD · SECURE · ANALYZE · INNOVATE**

</div>

---

## 01. Project Overview

The **Deterministic Prompt Audit Handbook** is an open-source technical research and engineering reference designed to establish structured, reproducible, and auditable workflows for Large Language Model (LLM)-assisted engineering operations.

This repository provides a version-controlled catalog of **25 core deterministic prompts**, SQL auditing examples, financial reconciliation fixtures, and intercompany consolidation workpapers.

The framework focuses on three primary technical domains:

| Domain | Scope |
|---|---|
| Backend Engineering | Code analysis, architecture reviews, debugging, API validation, and security assessment |
| SQL & Database Auditing | MariaDB/MySQL queries, ledger reconciliation, data integrity, and anomaly identification |
| Financial Consolidation | Trial balance analysis, intercompany reconciliation, elimination workpapers, and exception reporting |

Unlike generic prompt collections, this handbook introduces explicit input contracts, deterministic output requirements, and verification gates.

Its objective is to make AI-assisted technical work more consistent, explainable, reviewable, and suitable for controlled engineering environments.

## 02. Core Objectives

The framework is built around four fundamental principles.

**1. Explicit Role & System Context**

Every prompt defines its operational role, technical environment, scope, and constraints.

**2. Structured Input Contracts**

Inputs must be clearly defined, bounded, and sanitized before being processed.

**3. Deterministic Output Requirements**

Outputs must follow predefined formats, including:

- Structured Markdown reports.
- JSON objects and schema validation.
- SQL queries and reconciliation tables.
- Unified code diffs.
- Explicit exceptions and risk classifications.

**4. Independent Verification Gates**

Generated results must undergo technical or human verification before being used in operational workflows.

## 03. Deterministic Prompt Architecture

Each prompt follows a standardized four-layer contract.

```text
+--------------------------------------------------+
|           DETERMINISTIC PROMPT FRAMEWORK         |
+--------------------------------------------------+
|                                                  |
|  01. CONTEXT                                     |
|      Role, scope, environment, constraints        |
|                     |                            |
|                     v                            |
|  02. INPUT                                       |
|      Structured data, DDL, logs, source code      |
|                     |                            |
|                     v                            |
|  03. OUTPUT                                      |
|      JSON, SQL, Markdown, reports, diffs          |
|                     |                            |
|                     v                            |
|  04. VERIFICATION                                |
|      Validation, exceptions, human approval       |
|                                                  |
+--------------------------------------------------+
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Context Layer | Establishes role, domain, runtime, and boundaries |
| Input Layer | Defines accepted data and input restrictions |
| Output Layer | Enforces predictable output formats |
| Verification Layer | Defines validation rules and approval requirements |

## 04. Repository Structure

```text
deterministic-prompt-audit-handbook/
│
├── README.md
├── LICENSE
├── CITATION.cff
│
├── paper/
│   └── methodology.md
│
├── prompts/
│   ├── backend.json
│   ├── sql-auditing.json
│   └── financial-close.json
│
├── examples/
│   ├── ledger-reconciliation/
│   │   ├── query.sql
│   │   └── sample-output.md
│   │
│   └── intercompany-elim/
│       └── workpaper.md
│
├── schemas/
│   └── prompt.schema.json
│
└── .github/
    └── workflows/
        └── validate.yml
```

## 05. Prompt Catalog

The repository organizes its 25 core prompts into three technical categories.

### Backend Engineering

Focuses on backend development, architecture, code quality, debugging, and security reviews.

Reference: [`prompts/backend.json`](prompts/backend.json)

### SQL & Database Auditing

Focuses on SQL query analysis, database integrity, MariaDB/MySQL auditing, and ledger reconciliation.

Reference: [`prompts/sql-auditing.json`](prompts/sql-auditing.json)

### Financial Close & Consolidation

Focuses on financial reconciliation, trial balance analysis, intercompany transactions, and consolidation workpapers.

Reference: [`prompts/financial-close.json`](prompts/financial-close.json)

## 06. Quick Validation

### Requirements

- Python 3.12+
- Git
- A local clone of this repository

### Run Validation

Execute the following command from the repository root:

```bash
python3 - <<'PY'
import json
import glob
import sys

required = (
    "id",
    "category",
    "title",
    "prompt",
    "output_rules",
)

files = sorted(glob.glob("prompts/*.json"))

if not files:
    sys.exit("ERROR: No prompt catalogs found.")

for path in files:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list) and data, (
        f"Invalid catalog: {path}"
    )

    for index, item in enumerate(data):
        for key in required:
            assert key in item and item[key], (
                f"Missing {key} in {path}, item {index}"
            )

    print(f"[PASS] {path}: {len(data)} prompts")

print("\nAll prompt catalogs validated successfully.")
PY
```

<details>
<summary><strong>Expected validation output</strong></summary>

```text
[PASS] prompts/backend.json: ...
[PASS] prompts/sql-auditing.json: ...
[PASS] prompts/financial-close.json: ...

All prompt catalogs validated successfully.
```

</details>

*The exact prompt counts depend on the current repository contents.*

## 07. Research Methodology

The handbook adopts a structured methodology for deterministic prompt engineering.

The methodology addresses:

- Prompt specification and scope definition.
- Input normalization and sanitization.
- Output schema enforcement.
- SQL and financial reconciliation controls.
- Exception handling and verification.
- Human approval and operational limitations.

Full research documentation:

**[Read: Methodology — Deterministic Prompt Engineering for Technical Auditing](paper/methodology.md)**

## 08. Security & Governance

This repository follows a human-controlled approach to AI-assisted engineering.

| Control | Implementation |
|---|---|
| Data Protection | Synthetic datasets and sanitized examples |
| Credential Security | No production credentials or secrets |
| SQL Safety | Review and staging validation before production |
| Financial Integrity | Independent reconciliation and accounting review |
| Human Oversight | Mandatory approval for consequential operations |
| Auditability | Version-controlled prompts and documented outputs |

### Critical Safety Principles

- Never submit unredacted credentials, personal information, or confidential financial records to external LLM services.
- Never execute generated SQL against production databases without independent review.
- Never treat generated financial journals as automatically approved accounting entries.
- Never authorize destructive migrations solely through AI-generated recommendations.
- Validate query execution plans using `EXPLAIN` in an appropriate staging environment.

**AI-generated outputs are decision-support artifacts, not autonomous operational authorities.**

## 09. Continuous Integration

The repository includes a GitHub Actions workflow for automated validation.

Workflow reference:

[`/.github/workflows/validate.yml`](.github/workflows/validate.yml)

The validation process is designed to verify prompt catalog structure and required fields whenever repository changes are submitted.

## 10. Contribution Guidelines

Contributions are welcome from backend engineers, database administrators, security researchers, financial systems engineers, and AI workflow researchers.

Suggested contribution areas:

1. New deterministic prompt templates.
2. Improved JSON schema validation.
3. Additional MariaDB/MySQL auditing fixtures.
4. Financial reconciliation examples.
5. Security and governance improvements.
6. Automated testing and CI enhancements.

### Contribution Workflow

```bash
git clone https://github.com/kongali1720/deterministic-prompt-audit-handbook.git

cd deterministic-prompt-audit-handbook

git checkout -b feature/your-contribution

# Make your changes

git add .

git commit -m "feat: improve deterministic prompt framework"

git push origin feature/your-contribution
```

Submit a Pull Request for review.

## 11. License & Citation

This project is distributed under the MIT License.

See [`LICENSE`](LICENSE) for the complete license terms.

For academic and research references, consult [`CITATION.cff`](CITATION.cff).

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
<img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000" alt="Support Development">
</a>

</div>

Your support helps sustain development, improve documentation, maintain existing projects, build new tools, and dedicate more time to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**KONGALI1720 — Open Source Ecosystem**

<p align="center">
