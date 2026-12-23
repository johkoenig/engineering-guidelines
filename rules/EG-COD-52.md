---
id: EG-COD-52
title: Every test asserts a defined expectation
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Every test asserts a defined expectation

A test without a defined expectation proves nothing; each test checks one thing, focused. Each test focuses on one behavior and asserts it concretely: expected
results, statuses, and content — rather than merely executing code and checking for the absence of obvious errors (for example only asserting that a result is
not NaN). A test without a defined expectation is not a test.
