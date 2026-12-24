---
id: EG-COD-50
title: Tests are scoped to their own unit's responsibility
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Tests are scoped to their own unit's responsibility

Layer-scoped tests stay fast and localize failures in the causing layer. Every layer has tests. Each test is scoped to the responsibility of the unit it tests:
a function's tests verify that function's own correctness; an aggregating layer's tests verify only that the run flows through as intended. The topmost layer —
a main or entry point representing the full functionality — is covered by a large integration test. Tests never re-check correctness that belongs to another
unit or layer — tests are restricted to what happens in the code of their own unit.
