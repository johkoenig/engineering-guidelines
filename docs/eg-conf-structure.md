<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# .eg.yaml structure and deviation semantics

Authoritative structure document for the consumer-local configuration file `.eg.yaml` (ADR-0003,
[#143](https://github.com/johkoenig/engineering-guidelines/issues/143)). The machine-readable counterpart is the JSON Schema
[eg.schema.json](../eg.schema.json); CI validates `.eg.yaml` against it with `.github/workflows/tools/check_eg_config.py`. This document and the schema together
define the format; rule details remain in the rule files under [rules/](../rules/).

## Purpose

`.eg.yaml` lives at the root of every consumer repository. It pins the applied guideline version and lists every intentional deviation from individual rules
with its scope, owner, approval, and review or expiry date. Deviations are consumer-specific and may contain private context, so they stay in the consumer
repository instead of the public catalog. A missing implementation — a CI gate, a compact table, an SPDX header — is an implementation task and never a
deviation; only accepted deviations belong in this file.

## Top-level fields

| Field | Required | Description |
|---|---|---|
| `guidelines_version` | yes | Pinned guideline version; authoritative for EG-internal markers only, normalized without a leading `v`; a SemVer-only EG-internal marker (consumer project versions follow [EG-DEV-11](../rules/EG-DEV-11.md) in SemVer or PEP 440 and are declared via `project_version_source`) |
| `guidelines_repository` | yes | HTTPS URL of the guideline catalog |
| `schema_version` | yes | Version of the `.eg.yaml` format itself; currently `1`; CI binds the file to `eg.schema.json` through it |
| `schema` | no | Convention field pointing to the JSON Schema location; not required by YAML or JSON Schema |
| `project_version_source` | no | Explicit project-version source for EG-DOC-41 changelog validation; a mapping with exactly `file` and `selector`. Optional for repositories that do not run this check; EG-DOC-41 enforcement requires it and fails closed when absent |
| `deviations` | yes | List of deviations; an empty list is valid |

No other top-level fields are allowed (`additionalProperties: false`).

### `project_version_source` fields

| Field | Required | Description |
|---|---|---|
| `file` | yes | Repository-relative path of the file that declares the project version (e.g. `.eg.yaml`, `pyproject.toml`, `pom.xml`, `appinfo/info.xml`) |
| `selector` | yes | Format-native selector that identifies one static version value unambiguously (e.g. `guidelines_version`, `project.version`, `tool.poetry.version`, `metadata.version`, `__version__`, `/project/version`, `/info/version`, `version`) |

The checker resolves only the declared source. It never scans arbitrary manifests, infers a source from the changelog heading, or falls back to
`guidelines_version`. `guidelines_version` is the EG pin and is authoritative for EG-internal markers only; it is not a universal consumer project-version
source.

## Deviation fields

| Field | Required | Description |
|---|---|---|
| `rule` | yes | Affected rule ID (`EG-<SUBJECT>-<NN>`); must exist in the pinned rule catalog |
| `status` | yes | `temporary`, `standing`, or `open` (see semantics below) |
| `paths` | no | Glob patterns limiting the deviation; without this field it applies repository-wide |
| `reason` | yes | Rationale for the deviation |
| `owner` | yes | Owner who approves the deviation; only the owner approves |
| `approved_at` | yes | Approval date as quoted ISO 8601 calendar date (`YYYY-MM-DD`) |
| `review_by` | yes | Next review or expiry date as quoted ISO 8601 calendar date (`YYYY-MM-DD`) |
| `issue` | no | Tracking reference for the deviation |

Dates must be quoted strings in YAML: an unquoted `2099-01-01` is parsed by YAML as a date value and fails schema validation, which requires strings. No other
deviation fields are allowed.

## Status semantics

- `temporary`: the deviation expires at `review_by`; after that date it no longer applies and validation fails as expired
- `standing`: the deviation remains active but requires periodic review by `review_by`; an overdue review fails validation
- `open`: the deviation is proposed but not accepted; it keeps CI or review blocked and fails validation until the owner approves it (by setting `temporary` or
  `standing`) or removes it

A valid deviation applies only to the matching rule and path scope. Safety and platform boundaries remain non-deviable regardless of this file; approval always
stays with the owner.

## Validation

CI runs `.github/workflows/tools/check_eg_config.py` (job `eg-config` in the EG workflow). Validation fails when:

- `.eg.yaml` violates [eg.schema.json](../eg.schema.json): missing required fields, wrong data types, invalid enums, or disallowed properties
- a deviation references an unknown rule ID
- a deviation has status `open` (not approved; CI or review stays blocked)
- a `temporary` deviation is expired (`review_by` before the current date) or a `standing` deviation has an overdue review
- `review_by` is before `approved_at`

When no `.eg.yaml` exists, the check passes with a notice; repositories without deviations are not forced to adopt the file. A starting `.eg.yaml` remains in
the deprecated `template/` directory for informative reference until its removal in 3.0.0 ([ADR-0004](adr/0004-reference-implementation.md)).

## Example

```yaml
guidelines_version: 2.0.0-dev.0
guidelines_repository: https://github.com/johkoenig/engineering-guidelines
schema_version: 1
project_version_source:
  file: pyproject.toml
  selector: project.version
deviations:
  - rule: EG-DEV-20
    status: temporary
    reason: Synthetic example for a temporary repository-wide exception
    owner: example-owner
    approved_at: "2099-01-01"
    review_by: "2099-01-02"
  - rule: EG-DOC-11
    status: standing
    paths:
      - "**.md"
    reason: Synthetic example for a documentation-language exception
    owner: example-owner
    approved_at: "2099-01-01"
    review_by: "2099-01-02"
```

All names and dates in this example are synthetic. YAML comments introduced by `#` are allowed and ignored by parsers; they can document examples or decisions
but do not replace this structure document or the schema.
