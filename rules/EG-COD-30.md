---
id: EG-COD-30
title: Input sides accept broad types
enforcement: review
binding: SHOULD
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Input sides accept broad types

Broad input types decouple callers from concrete implementations. Be tolerant in what you accept: input sides — parameters, constructor arguments, configuration
— tend toward broad classes or interfaces rather than concrete implementations, so callers stay decoupled from specific implementations.
