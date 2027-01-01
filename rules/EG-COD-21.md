---
id: EG-COD-21
title: Builds are deterministic
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Builds are deterministic

## Purpose

The same inputs produce the same outputs, reproducible up to the complete build. Deterministic builds ensure reproducibility and avoid "works on my machine"
problems.

## Rule

Wherever possible and technically sensible, pinned versions are used:

- **Tools, runtimes, build dependencies** are hard-pinned in the project manifest
- **Lockfiles** are committed and used
- **CI images** are pinned to specific versions/digests
- **Workflow actions** are pinned per EG-SEC-21
- **Libraries** declare version ranges for what they ship (wide ranges for libraries, exact pins for applications)

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_pinned_installs.py` verifies pinning of build tooling
- Workflow install commands must carry hard pins
- Requirements files must pin every dependency with `==`
- Violations are blocking

## Examples

### ✅ Good (Python)

```text
# requirements.txt — exact pins for application
requests==2.31.0
flask==3.0.0
```

```text
# pyproject.toml — range for library
[project]
dependencies = [
    "requests>=2.28,<3.0",
]
```

### ✅ Good (Java/Maven)

```text
<!-- pom.xml — exact pin for an application -->
<dependency>
  <groupId>com.example</groupId>
  <artifactId>example-lib</artifactId>
  <version>1.4.2</version>
</dependency>
```

### ❌ Bad

```text
# requirements.txt — no pins
requests
flask
```

## References

- Related: EG-SEC-21 (Workflow actions are pinned to commit SHAs)
- Tool: `.github/workflows/tools/check_pinned_installs.py`
