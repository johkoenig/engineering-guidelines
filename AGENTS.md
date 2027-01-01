<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> This repository is the golden master; its rules apply to itself (dogfooding), pinned via [`.eg.yaml`](.eg.yaml). General contribution and style rules for
> humans and AI agents: [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- EG is the gate: `.github/workflows/eg-pipeline.yml` runs the quality gates (lint, format, SPDX headers, tool tests, coverage) on every pull request and every
  push to `main`; `.github/workflows/eg-pr-metadata.yml` (`EG PR Metadata`) runs the pull request metadata checks (EG-DEV-30, EG-DEV-31) on every pull request
  including label events; never merge before both are green.
- `main` is protected (this repository is public): auto-merge and delete-on-merge enabled. Pull request and review requirements:
  [CONTRIBUTING.md](CONTRIBUTING.md#ground-rules).
- Never commit secrets, tokens, or personal data; use synthetic data in issues and docs.
- Every rule carries a stable ID and enforcement annotation ([rule index](rules/index.md)); IDs are never renumbered or reused.
- Markdown formatting and linting rules: [CONTRIBUTING.md](CONTRIBUTING.md#style).
