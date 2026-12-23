<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0002: Rule metadata — last-change instead of subject

- Status: accepted
- Deciders: Johannes König (project owner)
- Date: 2026-12-23
- Technical Story: tracking issue [#115](https://github.com/johkoenig/engineering-guidelines/issues/115)

## Context and Problem Statement

ADR-0001 defined five frontmatter fields per rule, including `subject`. The subject is derivable from the ID prefix (`EG-<SUBJECT>-<NN>`), so storing it
duplicates information. At the same time, consumers need a per-rule signal showing which rules changed since their pin and must be re-checked against their own
repository; the changelog answers that only at catalog level.

## Decision Drivers

- No duplicated metadata: every field must carry information that is not derivable from the others
- Consumers must be able to re-check exactly the rules that changed since their pin
- The signal must be machine-checkable in CI

## Considered Options

- Keep all five fields and add a sixth `last-change` field
- Drop `subject` and add `last-change` as a version number
- Drop `subject` and add `last-change` as an ISO date

## Decision Outcome

Chosen option: "Drop `subject`, add `last-change` as an ISO date", because the subject is fully derivable from the ID prefix via the five fixed prefix pairs,
and a date — unlike a version — needs no per-rule release process and compares directly against a consumer's pin date.

Rule files carry exactly five frontmatter fields: `id`, `title`, `enforcement`, `binding`, `last-change`. The `subject` field is replaced by `last-change`; the
field count stays five. `last-change` is the ISO calendar date (YYYY-MM-DD) of the last change to the rule file; every change bumps it to the change date, and
same-day changes keep their date, which stays true. Consumers compare `last-change` against their pin date and re-check only the newer rules; the generated
index view "By last change" lists them newest first. Enforcement: the index generator validates the field set, the ID prefix, and the date format (never in the
future), and `tools/check_rule_last_change.py` verifies in CI that every rule file changed in a pull request carries a fresh date.

### Consequences

- Good, because no metadata duplicates information that is derivable from the ID.
- Good, because consumers re-check exactly the rules that changed since their pin, with a simple date comparison.
- Bad, because every change to a rule file must bump `last-change`; the CI check catches forgotten bumps on later days, while same-day changes intentionally
  keep their date.

## More Information

- Supersedes the rule-metadata section of [ADR-0001](0001-rule-catalog-v2.md)
- Rule catalog: [rules/index.md](../../rules/index.md)
- Bump check: `tools/check_rule_last_change.py`
