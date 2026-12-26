<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing documents are never translated. This repository is the golden master; its rules apply to itself (dogfooding), pinned
> via [`.eg.yaml`](.eg.yaml). How we work — identical for humans and AI agents: [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- EG is the gate: `.github/workflows/eg.yml` runs the quality gates (lint, format, SPDX headers, tool tests, coverage) on every pull request and every push to
  `main`; `.github/workflows/eg-metadata.yml` (`EG Metadata`) runs the pull request metadata checks (EG-DEV-30, EG-DEV-31) on every pull request including label
  events; never merge before both are green.
- `main` is protected (this repository is public): changes only via pull request referencing an issue unless an explicit exemption applies (EG-DEV-30), with at
  least one human review; auto-merge and delete-on-merge enabled.
- Never commit secrets, tokens, or personal data; use synthetic data in issues and docs.
- Every rule carries a stable ID and enforcement annotation ([rule index](rules/index.md)); IDs are never renumbered or reused.
- Markdown is formatted only by `mdformat` and linted only by `markdownlint-cli2` with the pinned configs, in CI — never reformatted manually.

## AI autonomy

- AI agents may commit locally and, after explicit owner approval, push branches and open pull requests.
- Merging is always a human decision; AI agents never merge pull requests.
