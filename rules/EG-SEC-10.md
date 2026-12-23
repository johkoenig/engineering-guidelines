---
id: EG-SEC-10
title: Secrets are provided only via secured channels
subject: sec
enforcement: pipeline
binding: MUST
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Secrets are provided only via secured channels

Secrets stay outside the repository, so a leak into the repo is excluded. Secrets are stored as secrets on the code development platform and are only provided
to the pipeline at runtime; secrets are never stored in the repository.
