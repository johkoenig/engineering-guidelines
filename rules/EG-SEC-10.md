---
id: EG-SEC-10
title: Secrets are provided only via secured channels
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Secrets are provided only via secured channels

Secrets stay outside the repository, so a leak into the repo is excluded. Secrets are stored as secrets on the code development platform and are only provided
to the pipeline at runtime; secrets are never stored in the repository. A pipeline check (`.github/workflows/tools/check_secrets.py`) scans every tracked text
file for common secret material (private key blocks, platform token forms, credential assignments); a documented pragma exempts synthetic test fixtures, and
matches are reported without echoing the matched text.
