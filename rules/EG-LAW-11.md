---
id: EG-LAW-11
title: Commentable files carry SPDX headers
enforcement: pipeline
binding: SHOULD
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Commentable files carry SPDX headers

License and copyright holder are visible per file and machine-checkable. Every file whose format supports comments carries two SPDX headers naming the
repository's license and its copyright holder. The two header lines may be contiguous or separated by a single blank line; both forms are accepted. Formats
without comment syntax and the LICENSE file itself are exempt. Enforced by `.github/workflows/tools/check_spdx_headers.py` in CI.
