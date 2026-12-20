# Contributing Guidelines

Thank you for considering contributing to the Deterministic Prompt Audit Handbook.

We welcome responsible contributions from software engineers, cybersecurity researchers, database professionals, financial systems engineers, AI researchers, educators, and open-source contributors.

## 1. Before Contributing

- Read the README.md.
- Review the existing prompt catalogs and JSON schema.
- Check open issues and pull requests for duplicate work.
- Identify the problem or improvement you intend to address.
- Discuss substantial changes with maintainers before implementation.

## 2. Contribution Areas

- Backend engineering prompts.
- SQL and MariaDB/MySQL auditing.
- Financial close and consolidation.
- Prompt schema and validation.
- Security and governance.
- Documentation and research.
- Testing and continuous integration.

## 3. Development Environment

Requirements depend on the component being modified:

- Git.
- Python 3.12+.
- Node.js 22.x where required.
- MariaDB/MySQL for optional database fixtures.

## 4. Branch Naming

Use descriptive branch names:

- feature/short-description
- fix/short-description
- docs/short-description
- security/short-description
- test/short-description

Example:

    git checkout -b docs/improve-audit-methodology

## 5. Commit Messages

Use clear, descriptive commit messages.

Suggested prefixes:

- feat: new functionality or prompt.
- fix: correction or bug fix.
- docs: documentation changes.
- security: security improvements.
- test: test additions or corrections.
- refactor: structural improvements.
- chore: maintenance tasks.

Example:

    git commit -m "docs: improve SQL audit methodology"

## 6. Prompt Contribution Standards

Every new prompt should provide:

- Unique identifier.
- Category.
- Descriptive title.
- Clear role and context.
- Explicit input requirements.
- Complete prompt instructions.
- Defined output rules.
- Verification criteria.
- Known assumptions and limitations.

Follow the existing JSON structure and validate against the repository schema.

Do not silently change the meaning of existing prompt identifiers.

## 7. Security Requirements

Contributions must not contain:

- Passwords or API keys.
- Private keys or access tokens.
- Unredacted personal information.
- Confidential customer data.
- Production financial records.
- Unauthorized exploit payloads targeting real systems.

Use synthetic or properly anonymized test data.

Security-sensitive changes must include a clear explanation of their impact and mitigation.

## 8. Testing and Validation

Before submitting:

    python3 -m json.tool schemas/prompt.schema.json > /dev/null

Validate all prompt JSON files:

    for file in prompts/*.json; do
        python3 -m json.tool "$file" > /dev/null || exit 1
    done

Inspect whitespace and conflict markers:

    git diff --check

Run the repository's applicable tests and GitHub Actions checks.

Syntax validation alone does not establish schema compliance or semantic correctness.

## 9. Pull Request Process

1. Fork or clone the repository.
2. Create a focused branch.
3. Implement your changes.
4. Add or update relevant tests and documentation.
5. Run applicable validation.
6. Commit your changes.
7. Push your branch.
8. Open a Pull Request against main.

Include:

- Purpose of the change.
- Problem being addressed.
- Technical implementation.
- Files affected.
- Validation performed.
- Security considerations.
- Known limitations.

## 10. Review Process

Maintainers may request clarification, additional tests, documentation updates, or revisions.

A contribution may be rejected if it:

- Introduces security risks.
- Contains unsupported claims.
- Breaks existing schema contracts.
- Includes confidential data.
- Lacks sufficient technical justification.
- Violates project policies.

Submitting a Pull Request does not guarantee acceptance.

## 11. Licensing

By submitting a contribution, you agree that your contribution may be distributed under the repository's MIT License, subject to applicable rights and obligations.

You must have the right to submit the material.

Do not submit third-party content without appropriate authorization or license compatibility.

## 12. Community Standards

All contributors are expected to follow CODE_OF_CONDUCT.md.

Thank you for helping improve reliable, reproducible, and secure AI-assisted engineering.


## 11. Local Quality Gate

Install development dependencies:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt

Validate all catalogs:

    python scripts/validate_catalogs.py

Run automated tests:

    python -m unittest discover -s tests -v

Check whitespace:

    git diff --check

A contribution is ready for review when applicable validation passes and its limitations are documented.

## 13. Independent Review and Release Readiness

The project welcomes independent technical review.

Reviewers should begin with:

- `docs/review/EXTERNAL-REVIEW-GUIDE.md`
- `docs/review/REVIEW-CHECKLIST.md`
- `docs/review/REVIEW-RECORD-TEMPLATE.md`

Please disclose relevant conflicts of interest and provide reproducible
evidence for material findings. Reviewers may focus on one technical domain.

A review must not be represented as independent if it was performed only
by the project author or maintainer.

## 14. Versioned Release Policy

A versioned release requires:

- Passing catalog and evaluation validation.
- Passing automated tests and required CI checks.
- Accurate release notes and changelog.
- Completed independent review appropriate to the release scope.
- Documented disposition of material findings.
- No unresolved blocking findings.
- An approved release commit and corresponding version tag.

See `docs/release/RELEASE-CHECKLIST.md`.

The existence of a version badge, branch, or local version string does not
establish that a GitHub Release has been published.


## Demonstrations and Community Feedback

New demonstrations must use synthetic data and document assumptions,
expected review dimensions, reproduction steps, and limitations.

Research claims must include verifiable citations. Distinguish reproduced
results, external research, and interpretation.

Submit suggestions through GitHub Issues or Pull Requests. Do not include
credentials, confidential information, or real personal data.
