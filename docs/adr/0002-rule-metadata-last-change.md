<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0002: Rule metadata — last-change version marker instead of subject

- Status: accepted
- Deciders: Johannes König (project owner)
- Date: 2026-12-23
- Technical Story: tracking issue [#115](https://github.com/johkoenig/engineering-guidelines/issues/115)

## Context and Problem Statement

ADR-0001 defined five frontmatter fields per rule, including `subject`. The subject is derivable from the ID prefix (`EG-<SUBJECT>-<NN>`), so storing it
duplicates information. At the same time, consumers need a per-rule signal showing which rules changed since their pin and must be re-checked against their own
repository; the changelog answers that only at catalog level.

Refinement during review (2026-12-23, before the first V2 release): the signal was first implemented as an ISO date. A date compares against a pin *date*, but
consumers pin a *version*; the owner pivoted the marker to a full version so that the upgrade question "which rules changed between my pin 2.0.0 and 2.1.0?"
answers directly with a semver comparison, and so that the marker identifies the release that introduced the change.

## Decision Drivers

- No duplicated metadata: every field must carry information that is not derivable from the others
- Consumers must be able to re-check exactly the rules that changed since their pinned version
- The signal must be machine-checkable in CI
- The marker must stay unambiguous across development cycles (a bare `dev` is not)

## Considered Options

- Drop `subject` and add `last-change` as an ISO date
- Drop `subject` and add `last-change` as a bare `dev` flag
- Drop `subject` and add `last-change` as the full version of the last change

## Decision Outcome

Chosen option: "Drop `subject`, add `last-change` as the full version of the last change", because the subject is fully derivable from the ID prefix via the
five fixed prefix pairs, and a version marker — unlike a date — compares directly against a consumer's pinned version and names the release that introduced the
change.

Rule files carry exactly five frontmatter fields: `id`, `title`, `enforcement`, `binding`, `last-change`. The `subject` field is replaced by `last-change`; the
field count stays five.

`last-change` is the full current version from `.guidelines-version`, normalized without a leading `v` (for example `2.0.0-dev.0` during development, `2.0.0` at
release). A marker is valid if and only if:

- it equals the current version, or
- it is a plain release version (no pre-release suffix) that is semver-older than the current version.

A pre-release marker that differs from the current dev version is invalid: during development only the current dev marker may appear, which forces every rule
file to be stamped with the release version when the release is cut. A plain release marker that is not older than the current version is invalid as well.

Every change to a rule file sets its marker to the current version; `.github/workflows/Tools/check_rule_last_change.py` verifies in CI that every rule file
changed in a pull request carries the current marker. Consumers re-check the rules whose marker is semver-newer than their pinned version; the generated index
view "By last change" lists them with their markers, newest first.

Enforcement: the shared module `.github/workflows/Tools/rule_metadata.py` implements marker parsing, validation, and version comparison; the index generator
validates the field set, the ID prefix, and the marker against the current version.

### Consequences

- Good, because no metadata duplicates information that is derivable from the ID.
- Good, because consumers answer the upgrade question with a semver comparison against their pin, covering patches and skipped versions.
- Good, because the marker names the release that introduced a change, which is the information a consumer needs.
- Bad, because every change to a rule file must bump `last-change` to the current version; the CI check catches forgotten bumps.
- Good, because release stamping is automated: `.github/workflows/Tools/stamp_release_markers.py` replaces every prerelease marker with the release version when
  the release commit is prepared (without a semver comparison), and the rule-index CI gate rejects any leftover prerelease marker once `.guidelines-version` is
  a plain release version, which also blocks `.github/workflows/Tools/release_tag.py` finalization.

## More Information

- Supersedes the rule-metadata section of [ADR-0001](0001-rule-catalog-v2.md)
- Rule catalog: [rules/index.md](../../rules/index.md)
- Shared marker logic: `.github/workflows/Tools/rule_metadata.py`
- Bump check: `.github/workflows/Tools/check_rule_last_change.py`
- Release stamping: `.github/workflows/Tools/stamp_release_markers.py` — run before committing the release commit, after `.guidelines-version` carries the
  suffix-less release version; it stamps every prerelease `last-change` marker to the release version and refreshes the rule index
