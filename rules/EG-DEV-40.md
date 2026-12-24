---
id: EG-DEV-40
title: AI involvement is disclosed and has a human operator
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AI involvement is disclosed and has a human operator

Responsibility stays with the human; AI involvement is transparent. AI involvement in commits and pull requests is disclosed. An AI always has a human operator,
who appears in the commit and in the pull request and carries responsibility for everything submitted. The disclosure form is pinned in the commit conventions:
a Co-Authored-By trailer crediting the AI, followed by a single `AI: <model>` line naming the model used. Enforced by the AI-attribution check
(.github/workflows/Tools/check_ai_attribution.py) in CI.
