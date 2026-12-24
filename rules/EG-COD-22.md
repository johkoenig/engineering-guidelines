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

The same inputs produce the same outputs, reproducible up to the complete build. Wherever possible and technically sensible, pinned versions are used: tools,
runtimes, and build dependencies are hard-pinned in the project manifest (for example the POM, pyproject.toml, or a requirements file), lockfiles, and CI
images; workflow actions are pinned per EG-SEC-21. Libraries declare version ranges for what they ship — for Python libraries for example as wide ranges as
appropriate — and consumers resolve them; the goal is that a program behaves as specified, which appropriate range choices of the libraries in the cycle ensure.
A check in CI (`.github/workflows/tools/check_pinned_installs.py`) verifies the pinning of build tooling: workflow install commands must carry hard pins, and
requirements files must pin every dependency with `==`.
