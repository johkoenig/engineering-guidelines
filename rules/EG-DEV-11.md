---
id: EG-DEV-11
title: Versions follow SemVer or PEP 440 with a strict final-release contract
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Versions follow SemVer or PEP 440 with a strict final-release contract

## Purpose

Well-formed version strings; exactly one tagged release commit makes releases unambiguously identifiable.

## Rule

Consumer project versions follow either [Semantic Versioning 2.0.0](https://semver.org/) or [PEP 440](https://peps.python.org/pep-0440/), so each ecosystem can
use its native version format:

- **MAJOR** version for incompatible API changes
- **MINOR** version for backwards-compatible functionality
- **PATCH** version for backwards-compatible bug fixes
- The authoritative core is exactly **MAJOR.MINOR.PATCH**: three canonical numeric components without leading zeroes; epochs, extra release segments, and
  missing components are rejected in both syntax families
- **Suffixes** mark non-final versions: SemVer pre-release identifiers and build metadata, PEP 440 pre-release, post-release, development, and local segments
- **Terminology**: numeric prerelease identifiers are not build metadata — SemVer build metadata appears only after `+` (for example `2.0.0-dev.0+build.5`),
  while the numeric components of a pre-release suffix (for example the `0` in `2.0.0-dev.0`) are prerelease identifiers
- **PEP 440 development serial**: the trailing number of a development release segment (for example the `0` in `2.0.0.dev0`) is its development serial number
- **Development state**: PEP 440 development versions (`X.Y.(Z+1).dev0`, for example `2.0.0.dev0`) and SemVer pre-releases (for example `2.0.0-dev.0`) are valid
  version markers for the development state on main between releases; the release process stamps the final `X.Y.Z` version
- Only a suffix-less `X.Y.Z` version is a **final release** and eligible for a release tag; a tag may add the leading `v`, but no version suffix is allowed —
  `v1.2.3` is tag-eligible, while `v1.2.3-rc.1`, `v1.2.3.dev0`, and `v1.2.3+build.5` are not
- Each release has **exactly one commit** that carries the final release version
- That commit is **tagged** — release tags are the only tags
- When the release commit is prepared, every rule whose `last-change` marker is a pre-release is stamped with the release version

This rule validates version format only. Historical correctness of version numbers — never reducing a version, unique and strictly ascending releases, and the
pull-request rollover and base/head comparison — is governed by EG-DEV-12.

EG-internal version markers — the `.eg.yaml` `guidelines_version` pin and rule `last-change` markers — remain SemVer-only; their parsing, stamping, and index
generation are unchanged.

## Enforcement

- **Pipeline**: Release tagging checked in CI
- `.github/workflows/tools/release_tag.py` validates both syntax families and the strict suffix-less final-release contract
- `.github/workflows/tools/stamp_release_markers.py` stamps release markers
- `.github/workflows/tools/check_rule_last_change.py` verifies that changed rule files carry the current last-change version marker (ADR-0002)
- Violations are blocking

## Examples

### ✅ Good

```text
1.0.0          # final release, tag-eligible as v1.0.0
1.1.0          # new feature, backwards compatible (final)
1.1.1          # bug fix (final)
2.0.0-dev.0    # SemVer dev pre-release; 0 is a numeric prerelease identifier (non-final, never tagged)
2.0.0-rc.1     # SemVer release candidate (non-final, never tagged)
2.0.0-dev.0+build.5  # SemVer build metadata after + (non-final, never tagged)
2.0.0.dev0     # PEP 440 development release; 0 is the development serial (non-final, never tagged)
2.0.0a1        # PEP 440 alpha release (non-final, never tagged)
2.0.0.post1    # PEP 440 post release (non-final, never tagged)
```

### ❌ Bad

```text
v1.0           # missing patch component; versions carry no v prefix
1.2            # missing patch component
1.2.3.4        # extra release segment; exactly three components allowed
1!2.0.0        # epoch; only a three-component core is allowed
01.2.3         # leading zero; components are canonical numbers
2024.01.15     # date-based versioning; leading zeroes
```

## References

- External: [Semantic Versioning](https://semver.org/), [PEP 440](https://peps.python.org/pep-0440/)
- Related: EG-DEV-10 (Commit messages follow Conventional Commits)
- Related: EG-DEV-12 (Versions never decrease and releases are unique in history)
- Tool: `.github/workflows/tools/release_tag.py`, `.github/workflows/tools/stamp_release_markers.py`, `.github/workflows/tools/check_rule_last_change.py`
- ADR: [ADR-0002](../docs/adr/0002-rule-metadata-last-change.md)
