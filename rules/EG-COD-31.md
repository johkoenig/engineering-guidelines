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

Distinct return types make APIs predictable and machine-checkable. Be strict in what you return: whenever a more specific datatype is available, it is used —
output sides use distinct, defined types rather than generic ones (for example Java's Object is never a return value). An exception is a return value and must
be a distinct, specific exception class. The check is language-specific and runs in CI in the opposite direction of EG-COD-30: it looks for a more precise or
narrowed type that fulfills the rule.
