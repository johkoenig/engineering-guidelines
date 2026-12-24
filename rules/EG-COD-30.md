---
id: EG-COD-30
title: Input sides accept broad types
enforcement: pipeline
binding: SHOULD
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Input sides accept broad types

Broad input types decouple callers from concrete implementations. Be tolerant in what you accept: input sides — parameters, constructor arguments, configuration
— tend toward broad classes or interfaces rather than concrete implementations, so callers stay decoupled from specific implementations. Where a datatype is
used as an input parameter, it is checked whether a supertype or superinterface exists that supports all calls made with the datatype; where one exists, the
broader type may also be accepted. Language-specific linters can check this pattern in CI.
