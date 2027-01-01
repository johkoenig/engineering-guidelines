---
id: EG-DEV-12
title: Versions never decrease and releases are unique in history
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Versions never decrease and releases are unique in history

## Purpose

Version numbers never decrease across pull requests and release history, so every new version unambiguously supersedes all previous ones.

## Rule

Version numbers follow SemVer 2.0.0 or PEP 440 precedence (format defined in EG-DEV-11) and obey these historical-integrity invariants:

- **Never reduce**: A version number must never be lower than any previously released or current version in the repository history, according to SemVer or PEP
  440 precedence
- **No duplicate releases**: A release (tagged final version) may only be created if that exact version does not already exist as a release in the repository
- **Strictly ascending**: Version numbers across the release history are strictly ascending; each new release has a higher precedence than all previous releases
- **Rollover check for all bases**: The newer-prerelease rollover check applies to all pull requests: when the pull-request base carries a stable version, the
  head must carry a newer prerelease version in either syntax family, so work continues directly with the next dev version after a release
- **Base/head comparison**: For every pull request, the head version must not be lower than the base version, including when the base carries a development
  version

Precedence first compares the numeric core across both syntax families; for the same core, a plain final release outranks every suffixed version; suffix
precedence within one family follows that family's standard; cross-family suffix comparisons that the core and final state do not decide fail closed with an
actionable ambiguity error.

## Enforcement

- **Pipeline**: Pull-request rollover and base/head comparison checked in CI
- `.github/workflows/tools/check_version_history.py` enforces the post-release rollover and the never-reduce base/head comparison in pull requests
- `.github/workflows/tools/release_tag.py` enforces unique, strictly ascending releases when tagging and rejects a release not newer than the previous main
  version
- Violations are blocking

## Examples

### ✅ Good

```text
base 2.1.0 (stable)  -> head 2.1.1-dev.0   # newer prerelease rollover after a release
base 2.1.0 (stable)  -> head 2.1.1.dev0    # PEP 440 development release rollover after a release
base 2.2.0-dev.0     -> head 2.2.0-dev.0   # unchanged dev version is not a reduction
base 2.2.0-dev.0     -> head 2.2.0         # dev-to-stable release: final outranks its prereleases
base 2.2.0-dev.0     -> head 2.2.1.dev0    # mixed families: the numeric core decides across syntaxes
tags v2.1.0, v2.1.1, v2.2.0                # strictly ascending, unique release history
```

### ❌ Bad

```text
base 2.1.0 (stable)  -> head 2.1.0         # stable base requires a newer prerelease head
base 2.1.0 (stable)  -> head 2.0.9-dev.0   # head lower than base: version reduction
base 2.2.0-dev.0     -> head 2.1.0         # head lower than a dev base: version reduction
base 2.2.0-dev.0     -> head 2.2.0.dev0    # cross-family suffix ambiguity on one core: fails closed
tags v2.1.1, v2.1.0                        # release history must be strictly ascending
tags v2.1.0, v2.1.0                        # duplicate release version
```

## References

- External: [Semantic Versioning](https://semver.org/), [PEP 440](https://peps.python.org/pep-0440/)
- Related: EG-DEV-11 (Versions follow SemVer or PEP 440 with a strict final-release contract)
- Tool: `.github/workflows/tools/check_version_history.py`, `.github/workflows/tools/release_tag.py`
