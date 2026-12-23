---
id: EG-COD-31
title: Return values use distinct types
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Return values use distinct types

Distinct return types make APIs predictable and machine-checkable. Be strict in what you return: output sides use distinct, defined types rather than generic
ones — generic types (for example Java's Object) are never return values. An exception is a return value and must be a distinct, specific exception class.
