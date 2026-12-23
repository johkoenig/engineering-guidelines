---
id: EG-LAW-11
title: Commentable files carry SPDX headers
subject: law
enforcement: pipeline
binding: SHOULD
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Commentable files carry SPDX headers

License and copyright holder are visible per file and machine-checkable. Every file whose format supports comments carries two SPDX headers naming the
repository's license and its copyright holder. Formats without comment syntax and the LICENSE file itself are exempt. Enforced by the pinned header check in CI.
