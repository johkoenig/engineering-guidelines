---
id: EG-SEC-12
title: Authorship appears only in allowed places
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Authorship appears only in allowed places

Authorship is visible only in a few machine-checkable places; no scattered personal references. In project files, authorship information (names and email
addresses of contributors) appears only in SPDX headers, in AUTHORS.md, and in the Deciders attribution line of architecture decision records under docs/adr/;
commit metadata and trailers are exempt. A pipeline check scans project files for the names and email addresses of human contributors (derived from the git
author history) and fails on any occurrence outside these allowed places.
