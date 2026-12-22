<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- EG-GIT-22: DCO sign-offs must come from a human, never from an AI agent ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- EG-GIT-23: fully AI-authored commits require a human as Author or Co-Author who carries responsibility
  ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- EG-REV-15: PR descriptions and issue texts drafted with AI must be written for human readers; agent-only details belong in a collapsed `<details>` block
  ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- EG-CI-09: every workflow job sets an explicit `name:` attribute stating what it ensures, with the enforced rule ID and a colon as prefix; inner job names are
  never pinned, a single stable aggregate job per workflow may be ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- Issue triage workflow `issue.yaml` labels untriaged issues with `needs-triage` and posts guidance instead of a failing metadata check; pull request metadata
  validation moved into the CI workflow as job `EG-GIT-17: PR type and label are set` ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- EG-SEC-14: workflow actions are pinned to full commit SHAs, enforced by a pipeline scan
  ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- Pipeline checks for commit messages (EG-GIT-01–03, commitlint), workflow hygiene (EG-CI-03/06), changelog format (EG-DOC-08) and the tool coverage floor of 80
  percent (EG-TST-05) ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- Development versions on `main`: `.guidelines-version` and the plugin `version` carry the intended next release as a `-dev.0` SemVer prerelease between
  releases; automatic release finalization skips dev-marked versions ([#111](https://github.com/johkoenig/engineering-guidelines/issues/111))

### Changed

- EG-GIT-21: hybrid attribution format — Variant A (human Author) uses a single `Assisted-by: <model>` line; Variant B (AI Author) keeps
  `Co-Authored-By: <human>` + `AI: <model>` ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- EG-COD-01 inverted: code comments document the code itself; AI assistance is recorded in the commit per EG-GIT-21, never in code comments
  ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- EG-CI-07, EG-CI-08, EG-REV-01, EG-REV-14: removed exact head SHA specificity; branch protection rulesets enforce up-to-date branches automatically
  ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- PR template: removed redundant checkboxes (exact head SHA, CI green, all review gates, coverage floor); added AI disclosure section, Summary guidance, and
  collapsible agent-only details block ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- CI workflow split into small, fast, parallel jobs named `<rule-id>: <subject> <verb phrase>`; the aggregate job `EG-CI-01: all checks are green before merge`
  aggregates them and is the only pinned required check on pull requests ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- EG-CI-03 and EG-DOC-08 upgraded from review/convention to pipeline enforcement ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))
- The aggregate CI gate runs on all events and tolerates skipped pull-request-only jobs on pushes, so the release automation receives its signal on merge
  commits; the required pin still blocks only pull request merges ([#111](https://github.com/johkoenig/engineering-guidelines/issues/111))

### Deprecated

### Removed

- EG-COD-02: redundant; AI attribution is fully covered by EG-GIT-21 ([#106](https://github.com/johkoenig/engineering-guidelines/issues/106))
- `issue-metadata.yml` workflow: replaced by the `issue.yaml` triage bot and the CI-integrated pull request metadata check
  ([#110](https://github.com/johkoenig/engineering-guidelines/issues/110))

### Fixed

- Draft and publish PATCHes now preserve the complete release identity, verify read-after-write tag binding, and offer a strictly guarded release-ID recovery
  for published `untagged-…` placeholders ([#103](https://github.com/johkoenig/engineering-guidelines/issues/103))
- The release workflow waited for a stale CI check name after the job renames; it now waits for the aggregate check
  `EG-CI-01: all checks are green before merge`, guarded by a contract test against ci.yml
  ([#111](https://github.com/johkoenig/engineering-guidelines/issues/111))
- The issue triage bot decided on the stale event snapshot and could stamp `needs-triage` on issues whose metadata was set right after creation; it now
  re-fetches the current issue state after a configurable delay (`TRIAGE_DELAY_SECONDS`, 30 s) and runs serialized per issue
  ([#113](https://github.com/johkoenig/engineering-guidelines/issues/113))

### Security

- Release finalization runs automatically after version rollouts on `main`, using a scoped `RELEASE_TOKEN` only after exact-head CI; draft normalization, exact
  tagging, publishing, and health checks are idempotent and fail closed ([#101](https://github.com/johkoenig/engineering-guidelines/issues/101))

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
[unreleased]: https://github.com/johkoenig/engineering-guidelines/compare/v1.3.0...HEAD
