---
id: EG-SEC-22
title: Workflow permissions are least privilege
enforcement: pipeline
binding: MUST
last-change: 2026-12-23
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Workflow permissions are least privilege

Minimal workflow permissions limit the damage of compromised pipelines. Workflow permissions are least privilege, and `persist-credentials: false` is the
default. Enforced by a pipeline check.
