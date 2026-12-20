<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

- EG-GIT-12 now allows technical branch prefixes (`fix`, `feat`, `feature`, `release`, `maint`, `dependabot`) in addition to author initials
  ([#60](https://github.com/johkoenig/engineering-guidelines/issues/60))
- EG-CI-01 now allows multiple parallel workflows as long as every PR and push to `main` is covered by blocking gates; large verifications should be split into
  parallel jobs/workflows or matrix jobs ([#61](https://github.com/johkoenig/engineering-guidelines/issues/61))
- EG-DOC-08 now references Keep a Changelog 1.1.0 as the normative changelog format; EG-DOC-09 (explicit category list) is removed as redundant
  ([#65](https://github.com/johkoenig/engineering-guidelines/issues/65))

### Deprecated

### Removed

### Fixed

### Security

## [1.0.0] - 2026-12-19

### Added

- Initial release: engineering guidelines (Markdown, Git, documentation, dependencies, coding, testing, privacy, security, CI/CD, code review, license,
  reproducibility, project structure) with stable rule IDs, the template repository, and the `engineering-guidelines` plugin with the `apply-guidelines` and
  `orchestrate-dev-stream` skills ([#2](https://github.com/johkoenig/engineering-guidelines/issues/2),
  [#4](https://github.com/johkoenig/engineering-guidelines/issues/4))

[1.0.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.0.0
[unreleased]: https://github.com/johkoenig/engineering-guidelines/compare/v1.0.0...HEAD
