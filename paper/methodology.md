# Research Methodology

## Objective

This handbook defines a structured approach for making LLM-assisted engineering workflows more reproducible, reviewable, and auditable.

## Prompt contract

Each prompt contains:

1. Identifier and category.
2. Explicit technical context.
3. Bounded input expectations.
4. Defined task instructions.
5. Output requirements.
6. Verification criteria and limitations.

## Validation process

- Validate JSON syntax.
- Validate catalog entries against JSON Schema Draft 2020-12.
- Enforce unique prompt identifiers.
- Enforce catalog completeness.
- Execute automated unit tests.
- Review generated outputs independently.

## Human verification

A schema-valid prompt does not prove that its generated result is correct.

Technical, security, database, and financial outputs must be independently reviewed before operational use. Financial workpapers require qualified accounting review and approval.

## Reproducibility

Contributors should record relevant versions, assumptions, input fixtures, validation commands, and known limitations.

## Data protection

Use synthetic or authorized anonymized data. Never include secrets, private keys, or confidential production records in public examples.
