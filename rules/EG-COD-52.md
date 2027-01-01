---
id: EG-COD-52
title: Every test asserts a defined expectation
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Every test asserts a defined expectation

## Purpose

A test without a defined expectation proves nothing; each test checks one thing, focused. Tests must verify specific behavior, not just execute code.

## Rule

Each test focuses on one behavior and asserts it concretely:

- Expected results, statuses, and content are asserted
- Tests do **not** merely execute code and check for absence of obvious errors
- A test without a defined expectation is not a test

## Examples

### ✅ Good

```python
def test_calculate_total():
    result = calculate_total([10.0, 20.0], 0.19)
    assert result == 35.70  # concrete expected value
```

### ❌ Bad

```python
def test_calculate_total():
    result = calculate_total([10.0, 20.0], 0.19)
    assert result is not None  # weak — just checks it's not NaN
    # or worse: no assertion at all
```

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_test_assertions.py` requires every bare `assert` in `tests/test_*.py` to state a concrete expectation (a
  comparison operator); truthy-only asserts and weak negative checks (`is not None`, `is not NaN`) fail
- Violations are blocking

## References

- Related: EG-COD-51 (Productive code coverage is at least 80 percent)
