---
id: EG-SEC-20
title: State-of-the-art security scanning runs in the pipeline
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# State-of-the-art security scanning runs in the pipeline

## Purpose

Known vulnerabilities are found automatically and blocking before code is merged.

## Rule

State-of-the-art static security scanning runs in the pipeline:

- On **every pull request**
- Scanning is **blocking**: any finding fails the pipeline

## Enforcement

- **Pipeline**: State-of-the-art static security scanning runs in CI
  - The concrete scanning implementation (tools, gate scripts, test wiring) is consumer-side
  - Synthetic test fixtures with fake secrets may carry allow-pragmas so scanners do not flag them
- Violations are blocking

## Examples

### ✅ Good: blocking scan on every pull request

```text
pull request opened → static security analysis runs → any finding fails the pipeline → merge blocked until green
```

### ✅ Good: synthetic test fixture with fake secret carries an allow-pragma

```text
test fixture contains a fake secret "EXAMPLE-NOT-A-REAL-KEY" + scanner allow-pragma → scanning passes
```

### ❌ Bad: too late or non-blocking

```text
analysis runs only on push to main → findings reach main before anyone is blocked
analysis runs on pull requests but only warns → merge is not blocked
```

## References

- Related: EG-SEC-31 (Dependency updates are automated)
- Related: EG-SEC-32 (Known dependency vulnerabilities are handled by state)
