---
id: EG-COD-21
title: The core is free of side effects
enforcement: review
binding: SHOULD
last-change: 2026-12-23
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# The core is free of side effects

Pure units produce the same output for the same input and are testable without infrastructure; determinism starts at the single calculation, and testability
follows automatically. Business logic is pure: the same input produces the same output, without I/O, network, clock, or hidden state. Side effects are pushed to
the boundaries (adapters, entry points); the core depends on nothing outside itself.
