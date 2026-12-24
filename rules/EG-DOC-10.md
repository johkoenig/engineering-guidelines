---
id: EG-DOC-10
title: Documentation has exactly one authoritative location
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Documentation has exactly one authoritative location

This is the Don't-Repeat-Yourself rule for documentation and prevents diverging documentation states at different locations. Every fact has exactly one
authoritative location per language; secondary documents link to it instead of restating it. Documentation is never replicated — references connect the
documentation locations. New information is documented in exactly one place, and changes resolve duplications by moving to the authoritative location and
leaving a link.

Where documentation and implementation disagree, the implementation is authoritative for behavior; documentation is authoritative for decisions and processes.
