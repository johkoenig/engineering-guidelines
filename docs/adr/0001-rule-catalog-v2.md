<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0001: Engineering Guidelines V2 rule catalog

- Status: accepted (rule metadata superseded by [ADR-0002](0002-rule-metadata-last-change.md))
- Deciders: Johannes König (project owner)
- Date: 2026-12-23
- Technical Story: tracking issue [#115](https://github.com/johkoenig/engineering-guidelines/issues/115)

## Context and Problem Statement

The previous rule catalog had grown to 133 rules across 13 subjects with mixed enforcement annotations (pipeline, linter, pre-commit, review, convention). Many
rules were not machine-checkable, review rules accumulated small findings until nobody acted on them, and rule details were duplicated between documents and
configurations. The catalog needed a redesign in which every rule is checkable and the catalog stays lean enough to be followed.

## Decision Drivers

- Every rule must be checkable — pipeline first, review only when a machine check is infeasible
- The catalog stays lean: fewer rules that are followed rather than many that are ignored
- Single source of truth: rule details live in pinned configs, documents link instead of replicating
- Subject-derived IDs, stable from the first release; exactly one file per rule
- Deterministic tooling: formatted documents land in the repo and are verified in CI

## Considered Options

- Evolve the previous catalog incrementally (renumber and re-annotate in place)
- Clean redesign with positive selection: start empty and adopt only actively decided rules
- Keep a `prevention` enforcement category for structural impossibilities
- Keep a `convention` category for rules that cannot be checked

## Decision Outcome

Chosen option: "Clean redesign with positive selection", because incremental evolution would have kept unverifiable rules and duplicated knowledge alive.

The catalog consists of 46 rules in 5 subjects — code (`EG-COD`), docs (`EG-DOC`), dev (`EG-DEV`), sec (`EG-SEC`), law (`EG-LAW`) — one file per rule under
`rules/` with exactly five frontmatter fields (`id`, `title`, `subject`, `enforcement`, `binding`) plus a normative body whose first sentence states the
rationale. Enforcement is `pipeline` or `review` (`prevention` and `convention` were struck; linter and pre-commit are subsumed into `pipeline`, no git hooks).
Binding is `MUST` (absolute, a violation blocks) or `SHOULD` (the rule applies in general, defined exceptions are allowed; a violation without an applicable
exception is reported). IDs follow the subject prefix; 01–09 stay empty per subject and the groups start at 10, 20, 30, …; IDs are stable from the first
release; during the development phase rules may be renumbered to close gaps. Indexes are generated views (`rules/index.md`) that contain only links and titles —
the rule files remain the single source of truth.

### Consequences

- Good, because every rule is now machine-checkable or consciously human-reviewed, and the catalog is small enough to be read and followed.
- Good, because rule details live in pinned configs (for example `.markdownlint.yaml`, `commitlint.config.mjs`) instead of being duplicated in prose.
- Bad, because the redesign is a breaking change: previous deep links and rule IDs are gone; consumers pin a catalog version.
- Bad, because a pipeline rule without an implemented CI gate is a claim until the gate exists; the remaining gates are tracked in issue
  [#115](https://github.com/johkoenig/engineering-guidelines/issues/115).

## Extending the Rule Catalog

1. Open an issue that describes the problem the rule solves; every pull request references its issue unless an explicit exemption applies (EG-DEV-30).
2. Create exactly one file `rules/EG-<SUBJECT>-<NN>.md` with the frontmatter fields defined in [ADR-0002](0002-rule-metadata-last-change.md) and a normative
   English body whose first sentence states the rationale; carry SPDX headers and one H1, and set `last-change` to the change date.
3. Take the ID from the subject prefix; keep 01–09 empty and start new groups at 10, 20, 30, …; never renumber or reuse an ID.
4. Choose `enforcement: pipeline` by default and `review` only when a machine check is infeasible; choose `binding: MUST` by default and `SHOULD` only with
   defined exceptions named in the body.
5. Put rule details into the pinned config of the subject (for example `.markdownlint.yaml`) instead of duplicating them in prose; the project owner decides the
   rule set where no config exists.
6. Regenerate the index with `python3 .github/workflows/tools/generate_rule_index.py`; CI verifies its freshness.
7. Add a changelog entry with the issue link when the change is user-visible, and merge only with green CI and a human review.

## More Information

- Rule catalog: [rules/index.md](../../rules/index.md)
- MADR standard: [MADR](https://adr.github.io/madr/)
- Commit and version conventions: EG-DEV-10 and EG-DEV-11 in the catalog
