<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- CI gates for EG-DEV-30 (pull requests must reference an issue, dependabot exempt) and EG-DOC-32 (documentation link checker for internal links, anchors, and
  external URL forms), with root and template tool copies ([#122](https://github.com/johkoenig/engineering-guidelines/issues/122))
- CI pinning gate EG-COD-22: `requirements-ci.txt` hard-pins the CI toolchain, `.github/workflows/Tools/check_pinned_installs.py` rejects unpinned installs;
  previously unpinned CI installs are now pinned ([#124](https://github.com/johkoenig/engineering-guidelines/issues/124))
- Hardened EG-DOC-41 (entry length/ticket checks with baseline), EG-LAW-21 (new completeness gate; four CI dependencies added to THIRD-PARTY-LICENSES.md), and
  EG-COD-11 (pipeline tools layout check) ([#130](https://github.com/johkoenig/engineering-guidelines/issues/130))
- New EG-SEC-32 dependency audit gate (pip-audit over the pinned manifest, known-unfixed list at the repository root); Dependabot now also watches the pip
  ecosystem ([#127](https://github.com/johkoenig/engineering-guidelines/issues/127))
- New gates: EG-SEC-10 secrets scan, EG-LAW-20 authors-vs-git check, and EG-SEC-12 authorship scan (contributor names and emails only in SPDX headers,
  AUTHORS.md, and ADR Deciders lines) ([#128](https://github.com/johkoenig/engineering-guidelines/issues/128))
- Gates EG-COD-20 (mypy --strict over root and template tools) and EG-COD-60 (ruff presence plus pydoclint Google-style completeness); all tools now meet both
  standards ([#126](https://github.com/johkoenig/engineering-guidelines/issues/126))

### Changed

- Pipeline renamed from `CI` to `EG`: `.github/workflows/ci.yml` becomes `.github/workflows/eg.yml` (root and template); job and step names drop the `EG-`
  prefix; required check is now `DEV-50: all checks are green before merge` ([#137](https://github.com/johkoenig/engineering-guidelines/issues/137))
- Pipeline tools moved from `tools/` to `.github/workflows/Tools/` (tests in `Test/`); workflows, rules, ADRs, and the template follow the new layout
  ([#135](https://github.com/johkoenig/engineering-guidelines/issues/135))
- Template workflows are kept in parity with root: Dependabot now watches `template/.github/workflows`, template action pins match root, and the template CI
  runs the action-pin and workflow-permission gates ([#129](https://github.com/johkoenig/engineering-guidelines/issues/129))
- Complete Redesign (V2): the rule catalog now lives in five subjects (code, docs, dev, sec, law); the development-version flow is adopted in EG-DEV-11.
  ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))

### Deprecated

### Removed

### Fixed

- The EG-DEV-21 branch-name check accepts native dependabot branch names, and the EG-DEV-31 metadata check accepts the `dependencies` label on pull requests
  ([#120](https://github.com/johkoenig/engineering-guidelines/issues/120))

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
[unreleased]: https://github.com/johkoenig/engineering-guidelines/compare/v1.3.0...HEAD
