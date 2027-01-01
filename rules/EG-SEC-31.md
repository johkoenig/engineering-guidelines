---
id: EG-SEC-31
title: Dependency updates are automated
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Dependency updates are automated

## Purpose

Automated, grouped updates keep dependencies current without a flood of pull requests.

## Rule

An automatic dependency updater is mandatory:

- Runs at **least weekly**, creating pull requests
- Updates are **grouped per ecosystem**:
  - Minor and patch updates of one ecosystem go into a **single pull request**
  - Major updates stay **separate**
- Schedule and grouping are pinned in the updater configuration
- Schedule and grouping are **checked in CI**

## Enforcement

- **Pipeline**: Updater configuration checked in CI
- Violations are blocking

## Examples

### ✅ Good: weekly schedule, grouped per ecosystem

```yaml
# updater configuration, for example .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: pip
    schedule:
      interval: weekly
    groups:
      minor-and-patch:
        update-types:
          - minor
          - patch
```

Minor and patch updates of one ecosystem arrive as a single pull request; major updates stay separate.

### ❌ Bad: no updater or ungrouped flood

```text
no automated updater configured → dependencies silently age
every update opens its own pull request, minor, patch, and major mixed → update flood
```

## References

- Related: EG-SEC-32 (Known dependency vulnerabilities are handled by state)
- Related: EG-COD-21 (Builds are deterministic)
