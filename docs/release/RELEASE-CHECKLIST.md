# Versioned Release Checklist

## Release candidate

- Target version: v1.0.0
- Release type: Initial stable release
- Release owner:
- Target commit:
- Release date:

## 1. Repository integrity

- [ ] Main branch is clean and synchronized.
- [ ] All intended changes are merged.
- [ ] No unresolved merge conflicts.
- [ ] License and citation metadata are present.
- [ ] README and changelog are accurate.
- [ ] Repository links are valid.

## 2. Automated validation

- [ ] Prompt catalog validation passes.
- [ ] Evaluation fixture validation passes.
- [ ] Unit tests pass.
- [ ] GitHub Actions checks pass on the release candidate commit.
- [ ] No known critical or high severity defects remain unresolved.
- [ ] Validation evidence is retained.

## 3. Independent review

- [ ] At least one relevant independent review is completed.
- [ ] Reviewer independence and conflicts are documented.
- [ ] Review records are published with permission.
- [ ] Material findings are resolved or transparently documented.
- [ ] Maintainer dispositions are recorded.
- [ ] No blocking finding remains unresolved.

## 4. Documentation and scope

- [ ] Installation and usage instructions are complete.
- [ ] Evaluation limitations are explicit.
- [ ] Synthetic fixtures are not represented as benchmark results.
- [ ] Security and responsible-use guidance is current.
- [ ] Known limitations are included in release notes.

## 5. Release publication

- [ ] Changelog contains the final release entry.
- [ ] Release notes are reviewed.
- [ ] Release commit is selected.
- [ ] Version tag v1.0.0 is created on the approved commit.
- [ ] GitHub Release is published against that tag.
- [ ] Release links and assets are verified.
- [ ] Post-release validation is completed.

## Release decision

- [ ] GO — every mandatory release gate is satisfied.
- [ ] NO-GO — one or more mandatory gates remain incomplete.

Release approval:
Name:
Date:
Evidence:

A version badge or local terminal prompt is not evidence that a GitHub
tag or GitHub Release has been published.

Do not publish v1.0.0 while mandatory independent-review or validation
gates remain incomplete.
