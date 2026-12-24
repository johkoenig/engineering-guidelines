---
id: EG-COD-22
title: Builds are deterministic
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Builds are deterministic

The same inputs produce the same outputs, reproducible up to the complete build; this continues the determinism axis of EG-COD-21 at the top end. Builds are
deterministic: the same inputs produce the same outputs. Everything executed during the build is hard-pinned — tool, runtime, and build dependency versions in
the project manifest (for example the POM, pyproject.toml, or a requirements file), lockfiles, and CI images; workflow actions are pinned per EG-SEC-21.
Libraries declare version ranges for what they ship, so consumers can resolve them. A check in CI (`.github/workflows/Tools/check_pinned_installs.py`) verifies
the pinning: workflow install commands must carry hard pins, and requirements files must pin every dependency with `==`.
