---
id: EG-COD-23
title: Runs are traceable
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Runs are traceable

Runs are traceable and reproducible; without logs, failures cannot be diagnosed in operation. Applications log their runs so that behavior is traceable and
reproducible, using the standard logging framework of the language. Full stack traces appear only in access-controlled operational logs where diagnostics
require them; issues, pull requests, and shared reports use structured field selection and synthetic data.
