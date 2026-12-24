---
id: EG-COD-40
title: Exceptions are never swallowed
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Exceptions are never swallowed

Swallowed exceptions hide failures and corrupt diagnostics. Exceptions are never swallowed: empty catch blocks are forbidden, and broad catches must not hide
unexpected programming errors. Catch narrowly at the relevant trust boundary. The check is language-specific pattern linting in CI — for Java for example the
corresponding SonarQube rules.
