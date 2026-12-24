---
id: EG-DOC-31
title: Tables are compact
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Tables are compact

Classic Markdown cannot handle tables properly, so dedicated formats and linters are used; that is why tables have their own rule. Table separator rows contain
no spaces. Table rows are not aligned — each row is only as long as necessary, so adding a row with long content does not require reflowing the other rows. The
pinned linter markdownlint-cli2 and the formatter mdformat verify the table style in CI.
