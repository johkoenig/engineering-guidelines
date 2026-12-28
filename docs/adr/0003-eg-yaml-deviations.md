<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0003: Consumer configuration .eg.yaml for explicit rule deviations

- Status: accepted
- Deciders: Johannes König (project owner)
- Date: 2026-12-24
- Clarification: 2026-12-28 (see below)
- Technical Story: [#143](https://github.com/johkoenig/engineering-guidelines/issues/143)

## Context and Problem Statement

Consumer repositories pin the engineering guidelines through `guidelines_version` in [`.eg.yaml`](../../.eg.yaml), but intentional deviations from individual
rules are only described in prose. This makes exceptions difficult to discover, scope, approve, expire, and verify in CI. Missing implementations must not be
confused with accepted deviations: a rule whose CI gate does not exist yet is an implementation task, not a deviation.

Deviations are consumer-specific and can contain private context, so they cannot live in the public guideline catalog. They need a machine-readable,
consumer-local configuration that CI can validate.

## Decision Drivers

- Deviations must be discoverable, scoped, owned, approved, and expiring — not buried in prose
- Missing implementations are implementation tasks and must never be recorded as deviations
- Validation must be machine-checkable in CI against a JSON Schema
- YAML matches existing repository conventions and is already machine-readable; JSON or XML were rejected
- Central deviations in the public guideline repository were rejected because deviations are consumer-specific
- Only the owner approves deviations
- Safety and platform boundaries must remain non-deviable
- The v1 compatibility file is removed; `.eg.yaml` is the sole version source

## Considered Options

- Prose-only deviations: rejected because they are not machine-checkable and are easy to overlook
- Central deviations in the public guideline repository: rejected because deviations are consumer-specific and can contain private context
- JSON or XML instead of YAML: possible, but YAML matches existing repository conventions and is already machine-readable
- Keeping a separate version file: insufficient because it cannot represent scoped, owned, and expiring deviations

## Decision Outcome

Chosen option: "Consumer-local `.eg.yaml` with an explicit deviations list", because it makes exceptions machine-checkable while keeping them local to the
consuming repository.

Each consumer repository carries a `.eg.yaml` at its root. It starts with the pinned guideline version and the guideline repository URL, followed by
`schema_version` and an explicit `deviations` list; an empty list is valid. The authoritative structure is documented in
[docs/eg-conf-structure.md](../eg-conf-structure.md) and enforced by the machine-readable JSON Schema [eg.schema.json](../../eg.schema.json). YAML does not
provide a schema-location header; CI binds `.eg.yaml` to `eg.schema.json` through `schema_version` and the repository tooling. The optional top-level `schema`
field remains allowed as a convention pointing to the schema location. YAML comments introduced by `#` are allowed and ignored by parsers; they can document
examples or decisions but do not replace the structure document or the schema.

Top-level fields: `guidelines_version` (pinned guideline version), `guidelines_repository` (HTTPS URL of the catalog), `schema_version` (version of the
`.eg.yaml` format itself), and `deviations` (list of deviations). Deviation fields: `rule` (affected rule ID), `status` (`temporary`, `standing`, or `open`),
optional `paths` (glob patterns; without them the deviation applies repository-wide), `reason`, `owner`, `approved_at`, `review_by`, and optional `issue`. Dates
are quoted ISO 8601 calendar dates.

Semantics: `temporary` deviations expire at `review_by`; `standing` deviations remain active but require periodic review; `open` deviations are not accepted and
keep CI or review blocked. Valid deviations apply only to the matching rule and path scope. Unknown rule IDs, invalid configuration, and expired deviations fail
validation. Only the owner approves deviations. Safety and platform boundaries remain non-deviable. Missing implementations such as CI gates, compact tables, or
SPDX headers are not deviations and remain implementation tasks.

`.eg.yaml` is the sole authoritative version source for the **EG pin**. `guidelines_version` is normalized without a leading `v` and is used directly by rule
metadata and release tooling. The v1 compatibility file is removed during the v2 migration; no generated copy is required.

> **Clarification (2026-12-28):** `guidelines_version` is authoritative for the EG pin and EG-internal markers only. It is **not** a universal consumer
> project-version source. Consumer project versions for EG-DOC-41 changelog validation are declared explicitly via the `project_version_source` mapping (`file`
> \+ `selector`) in `.eg.yaml`, pointing to the project's native version manifest (e.g. `pyproject.toml`, `pom.xml`, `appinfo/info.xml`). See
> [EG-DOC-41](../../rules/EG-DOC-41.md) and [docs/eg-conf-structure.md](../eg-conf-structure.md) for details.

Enforcement: `.github/workflows/tools/eg_config.py` implements loading, schema validation, and the semantic checks; `.github/workflows/tools/check_eg_config.py`
runs them in CI as the `eg-config` job of the EG workflow.

### Consequences

- Good, because deviations become discoverable, scoped, owned, approved, and expiring, and CI verifies them against a JSON Schema.
- Good, because missing implementations stay distinguishable from accepted deviations: only the latter belong in `.eg.yaml`.
- Good, because the v1 compatibility file is removed and every tool reads the same `.eg.yaml` pin.
- Bad, because consumers must maintain a second configuration file; the template ships a starting `.eg.yaml` to keep the effort low.
- Bad, because `open` deviations intentionally keep CI blocked until the owner approves them; proposing a deviation without owner approval is a visible,
  blocking state by design.

## More Information

- Issue: [#143](https://github.com/johkoenig/engineering-guidelines/issues/143)
- Structure document: [docs/eg-conf-structure.md](../eg-conf-structure.md)
- JSON Schema: [eg.schema.json](../../eg.schema.json)
- Rule catalog: [rules/index.md](../../rules/index.md)
- ADR-0001: [0001-rule-catalog-v2.md](0001-rule-catalog-v2.md) — extending the rule catalog
- ADR-0002: [0002-rule-metadata-last-change.md](0002-rule-metadata-last-change.md) — version markers and `.eg.yaml`
