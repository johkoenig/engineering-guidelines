---
id: EG-COD-40
title: Exceptions are never swallowed
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Exceptions are never swallowed

## Purpose

Swallowed exceptions hide failures and corrupt diagnostics. They make debugging nearly impossible and can lead to silent data corruption.

## Rule

Exceptions are never swallowed:

- **Blind catches are forbidden** — catching `Exception` or `Throwable` without handling
- **Broad catches must not hide unexpected errors** — they must report or re-raise
- **Catch narrowly** at the relevant trust boundary
- **Documented trust-boundary catches are allowed** — a broad catch at a documented trust boundary may carry a per-line `# noqa: BLE001` (Python) with a
  one-line justification
- Every caught exception is either handled appropriately or re-thrown

## Enforcement

- **Pipeline**: Language-specific pattern linting in CI
  - Java: SonarQube rules
  - Python: pinned ruff rules `BLE001`, `S110`, `S112`
- **Trust-boundary exemptions**: catches carrying a documented `# noqa: BLE001` produce a **warning only for new code**; existing (grandfathered) code is not
  re-flagged
- Violations are blocking

## Examples

### ✅ Good (Python)

```python
try:
    result = risky_operation()
except SpecificException as e:
    logger.error(f"Operation failed: {e}")
    raise  # re-raise after logging
```

### ❌ Bad (Python)

```python
try:
    result = risky_operation()
except Exception:
    pass  # swallowed!
```

### ✅ Good (Java)

```java
try {
    result = riskyOperation();
} catch (SpecificException e) {
    logger.error("Operation failed", e);
    throw e;  // re-throw
}
```

### ❌ Bad (Java)

```java
try {
    result = riskyOperation();
} catch (Exception e) {
    // empty catch block — swallowed!
}
```

## References

- Related: EG-COD-60 (Code is fully documented at every level)
