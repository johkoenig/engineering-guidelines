---
id: EG-COD-13
title: Existing code is reused whenever possible
enforcement: review
binding: SHOULD
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Existing code is reused whenever possible

Reused code is already tested and understood; new code carries risk. Before writing new code, existing code is reused whenever possible, in this priority order:
first existing internal code, then existing code of the underlying framework or library, then existing code in the base libraries of the programming language.
