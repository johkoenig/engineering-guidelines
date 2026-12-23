---
id: EG-SEC-12
title: Authorship appears only in SPDX headers and AUTHORS.md
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Authorship appears only in SPDX headers and AUTHORS.md

Authorship is visible at exactly two places and machine-checkable; no scattered personal references. In project files, authorship information (names and email
addresses of contributors) appears only in SPDX headers and in AUTHORS.md; commit metadata and trailers are exempt. A pipeline check verifies that no authorship
information appears elsewhere in project files.
