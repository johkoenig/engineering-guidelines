---
id: EG-DEV-31
title: Issues and pull requests carry metadata
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Issues and pull requests carry metadata

## Purpose

Metadata makes issues and pull requests triageable and findable.

## Rule

- Every issue has exactly one native type (Bug, Feature, or Task) — GitHub-defined and not customizable.
- Every issue and every pull request carries at least one label other than the triage markers `needs-type` and `needs-label`.
- Labels are arbitrary and repo-defined; every label counts except the triage markers `needs-type` (native type incomplete) and `needs-label` (label requirement
  incomplete), which mark the respective metadata aspect as untriaged.
- Where applicable, area labels (e.g., `area/api`, `area/docs`) are an optional convention; they are not separately validated.
- Native type and labels are independent metadata layers and are never inferred from each other.
- Pull requests have no native type; only the label requirement applies to them.
- Automated dependency updates carry the `dependencies` label.

## Enforcement

- **Pipeline**: Issue triage assists metadata in `eg-issue-metadata.yaml` with two independent triage labels — `needs-type` until the native type is set and
  `needs-label` until a content label is set; each aspect is handled only for the event actions that select it (`typed`/`untyped` for the type aspect,
  `labeled`/`unlabeled` for the label aspect) and the workflow never fails; pull request metadata is gated in the dedicated `EG PR Metadata` workflow
  (`.github/workflows/eg-pr-metadata.yml`, `pr-metadata` and `pr-issue-ref` jobs, blocking), not in `eg-pipeline.yml`.
- Item metadata validation lives in `.github/workflows/tools/check_item_metadata.py` (an item is an issue or a pull request). The native type check and the
  label check are independent: `typed` and `untyped` events validate only the native type, `labeled` and `unlabeled` events validate only the labels, and
  `opened` and `edited` events validate both. Pull request `opened` and `unlabeled` events settle for 30 seconds and re-fetch the current pull request before
  validation, so metadata set right after the event wins over the event snapshot; `labeled`, `synchronize`, and `reopened` events validate the event snapshot
  without sleeping. `edited` does not trigger the metadata workflow; later body edits require a new `synchronize` or a manual rerun. Label events revalidate the
  pull request without rerunning the full EG pipeline.
- Violations are blocking for pull requests; the issue triage workflow only assists.

## Examples

### ✅ Good

```text
Issue labels: bug, area/api (native type: Bug)
Issue labels: feature (native type: Feature)
PR labels: area/api
Dependabot PR labels: dependencies
```

### ❌ Bad

```text
Issue labels: (none) # missing label
Issue labels: needs-type # only a triage marker does not count
Issue labels: needs-label # only a triage marker does not count
PR labels: (none) # missing label
```

## References

- Related: EG-DEV-30 (Pull requests reference issues unless explicitly exempt)
- Related: EG-DEV-51 (Issue and pull request templates are provided)
