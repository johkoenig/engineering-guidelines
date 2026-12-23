---
id: EG-SEC-20
title: State-of-the-art security scanning runs in the pipeline
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# State-of-the-art security scanning runs in the pipeline

Known vulnerabilities are found automatically and blocking before code is merged. State-of-the-art static security scanning (for example Semgrep and CodeQL)
runs in the pipeline on every pull request and is blocking: any finding fails the pipeline.
