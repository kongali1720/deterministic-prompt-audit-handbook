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

[![Version](https://img.shields.io/badge/Status-pre-release-0A66C2?style=for-the-badge&logo=semanticrelease&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook)
[![License: MIT](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge&logo=opensourceinitiative&logoColor=white)](LICENSE)
[![Schema](https://img.shields.io/badge/Schema-JSON_Draft_2020--12-F59E0B?style=for-the-badge&logo=json&logoColor=black)](schemas/prompt.schema.json)
[![Database](https://img.shields.io/badge/SQL-MariaDB_/_MySQL-003545?style=for-the-badge&logo=mariadb&logoColor=white)](examples/ledger-reconciliation/query.sql)
[![Node.js](https://img.shields.io/badge/Node.js-22.x-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](prompts/backend.json)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](.github/workflows/validate.yml)
[![Validate Prompt Catalogs](https://github.com/kongali1720/deterministic-prompt-audit-handbook/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/kongali1720/deterministic-prompt-audit-handbook/actions/workflows/validate.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-8A2BE2?style=for-the-badge&logo=github&logoColor=white)](https://github.com/kongali1720/deterministic-prompt-audit-handbook/pulls)

[Overview](#-overview) · [Architecture](#-framework-architecture) · [Prompt Catalog](#-prompt-catalog) · [Validation](#-quick-start--validation) · [Security](#-security--governance) · [Contributing](#-contributing)

**BUILD · SECURE · ANALYZE · INNOVATE**

</div>

---

## Table of Contents

- [Overview](#-overview)
- [Mission and Objectives](#-mission-and-objectives)
- [Framework Architecture](#-framework-architecture)
- [Core Principles](#-core-principles)
- [Technical Scope](#-technical-scope)
- [Prompt Catalog](#-prompt-catalog)
- [Repository Structure](#-repository-structure)
- [Quick Start and Validation](#-quick-start--validation)
- [Research Methodology](#-research-methodology)
- [Security and Governance](#-security--governance)
- [Responsible AI Usage](#-responsible-ai-usage)
- [Quality Assurance](#-quality-assurance)
- [Contributing](#-contributing)
- [Security Vulnerability Reporting](#-security-vulnerability-reporting)
- [License](#-license)
- [Citation](#-citation)
- [Acknowledgements](#-acknowledgements)
- [Support the Project](#-support-the-project)
- [Open-Source Contribution & Quality Gates](#open-source-contribution--quality-gates)
- [Community Workflow](#community-workflow)


---

## 01. Overview

The **Deterministic Prompt Audit Handbook** is an open-source technical research and engineering reference designed to establish structured, reproducible, and auditable workflows for Large Language Model (LLM)-assisted engineering operations.

The project provides a version-controlled catalog of 25 core deterministic prompts, SQL auditing examples, financial reconciliation fixtures, and intercompany consolidation workpapers.

The handbook addresses three major technical domains:

| Domain | Scope |
|---|---|
| Backend Engineering | Architecture reviews, code analysis, debugging, API validation, and security assessment |
| SQL and Database Auditing | MariaDB/MySQL query analysis, ledger reconciliation, data integrity, and anomaly detection |
| Financial Consolidation | Trial balance analysis, intercompany reconciliation, elimination workpapers, and exception reporting |

The framework is designed to improve the reliability of AI-assisted engineering by defining explicit input contracts, output requirements, validation procedures, and human approval gates.

It is not a collection of unrestricted AI instructions. It is a structured methodology for making technical outputs more consistent, explainable, reviewable, and reproducible.

## 02. Mission and Objectives

### Mission

To establish a practical and auditable methodology for deterministic prompt engineering in software development, database auditing, cybersecurity, and financial systems engineering.

### Objectives

1. Standardize prompt structures across technical domains.
2. Improve reproducibility of LLM-generated engineering outputs.
3. Establish machine-readable prompt specifications.
4. Encourage secure handling of technical and financial data.
5. Introduce explicit validation and exception reporting.
6. Support human review for consequential engineering decisions.
7. Provide reusable research and development references for the open-source community.

### Intended Audience

- Backend and full-stack engineers.
- Software architects.
- Cybersecurity researchers.
- Database administrators.
- SQL developers and auditors.
- Financial systems engineers.
- AI and LLM workflow researchers.
- Technical educators and students.
- Open-source contributors.

## 03. Framework Architecture

Every deterministic prompt follows a four-layer contract.

```text
+------------------------------------------------------+
|           DETERMINISTIC PROMPT FRAMEWORK             |
+------------------------------------------------------+
|                                                      |
|  01. CONTEXT                                         |
|      Role, scope, runtime, environment, constraints  |
|                         |                            |
|                         v                            |
|  02. INPUT                                           |
|      Structured data, DDL, logs, source code         |
|                         |                            |
|                         v                            |
|  03. OUTPUT                                          |
|      JSON, SQL, Markdown, reports, unified diffs     |
|                         |                            |
|                         v                            |
|  04. VERIFICATION                                    |
|      Validation, exceptions, human approval          |
|                                                      |
+------------------------------------------------------+
```

### Architecture Components

| Layer | Responsibility |
|---|---|
| Context | Establishes role, domain, runtime, and operational boundaries |
| Input | Defines accepted data structures and restrictions |
| Output | Specifies predictable response formats |
| Verification | Defines validation requirements and approval procedures |

## 04. Core Principles

### Deterministic Structure

Prompts must define clear expectations and avoid ambiguous instructions.

### Explicit Assumptions

Unknown information must be identified rather than silently invented.

### Structured Inputs

Technical inputs should be bounded, sanitized, and clearly identified.

### Machine-Readable Outputs

Where appropriate, outputs should follow JSON schemas, SQL conventions, Markdown templates, or unified diff formats.

### Traceability

Prompt definitions, revisions, and validation changes should be version-controlled.

### Human-in-the-Loop

AI-generated results must remain subject to independent review.

## 05. Technical Scope

### Backend Engineering

- Application architecture analysis.
- API contract reviews.
- Code quality assessment.
- Debugging and root-cause analysis.
- Runtime compatibility checks.
- Authentication and authorization reviews.
- Secure coding recommendations.
- Dependency and configuration assessments.

### SQL and Database Auditing

- MariaDB and MySQL query analysis.
- SQL syntax and logic verification.
- Ledger reconciliation.
- Duplicate transaction identification.
- Referential integrity assessment.
- Database migration reviews.
- Query execution plan assessment.
- Data consistency checks.

### Financial Close and Consolidation

- Trial balance validation.
- Account reconciliation.
- Intercompany matching.
- Elimination workpaper preparation.
- Debit and credit balance verification.
- Financial exception reporting.
- Consolidation adjustment review.

Financial outputs are draft analytical artifacts and must be independently approved by qualified accounting personnel.

## 06. Prompt Catalog

The repository organizes its core prompt collection into three categories.

### Backend Engineering

Reference: [`prompts/backend.json`](prompts/backend.json)

Covers application development, architecture, debugging, and security reviews.

### SQL and Database Auditing

Reference: [`prompts/sql-auditing.json`](prompts/sql-auditing.json)

Covers database integrity, query analysis, MariaDB/MySQL auditing, and reconciliation.

### Financial Close and Consolidation

Reference: [`prompts/financial-close.json`](prompts/financial-close.json)

Covers financial close procedures, trial balance analysis, intercompany transactions, and consolidation workpapers.

## 07. Repository Structure

```text
deterministic-prompt-audit-handbook/
│
├── README.md
├── LICENSE
├── CITATION.cff
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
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

## 08. Quick Start and Validation

### Requirements

- Git.
- Python 3.12 or later.
- Node.js 22.x for workflows that require it.
- MariaDB/MySQL for optional SQL fixture execution.
- A compatible LLM environment for prompt evaluation.

### Clone the Repository

```bash
git clone https://github.com/kongali1720/deterministic-prompt-audit-handbook.git

cd deterministic-prompt-audit-handbook
```

### Validate Prompt Catalogs

Run from the repository root:

```bash
python3 - <<'PY'
import glob
import json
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
    sys.exit("[ERROR] No prompt catalogs found.")

total = 0

for path in files:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)

    if not isinstance(data, list) or not data:
        sys.exit(f"[ERROR] Invalid catalog: {path}")

    for index, item in enumerate(data):
        if not isinstance(item, dict):
            sys.exit(f"[ERROR] Invalid item in {path}: {index}")

        for key in required:
            if key not in item or not item[key]:
                sys.exit(
                    f"[ERROR] Missing {key} in {path}, item {index}"
                )

    total += len(data)
    print(f"[PASS] {path}: {len(data)} prompts")

print(f"\n[SUCCESS] Validated {total} prompts.")
PY
```

### Validate JSON Syntax

```bash
for file in prompts/*.json schemas/*.json; do
    [ -f "$file" ] || continue
    python3 -m json.tool "$file" > /dev/null
    echo "[PASS] $file"
done
```

### Inspect Repository Changes

```bash
git status --short

git diff --check

git diff --stat
```

*Validation results must be generated from the actual repository contents. Passing JSON syntax checks does not by itself prove schema compliance or semantic correctness.*

## 09. Research Methodology

The handbook applies a structured methodology for deterministic prompt engineering.

The methodology includes:

1. Role and scope definition.
2. Runtime and environment specification.
3. Input normalization and sanitization.
4. Output schema definition.
5. Exception identification.
6. Technical verification.
7. Human approval.
8. Version-controlled documentation.

Detailed research documentation:

**[Read the Methodology](paper/methodology.md)**

## 10. Security and Governance

Security is a fundamental requirement of AI-assisted engineering.

| Control | Required Practice |
|---|---|
| Data Protection | Use synthetic or appropriately anonymized datasets |
| Credential Security | Never commit passwords, API keys, or private tokens |
| SQL Safety | Review queries before execution |
| Database Integrity | Validate migrations and reconciliation logic |
| Financial Integrity | Require independent accounting review |
| Access Control | Apply least-privilege permissions |
| Auditability | Preserve relevant changes and review records |
| Human Oversight | Require approval for consequential operations |

### Security Principles

- Never upload unredacted production credentials to external AI services.
- Never expose confidential customer records or personal information.
- Never execute generated SQL against production without independent review.
- Never use AI-generated financial entries as automatically approved journals.
- Never permit an LLM to independently authorize destructive migrations.
- Test potentially dangerous database operations in isolated environments.
- Review dependencies and third-party code before integration.
- Keep secrets outside version-controlled source files.

### Threat Model

The framework recognizes the following risks:

- Prompt injection and untrusted input.
- Hallucinated technical recommendations.
- Incorrect SQL logic.
- Data leakage.
- Insecure generated code.
- Incorrect financial calculations.
- Over-reliance on automated outputs.

Mitigation requires independent verification, data minimization, access control, testing, and human approval.

## 11. Responsible AI Usage

This handbook supports AI as an engineering assistant, not an autonomous authority.

Users remain responsible for:

- Reviewing generated source code.
- Testing database queries.
- Validating financial calculations.
- Assessing security recommendations.
- Confirming assumptions against authoritative documentation.
- Obtaining appropriate professional approval.

LLM-generated content may be incomplete, inaccurate, outdated, or contextually incorrect.

## 12. Quality Assurance

Changes should be evaluated against the following criteria:

| Area | Quality Requirement |
|---|---|
| Accuracy | Technically defensible and independently verifiable |
| Reproducibility | Inputs and expected outputs are documented |
| Security | No secrets or unsafe operational instructions |
| Structure | Consistent with the prompt schema |
| Documentation | Clear explanation and usage examples |
| Compatibility | Consistent with declared runtime assumptions |
| Reviewability | Changes are understandable and auditable |

## 13. Contributing

Contributions are welcome from developers, security researchers, database administrators, financial systems engineers, educators, and AI workflow researchers.

We welcome improvements involving:

- New deterministic prompt templates.
- Backend architecture and security analysis.
- SQL and database auditing.
- MariaDB/MySQL reconciliation fixtures.
- Financial close and consolidation workpapers.
- JSON schema improvements.
- Automated testing.
- CI/CD enhancements.
- Documentation and research methodology.
- Bug fixes and reproducibility improvements.

### Contribution Requirements

1. Read [`CONTRIBUTING.md`](CONTRIBUTING.md).
2. Follow the existing repository structure.
3. Keep changes focused and technically justified.
4. Include validation evidence where applicable.
5. Never include credentials, personal data, or confidential production records.
6. Document new assumptions and limitations.
7. Submit changes through a Pull Request.

### Development Workflow

```bash
git checkout -b feature/your-contribution

# Make your changes

git add .

git diff --cached

git diff --cached --check

git commit -m "feat: add deterministic audit improvement"

git push origin feature/your-contribution
```

Open a Pull Request:

https://github.com/kongali1720/deterministic-prompt-audit-handbook/pulls

All contributions are subject to maintainer review.

## 14. Security Vulnerability Reporting

We take security reports seriously.

If you identify a vulnerability affecting this repository:

1. Do not publish sensitive exploit details in a public issue.
2. Use GitHub's private vulnerability reporting feature if it is enabled for this repository.
3. Otherwise, contact the repository maintainer through an appropriate private channel.
4. Include the affected component, impact, reproduction steps, and potential mitigation.
5. Allow reasonable time for investigation and remediation before public disclosure.

Please read [`SECURITY.md`](SECURITY.md) before reporting.

## 15. License

This project is distributed under the **MIT License**.

Copyright (c) 2026 KONGALI1720.

The MIT License permits use, copying, modification, merging, publication, distribution, sublicensing, and sale, subject to preservation of the copyright and permission notice.

The license is provided in the repository:

**[Read the complete MIT License](LICENSE)**

The license applies according to its terms. Third-party assets and dependencies may remain subject to their respective licenses.

## 16. Citation

If this handbook is used in research, technical publications, education, or derivative work, please provide appropriate attribution.

Citation metadata is maintained in:

[`CITATION.cff`](CITATION.cff)

Repository:

https://github.com/kongali1720/deterministic-prompt-audit-handbook

## 17. Acknowledgements

This project recognizes the contributions of the open-source software community, researchers, software engineers, database professionals, cybersecurity practitioners, and developers working to improve reliable AI-assisted engineering.

Special appreciation goes to contributors who help improve documentation quality, reproducibility, technical accuracy, and responsible security practices.

## 18. Disclaimer

This repository is provided for educational, research, and engineering reference purposes.

It does not constitute:

- Professional legal advice.
- Professional accounting or audit opinions.
- Financial or investment advice.
- A guarantee of software security.
- A guarantee of AI-generated output accuracy.
- Authorization to access or modify systems without permission.

Users must independently assess suitability, verify outputs, and comply with applicable laws, regulations, contracts, and organizational policies.

The software and documentation are provided under the terms stated in the LICENSE file.

## 19. Project Information

| Attribute | Details |
|---|---|
| Project | Deterministic Prompt Audit Handbook |
| Version | Pre-release (target v1.0.0) |
| Repository | kongali1720/deterministic-prompt-audit-handbook |
| License | MIT |
| Primary Focus | Deterministic LLM workflows |
| Technical Domains | Backend, SQL, Security, Financial Consolidation |
| Documentation | Markdown |
| Prompt Format | JSON |
| Schema Standard | JSON Schema Draft 2020-12 |
| Maintainer | KONGALI1720 |


## Open-Source Contribution & Quality Gates

The project maintains three validated prompt catalogs containing **25 deterministic prompts**:

| Catalog | Entries |
|---|---:|
| Backend Engineering | 9 |
| SQL and Database Auditing | 8 |
| Financial Close and Consolidation | 8 |
| **Total** | **25** |

### Local validation

Install development dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Run validation:

```bash
python scripts/validate_catalogs.py
python -m unittest discover -s tests -v
```

GitHub Actions runs these checks for pushes and pull requests targeting the main branch.

### Contribution resources

- [Contribution Guidelines](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Support](SUPPORT.md)
- [Changelog](CHANGELOG.md)
- [Project Roadmap](docs/roadmap/ROADMAP.md)
- [Research Methodology](paper/methodology.md)

## Community Workflow

We welcome focused, technically justified contributions.

1. Open or select an issue.
2. Discuss substantial changes before implementation.
3. Create a focused feature or fix branch.
4. Add tests and documentation.
5. Run local validation.
6. Submit a pull request.
7. Address review feedback.
8. Merge only after appropriate review and passing checks.

Contributions must be original or properly attributed, reproducible where practical, and free of secrets or confidential data.

The project values technical merit, respectful review, transparent limitations, and sustainable community participation.


---

## ☕ Support the Project

If this project has helped your research, learning, engineering, or security operations, consider supporting its continued development.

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

</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Letterhead">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Cybersecurity and Engineering Banner">
</p>


## Evaluation

This repository includes 25 synthetic evaluation fixtures covering all
25 prompts across the backend, SQL auditing, and financial-close catalogs.

The fixtures support structured human review. They are synthetic scenarios,
not automated model benchmark results or claims of production accuracy.

- [Evaluation fixtures](evaluations/README.md)
- [Scoring rubric](docs/evaluation/SCORING-RUBRIC.md)
- [Evaluation methodology](paper/evaluation-methodology.md)

Validate the fixtures locally:

```bash
python3 scripts/validate_evaluations.py
python3 -m unittest discover -s tests -v

---
```

## External Review & Versioned Release

The project now provides a structured process for independent technical
review and release readiness.

### Independent review resources

- [External Review Guide](docs/review/EXTERNAL-REVIEW-GUIDE.md)
- [Reviewer Checklist](docs/review/REVIEW-CHECKLIST.md)
- [Review Record Template](docs/review/REVIEW-RECORD-TEMPLATE.md)
- [Reviewer Invitation](docs/review/REVIEW-INVITATION.md)

### Release resources

- [Release Checklist](docs/release/RELEASE-CHECKLIST.md)
- [v1.0.0 Release Notes Draft](docs/release/RELEASE-NOTES-v1.0.0-DRAFT.md)

External review is not considered complete until independent reviewers
submit documented findings. The project does not claim independent
validation, production accuracy, or benchmark superiority without evidence.

The v1.0.0 release must not be published until the mandatory release
checklist has been satisfied.


## Demonstrations

Explore the [synthetic technical demonstrations](docs/demonstrations/README.md).

These examples are educational and do not establish production accuracy,
security certification, financial assurance, or benchmark performance.

## Community Research and Feedback

- [Research and Citation Guide](docs/community/RESEARCH-AND-CITATION-GUIDE.md)
- [Feedback Lifecycle](docs/community/FEEDBACK-LIFECYCLE.md)
- [Independent Review Outreach Tracker](docs/community/INDEPENDENT-REVIEW-OUTREACH-TRACKER.md)

## Release Status

Version v1.0.0 remains a release target and draft. This repository does not
claim a published v1.0.0 release or completed independent external review.

## Final Readiness & Release Governance

The remaining internal readiness work is consolidated in:

- [Final Readiness Plan — Phases 6–14](docs/release/FINAL-READINESS-PLAN.md)
- [Release Evidence Ledger](docs/release/RELEASE-EVIDENCE-LEDGER.md)
- [Independent Reviewer Quickstart](docs/review/REVIEWER-QUICKSTART.md)
- [Repository Quality Gates](docs/quality/QUALITY-GATES.md)
- [Release Readiness Checker](scripts/check_release_readiness.py)

Run the structural readiness report:

```bash
python3 scripts/check_release_readiness.py
python3 scripts/check_release_readiness.py --json
```

A pending independent review is not treated as complete. The checker
does not authorize or publish v1.0.0.
