---
id: EG-SEC-12
title: Authorship appears only in SPDX headers and AUTHORS.md
subject: sec
enforcement: pipeline
binding: MUST
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Authorship appears only in SPDX headers and AUTHORS.md

Authorship is visible at exactly two places and machine-checkable; no scattered personal references. In project files, authorship information (names and email
addresses of contributors) appears only in SPDX headers and in AUTHORS.md; commit metadata and trailers are exempt. A pipeline check verifies that no authorship
information appears elsewhere in project files.
