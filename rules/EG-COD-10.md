---
id: EG-COD-10
title: Code is organized in clear layers
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Code is organized in clear layers

Clear layers make responsibilities explicit and individually testable. Code is organized in clear layers: a base layer (for example calculation functions) and
layers above it that each aggregate the layers below. The layer structure is enforced by language-specific architecture tests in CI — for Java for example
ArchUnit tests; the concrete test framework follows the language or framework in use.
