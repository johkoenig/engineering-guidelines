<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Deprecated

### Removed

### Fixed

- EG-DEV-11: `check_rule_last_change.py` now enforces the post-release version rollover in pull requests — a stable base requires a semver-newer prerelease head
  — and the repository version moves to `2.1.1-dev.0` ([#198](https://github.com/johkoenig/engineering-guidelines/issues/198))

### Security

## [2.1.0] - 2026-12-26

### Added

- Dedicated `EG PR Metadata` workflow (`eg-pr-metadata.yml`) gates pull request metadata with its own required aggregate check, so late label changes revalidate
  metadata without rerunning the full EG pipeline ([#163](https://github.com/johkoenig/engineering-guidelines/issues/163))
- EG-LAW-11: `check_spdx_headers.py` now enforces an explicit format matrix with per-format comment-style and header-position validation; `.txt` is exempt as a
  format without comment syntax ([#157](https://github.com/johkoenig/engineering-guidelines/issues/157))

### Changed

- Standardized workflow names and filenames on the EG prefix: `EG PR Metadata` (`eg-pr-metadata.yml`), `EG Issue Metadata` (`eg-issue-metadata.yaml`),
  `EG Release Tag` (`eg-release-tag.yml`, root only) ([#191](https://github.com/johkoenig/engineering-guidelines/issues/191))
- Review wording is role-neutral in the review rules, EG-DEV-30, workflows, and documentation; AI autonomy mandates are removed; EG-DEV-40 is retitled to
  `Commits disclose the responsible operator` and limited to commits ([#169](https://github.com/johkoenig/engineering-guidelines/issues/169))
- EG-DOC-30: fence style stated explicitly — backtick fences with a language on the opening fence, a bare closing fence, one fence per example, literal fenced
  content; the CommonMark contract test now covers all Markdown documents ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-DEV-30: retitled with binding `MUST`; traceability is the default, exemptions only via `dependabot[bot]` or labels `small-fix`/`release`/`documentation`
  ([#178](https://github.com/johkoenig/engineering-guidelines/issues/178), [#163](https://github.com/johkoenig/engineering-guidelines/issues/163))
- EG-DEV-21: rule retitled to `Branches are prefixed, lowercase, and deleted on merge`; enforcement now separates the automated branch-name check from the
  owner-managed delete-on-merge repository setting ([#179](https://github.com/johkoenig/engineering-guidelines/issues/179))
- Pull request metadata: EG workflow triggers reduced to `opened`/`synchronize`/`reopened`; the `EG PR Metadata` workflow keeps `labeled`/`unlabeled` and
  settles `opened`/`unlabeled` with a 30-second API re-fetch ([#160](https://github.com/johkoenig/engineering-guidelines/issues/160))
- Label criteria softened for issues and pull requests: every label except `needs-triage` counts
  ([#160](https://github.com/johkoenig/engineering-guidelines/issues/160), [#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Renamed `check_issue_metadata.py` to `check_item_metadata.py` (an item is an issue or a pull request) and the issue workflow to `EG Issue Metadata` with
  `cancel-in-progress: true` and action-specific delays ([#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Issue triage rewrites its guidance comment to a completion notice when `needs-triage` is removed; new comments carry a marker, historical comments stay
  untouched ([#166](https://github.com/johkoenig/engineering-guidelines/issues/166))
- EG-LAW-20: `check_authors.py` resolves git identities through a fail-closed hierarchy — GitHub handle (offline from noreply email), then exact,
  case-insensitive, and umlaut-normalized name matching ([#195](https://github.com/johkoenig/engineering-guidelines/issues/195))
- Root SemVer handling consolidated on the pinned `semver` library (3.2.2) in `rule_metadata.py` and `release_tag.py`; license and provenance added to
  `THIRD-PARTY-LICENSES.md` ([#186](https://github.com/johkoenig/engineering-guidelines/issues/186))
- Root release automation supports SHA-256 commit IDs in addition to SHA-1 ([#187](https://github.com/johkoenig/engineering-guidelines/issues/187))

### Deprecated

- The `template/` directory is deprecated as of 2.1.0; the root workflows and tools are the reference implementation, and `template/` will be removed in 3.0.0
  ([#183](https://github.com/johkoenig/engineering-guidelines/issues/183))

### Removed

- EG-DEV-22 retired (ID never reused); its history-rewrite policy moved to EG-DEV-20 (`Protected branches require pull requests and reject history rewrites`),
  including removal of the stale branch-protection test claim ([#180](https://github.com/johkoenig/engineering-guidelines/issues/180))

### Fixed

- Merged example fences in twelve rule files: an outer four-backtick fence swallowed the good/bad headings and following rule sections; each example now renders
  as its own fenced block, guarded by a CommonMark contract test ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-DOC-31: the bad table example keeps its aligned form again — `compact_tables.py` no longer rewrites tables inside fenced code blocks, which are literal
  examples ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-COD-60: the good Python example now carries the enforced docstring type hints, Java/Javadoc examples were added, and a contract test guards the example
  against the pydoclint gate ([#171](https://github.com/johkoenig/engineering-guidelines/issues/171))
- Issue templates declared `description` instead of the GitHub-required `about` frontmatter key and failed to load; all six template copies now use `about`, and
  a new repository-contract test guards the field ([#158](https://github.com/johkoenig/engineering-guidelines/issues/158))
- EG-DEV-31 rule and metadata gates prescribed conflicting label sets; rule, triage bot, and gates now share one criteria definition
  ([#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Root aggregates accepted `skipped` needed jobs on every event, so unexpectedly skipped required jobs could pass; `check_aggregate_gate.py` now requires
  `success` on `pull_request`, allows `skipped` on `push` only for allowlisted jobs ([#185](https://github.com/johkoenig/engineering-guidelines/issues/185))

### Security

## [2.0.0] - 2026-12-25

### Added

- New pipeline gates for EG-COD-10 (layer structure), EG-COD-31 (distinct return types), and EG-COD-40 (exception handling); EG-SEC-32 now names PHP/Composer as
  ecosystem example ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))
- Consumer configuration `.eg.yaml` for explicit, owned, and expiring rule deviations, defined by ADR-0003, the structure document `docs/eg-conf-structure.md`,
  and the JSON Schema `eg.schema.json`, with CI validation via the new `eg-config` gate ([#143](https://github.com/johkoenig/engineering-guidelines/issues/143))

### Changed

- V2.2 rule curation: eight rules removed (EG-COD-21/23/24/53/54, EG-DEV-12/32/33) and fourteen refined; the catalog now comprises 46 rules with fewer review
  rules and language-specific enforcement examples ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))
- Complete Redesign (V2): the rule catalog now lives in five subjects (code, docs, dev, sec, law); the development-version flow is adopted in EG-DEV-11.
  ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))

### Deprecated

### Removed

- Completed the v1→v2 migration: `.eg.yaml` `guidelines_version` is now the sole version source; the legacy version file and compatibility references were
  removed ([#143](https://github.com/johkoenig/engineering-guidelines/issues/143))

### Fixed

### Security

## [1.3.0] - 2026-12-21

### Added

- README is the authoritative source for repository-status and stable rule-ID policies; stale contributor status is removed
  ([#86](https://github.com/johkoenig/engineering-guidelines/issues/86))
- The README defines rule-conflict escalation, owner decisions, and synchronized updates across enforcement artifacts
  ([#87](https://github.com/johkoenig/engineering-guidelines/issues/87))

### Changed

- EG-CI-07, EG-CI-08, and EG-REV-14 require exact-revision CI evidence, post-merge verification, and final-diff review
  ([#89](https://github.com/johkoenig/engineering-guidelines/issues/89))
- EG-TST-09 and EG-TST-10 require failure classification and visible not-run evidence for unavailable dependencies
  ([#90](https://github.com/johkoenig/engineering-guidelines/issues/90))
- EG-COD-08 requires pinned-dependency exception verification, narrow catches, and privacy-safe diagnostics; EG-PRV-10 links the privacy rules
  ([#91](https://github.com/johkoenig/engineering-guidelines/issues/91))
- EG-REV-01 allows visible acceptance comments in single-maintainer repositories when the platform blocks self-approval
  ([#98](https://github.com/johkoenig/engineering-guidelines/issues/98))

### Fixed

- EG-GIT-17 defines independent native issue types and labels, with template defaults, validation, and a backfill path
  ([#92](https://github.com/johkoenig/engineering-guidelines/issues/92))
- EG-GIT-12 allows `chore` and `vibe` work-branch prefixes and adds an executable branch-name check
  ([#85](https://github.com/johkoenig/engineering-guidelines/issues/85))
- EG-COD-02 defers Author and Co-Author selection to EG-GIT-21 so both AI authorship variants remain valid
  ([#84](https://github.com/johkoenig/engineering-guidelines/issues/84))

### Security

- A manually dispatched release workflow validates version metadata and creates or verifies tags on the exact release commit
  ([#88](https://github.com/johkoenig/engineering-guidelines/issues/88))

## [1.2.0] - 2026-12-21

### Added

- EG-REV-13: every confirmed review finding must produce a durable preventive artifact (rule + enforcement mechanism) before the review closes
  ([#73](https://github.com/johkoenig/engineering-guidelines/issues/73))
- EG-TST-07: changes to routing, authentication, or data-path behavior require real protocol tests against the exact proposed revision before merge
  ([#74](https://github.com/johkoenig/engineering-guidelines/issues/74))
- EG-TST-08: tests must assert exact expected statuses/content, reject server errors, compare complete resource sets, and prove byte identity without shell
  command substitution; negative controls must fail on mutations ([#75](https://github.com/johkoenig/engineering-guidelines/issues/75))

### Changed

- EG-GIT-21 pins the commit message structure and allows both AI authorship variants: the author is git metadata only, never a message line; with AI assistance
  either the human developer or the AI tool is the Author and the other party is the Co-Author, with the `AI: <model>` line mandatory in both variants; without
  AI assistance no trailers are added ([#77](https://github.com/johkoenig/engineering-guidelines/issues/77),
  [#79](https://github.com/johkoenig/engineering-guidelines/issues/79))

## [1.1.0] - 2026-12-20

### Added

- EG-GIT-21: AI authorship attribution — human remains Author, AI tool is Co-Author (with logo), specific model stated on its own line
  ([#67](https://github.com/johkoenig/engineering-guidelines/issues/67))

### Changed

- EG-GIT-12 now allows technical branch prefixes (`fix`, `feat`, `feature`, `release`, `maint`, `dependabot`) in addition to author initials
  ([#60](https://github.com/johkoenig/engineering-guidelines/issues/60))
- EG-CI-01 now allows multiple parallel workflows as long as every PR and push to `main` is covered by blocking gates; large verifications should be split into
  parallel jobs/workflows or matrix jobs ([#61](https://github.com/johkoenig/engineering-guidelines/issues/61))
- EG-DOC-08 now references Keep a Changelog 1.1.0 as the normative changelog format; EG-DOC-09 (explicit category list) is removed as redundant
  ([#65](https://github.com/johkoenig/engineering-guidelines/issues/65))
- EG-GIT-19 weakened: self-approval is permitted in single-maintainer repositories when no other person is available to cross-check
  ([#68](https://github.com/johkoenig/engineering-guidelines/issues/68))
- EG-DOC-01 extended: issues, pull requests and project-related communication must be written in English
  ([#69](https://github.com/johkoenig/engineering-guidelines/issues/69))

## [1.0.0] - 2026-12-19

### Added

- Initial release: engineering guidelines (Markdown, Git, documentation, dependencies, coding, testing, privacy, security, CI/CD, code review, license,
  reproducibility, project structure) with stable rule IDs, the template repository, and the `engineering-guidelines` plugin with the `apply-guidelines` and
  `orchestrate-dev-stream` skills ([#2](https://github.com/johkoenig/engineering-guidelines/issues/2),
  [#4](https://github.com/johkoenig/engineering-guidelines/issues/4))

[1.0.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.0.0
[1.1.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.1.0
[1.2.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.2.0
[1.3.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.3.0
[2.0.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v2.0.0
[2.1.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v2.1.0
[unreleased]: https://github.com/johkoenig/engineering-guidelines/compare/v2.1.0...HEAD
