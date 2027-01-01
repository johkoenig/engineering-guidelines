---
id: EG-COD-51
title: Productive code coverage is at least 80 percent
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Productive code coverage is at least 80 percent

## Purpose

Uncovered code is untested code; the floor secures a minimum test density, earned through focused tests rather than repetition. The coverage contract applies
exclusively to productive source code so that accompanying code cannot distort the measurement.

## Rule

CI enforces a minimum code coverage of **80 percent** on productive source code:

- Below 80% coverage of productive code, the pipeline fails
- Coverage gains come from focused tests, not from repeated testing of the same behavior
- The 80% threshold applies to the combined coverage of all included productive source files
- Accompanying code is excluded from both numerator and denominator
- Included and excluded paths are explicit in coverage configuration and reviewable in the report

## Definitions

**Productive source code** implements or delivers runtime behavior. This includes:

- Shipped CLI and service entry points
- Modules distributed as a reference implementation (e.g., `.github/workflows/tools/*.py` under ADR-0004 in this repository)

**Accompanying code** comprises:

- Test code
- CI and workflow definitions
- Repository-local automation
- Maintainer helpers
- Documentation and examples
- Configuration
- Generated code
- Vendored or third-party code

## Enforcement

- **Pipeline**: Coverage report generated and checked in CI
- Violations are blocking — pipeline fails below 80% of productive code coverage
- Coverage tool follows the language (e.g., `coverage.py` for Python, JaCoCo for Java)
- Coverage configuration declares the include and exclude scope explicitly

## Examples

### ✅ Good: floor met with explicit scope

```text
coverage configuration: include productive source modules, exclude tests, CI definitions, and generated code
coverage report: 87% of productive source code → gate passes (floor: 80%)
```

### ❌ Bad: floor missed or scope gamed

```text
coverage report: 76% of productive source code → gate fails
coverage configuration excludes the largest productive module → scope manipulation, rejected in review
coverage gained by re-running the same test repeatedly → no new behavior covered, rejected in review
```

## References

- Related: EG-COD-50 (Tests are scoped to their own unit's responsibility)
- Related: EG-COD-52 (Every test asserts a defined expectation)
