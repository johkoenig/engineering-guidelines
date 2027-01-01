<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

<!-- markdownlint-disable MD013 -- EG-DOC-41 excludes invisible URL targets from entry length. -->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- EG-DEV-24: new rule — .eg.yaml configuration validation with explicit deviations; eg-config job carries the rule ID ([#244](https://github.com/johkoenig/engineering-guidelines/issues/244))
- EG-DEV-12: new rule — versions never decrease and releases are unique and strictly ascending ([#224](https://github.com/johkoenig/engineering-guidelines/issues/224))
- Define standard rule file template with fixed section order and normative/informative classification via ADR-0005 ([#216](https://github.com/johkoenig/engineering-guidelines/issues/216))

### Changed

- Central glossary for cross-cutting terms (accompanying code, third-party code, consumer); rules reference it ([#251](https://github.com/johkoenig/engineering-guidelines/issues/251))
- EG-COD-10/EG-COD-60: accompanying-code exemption from the layer requirement and idiomatic documentation placement clarified ([#249](https://github.com/johkoenig/engineering-guidelines/issues/249))
- EG-LAW-21/EG-SEC-20: generalize rule texts for consumer-side implementations (manifest set, scanning tools) ([#247](https://github.com/johkoenig/engineering-guidelines/issues/247))
- EG-DEV-31: split issue metadata checks into independent type and label validations with triage labels `needs-type`/`needs-label` ([#242](https://github.com/johkoenig/engineering-guidelines/issues/242))
- EG 3.0: third-party code exemptions (EG-DOC-30, EG-LAW-11, EG-COD-60, EG-SEC-10) ([#236](https://github.com/johkoenig/engineering-guidelines/issues/236))
- EG 3.0: consumer-deviation rule refinements (EG-DEV-11, EG-COD-40, EG-SEC-21, EG-DEV-50) ([#235](https://github.com/johkoenig/engineering-guidelines/issues/235))
- EG-DEV-11: reduce to format-only validation; history checks move to EG-DEV-12 ([#224](https://github.com/johkoenig/engineering-guidelines/issues/224))
- Introduce repo-config enforcement: reclassify EG-DEV-20, split EG-DEV-21, add EG-DEV-22 with API audit workflow ([#229](https://github.com/johkoenig/engineering-guidelines/issues/229))
- Migrate all rule files to the ADR-0005 template, add missing Examples sections, and enforce Rule-section purity ([#217](https://github.com/johkoenig/engineering-guidelines/issues/217))
- EG-DOC-41: require top Unreleased in dev, forbid it in final releases, roll to 2.2.0-dev.0 ([#212](https://github.com/johkoenig/engineering-guidelines/issues/212))
- EG-DOC-41: require one-line entries, a 140-code-point limit, and final ticket links ([#200](https://github.com/johkoenig/engineering-guidelines/issues/200))
- EG-DEV-11: allow SemVer and PEP 440 consumer versions with a strict suffix-less final-release contract ([#204](https://github.com/johkoenig/engineering-guidelines/issues/204))
- EG-COD-51: limit coverage measurement to productive code with an explicit scope boundary ([#208](https://github.com/johkoenig/engineering-guidelines/issues/208))

### Deprecated

### Removed

- Remove repo-config audit pipeline (`eg-repo-config.yml`, `check_repo_config.py`); type `repo-config` stays for one-time checks ([#229](https://github.com/johkoenig/engineering-guidelines/issues/229))
- **Breaking for 3.0.0:** Remove the deprecated `template/` directory; see the [migration guide](docs/eg-template-removal.md) ([#184](https://github.com/johkoenig/engineering-guidelines/issues/184))
- Remove rules EG-COD-12, EG-COD-13, EG-COD-30, EG-COD-50, EG-DOC-40; move guidance to PR template and CONTRIBUTING.md ([#227](https://github.com/johkoenig/engineering-guidelines/issues/227))
- Remove the agent-only details block and checklist entry from the pull request template ([#202](https://github.com/johkoenig/engineering-guidelines/issues/202))

### Fixed

- EG-DOC-41: resolve project version from explicit project_version_source instead of implicit EG pin ([#214](https://github.com/johkoenig/engineering-guidelines/issues/214))
- EG-DEV-11: enforce post-release version rollover and move to `2.1.1-dev.0` ([#198](https://github.com/johkoenig/engineering-guidelines/issues/198))

### Security

## [2.1.0] - 2026-12-26

### Added

- Dedicated `EG PR Metadata` workflow revalidates metadata on late label changes ([#163](https://github.com/johkoenig/engineering-guidelines/issues/163))
- EG-LAW-11: enforce SPDX header format, comment style, and position; exempt `.txt` ([#157](https://github.com/johkoenig/engineering-guidelines/issues/157))

### Changed

- Standardize EG workflow names and filenames for metadata, issues, and releases ([#191](https://github.com/johkoenig/engineering-guidelines/issues/191))
- Make review wording role-neutral, remove AI autonomy mandates, and retitle EG-DEV-40 ([#169](https://github.com/johkoenig/engineering-guidelines/issues/169))
- EG-DOC-30: require literal, language-tagged fences with one fence per example ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-DEV-30: require traceability and limit exemptions to bot or labels ([#178](https://github.com/johkoenig/engineering-guidelines/issues/178), [#163](https://github.com/johkoenig/engineering-guidelines/issues/163))
- EG-DEV-21: separate branch-name checks from delete-on-merge repository settings ([#179](https://github.com/johkoenig/engineering-guidelines/issues/179))
- Reduce EG triggers and retain metadata revalidation on label events ([#160](https://github.com/johkoenig/engineering-guidelines/issues/160))
- Label criteria softened for issues and pull requests: every content label counts ([#160](https://github.com/johkoenig/engineering-guidelines/issues/160), [#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Rename item metadata checks and add action-specific issue workflow delays ([#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Mark new triage comments and preserve historical comments ([#166](https://github.com/johkoenig/engineering-guidelines/issues/166))
- EG-LAW-20: resolve GitHub identities with fail-closed name matching ([#195](https://github.com/johkoenig/engineering-guidelines/issues/195))
- Pin SemVer handling and document license provenance ([#186](https://github.com/johkoenig/engineering-guidelines/issues/186))
- Root release automation supports SHA-256 commit IDs in addition to SHA-1 ([#187](https://github.com/johkoenig/engineering-guidelines/issues/187))

### Deprecated

- Deprecate `template/`; root tools are reference, with removal planned for 3.0.0 ([#183](https://github.com/johkoenig/engineering-guidelines/issues/183))

### Removed

- Retire EG-DEV-22 and move history-rewrite policy to EG-DEV-20 ([#180](https://github.com/johkoenig/engineering-guidelines/issues/180))

### Fixed

- Separate merged rule example fences and guard them with CommonMark tests ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-DOC-31: preserve literal fenced table examples in `compact_tables.py` ([#173](https://github.com/johkoenig/engineering-guidelines/issues/173))
- EG-COD-60: enforce typed Python and Javadoc examples with pydoclint ([#171](https://github.com/johkoenig/engineering-guidelines/issues/171))
- Use `about` in all issue template copies and guard it with contract tests ([#158](https://github.com/johkoenig/engineering-guidelines/issues/158))
- Unify EG-DEV-31 label criteria across rule, triage bot, and gates ([#161](https://github.com/johkoenig/engineering-guidelines/issues/161))
- Require successful needed jobs on pull requests and allowlisted skips on push ([#185](https://github.com/johkoenig/engineering-guidelines/issues/185))

### Security

## [2.0.0] - 2026-12-25

### Added

- Add layer, return-type, exception, and PHP/Composer pipeline gates ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))
- Add owned, expiring `.eg.yaml` deviations with schema and CI validation ([#143](https://github.com/johkoenig/engineering-guidelines/issues/143))

### Changed

- Curate V2.2 rules: remove eight and refine fourteen, leaving 46 rules ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))
- Complete V2 redesign with five subjects and EG-DEV-11 version flow ([#115](https://github.com/johkoenig/engineering-guidelines/issues/115))

### Deprecated

### Removed

- Make `.eg.yaml` `guidelines_version` the sole version source ([#143](https://github.com/johkoenig/engineering-guidelines/issues/143))

### Fixed

### Security

## [1.3.0] - 2026-12-21

### Added

- README is the authoritative source for repository-status and stable rule-ID policies; stale contributor status is removed ([#86](https://github.com/johkoenig/engineering-guidelines/issues/86))
- The README defines rule-conflict escalation, owner decisions, and synchronized updates across enforcement artifacts ([#87](https://github.com/johkoenig/engineering-guidelines/issues/87))

### Changed

- EG-CI-07, EG-CI-08, and EG-REV-14 require exact-revision CI evidence, post-merge verification, and final-diff review ([#89](https://github.com/johkoenig/engineering-guidelines/issues/89))
- EG-TST-09 and EG-TST-10 require failure classification and visible not-run evidence for unavailable dependencies ([#90](https://github.com/johkoenig/engineering-guidelines/issues/90))
- EG-COD-08: pin dependencies, narrow catches, and link EG-PRV-10 privacy rules ([#91](https://github.com/johkoenig/engineering-guidelines/issues/91))
- EG-REV-01 allows visible acceptance comments in single-maintainer repositories when the platform blocks self-approval ([#98](https://github.com/johkoenig/engineering-guidelines/issues/98))

### Fixed

- EG-GIT-17 defines independent native issue types and labels, with template defaults, validation, and a backfill path ([#92](https://github.com/johkoenig/engineering-guidelines/issues/92))
- EG-GIT-12 allows `chore` and `vibe` work-branch prefixes and adds an executable branch-name check ([#85](https://github.com/johkoenig/engineering-guidelines/issues/85))
- EG-COD-02 defers Author and Co-Author selection to EG-GIT-21 so both AI authorship variants remain valid ([#84](https://github.com/johkoenig/engineering-guidelines/issues/84))

### Security

- A manually dispatched release workflow validates version metadata and creates or verifies tags on the exact release commit ([#88](https://github.com/johkoenig/engineering-guidelines/issues/88))

## [1.2.0] - 2026-12-21

### Added

- EG-REV-13: require a durable preventive artifact for every confirmed review finding ([#73](https://github.com/johkoenig/engineering-guidelines/issues/73))
- EG-TST-07: require real protocol tests for routing, auth, and data-path changes ([#74](https://github.com/johkoenig/engineering-guidelines/issues/74))
- EG-TST-08: assert exact results and prove byte identity with failing negative controls ([#75](https://github.com/johkoenig/engineering-guidelines/issues/75))

### Changed

- EG-GIT-21: define commit structure and both AI authorship variants ([#77](https://github.com/johkoenig/engineering-guidelines/issues/77), [#79](https://github.com/johkoenig/engineering-guidelines/issues/79))

## [1.1.0] - 2026-12-20

### Added

- EG-GIT-21: attribute AI authorship with the responsible roles and model ([#67](https://github.com/johkoenig/engineering-guidelines/issues/67))

### Changed

- EG-GIT-12 now allows technical branch prefixes (`fix`, `feat`, `feature`, `release`, `maint`, `dependabot`) in addition to author initials ([#60](https://github.com/johkoenig/engineering-guidelines/issues/60))
- EG-CI-01: require blocking gates for every PR and push to `main` ([#61](https://github.com/johkoenig/engineering-guidelines/issues/61))
- EG-DOC-08: adopt Keep a Changelog 1.1.0 and remove redundant EG-DOC-09 ([#65](https://github.com/johkoenig/engineering-guidelines/issues/65))
- EG-GIT-19: permit self-approval only in single-maintainer repositories ([#68](https://github.com/johkoenig/engineering-guidelines/issues/68))
- EG-DOC-01 extended: issues, pull requests and project-related communication must be written in English ([#69](https://github.com/johkoenig/engineering-guidelines/issues/69))

## [1.0.0] - 2026-12-19

### Added

- Initial engineering guidelines release with stable IDs, template, and skills ([#2](https://github.com/johkoenig/engineering-guidelines/issues/2), [#4](https://github.com/johkoenig/engineering-guidelines/issues/4))

[1.0.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.0.0
[1.1.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.1.0
[1.2.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.2.0
[1.3.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v1.3.0
[2.0.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v2.0.0
[2.1.0]: https://github.com/johkoenig/engineering-guidelines/releases/tag/v2.1.0
[unreleased]: https://github.com/johkoenig/engineering-guidelines/compare/v2.1.0...HEAD
