---
id: EG-DEV-24
title: Consumer configuration is valid and deviations are explicit
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Consumer configuration is valid and deviations are explicit

## Purpose

The `.eg.yaml` file pins the applied guidelines version and records intentional rule deviations. An invalid configuration would silently misapply the rule
catalog.

## Rule

The consumer `.eg.yaml` file must be valid:

- It validates against the JSON Schema `eg.schema.json` (required fields, correct data types, valid enums, no disallowed properties)
- Every deviation references a **known rule ID** from the catalog
- A deviation with status `open` is **not approved** and keeps CI or review blocked
- A `temporary` deviation must not be **expired** (`review_by` not before the current date)
- A `standing` deviation must not be **overdue for review**
- `review_by` is never before `approved_at`
- A missing `.eg.yaml` is allowed — repositories without deviations are not forced to adopt the file

## Enforcement

- **Pipeline**: The `eg-config` job runs `.github/workflows/tools/check_eg_config.py`, which validates the schema and the semantic rules of ADR-0003
- Violations are blocking

## Examples

### ✅ Good

```yaml
guidelines_version: 3.0.0
guidelines_repository: https://github.com/johkoenig/engineering-guidelines
schema_version: 1
deviations:
  - rule: EG-COD-60
    status: approved
    type: temporary
    approved_at: 2027-01-01
    review_by: 2027-02-01
```

### ❌ Bad

```yaml
deviations:
  - rule: EG-XXX-99 # unknown rule ID
    status: open # not approved, keeps CI blocked
  - rule: EG-COD-60
    status: approved
    type: temporary
    approved_at: 2027-01-01
    review_by: 2026-01-01 # expired
```

## References

- ADR: [ADR-0003](../docs/adr/0003-eg-yaml-deviations.md)
- Config: [docs/eg-conf-structure.md](../docs/eg-conf-structure.md), [eg.schema.json](../eg.schema.json)
- Tool: `.github/workflows/tools/check_eg_config.py`
