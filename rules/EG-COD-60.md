---
id: EG-COD-60
title: Code is fully documented at every level
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Code is fully documented at every level

Every level is understandable without reading the implementation. Every package, class, method, and field carries a documentation block, and the block is
complete: methods document all input parameters, the return value, and every exception that can be thrown. The documentation describes what the code itself does
— behavior, signatures, constraints — in the idiomatic form of the language (Javadoc, docstrings), with information useful to a developer, not filler. Author or
AI attribution never appears in documentation blocks (EG-SEC-12, EG-LAW-11). TODOs are not allowed in code.
