<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing documents are never translated. This repository is the golden master; its rules apply to itself (dogfooding), pinned
> via [`.guidelines-version`](.guidelines-version). How we work — identical for humans and AI agents: [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- CI is the gate: `.github/workflows/ci.yml` runs the quality gates (lint, format, SPDX headers, tool tests, coverage, metadata checks) on every pull request
  and every push to `main`; never merge before it is green.
- `main` is protected (this repository is public): changes only via pull request referencing an issue, with at least one human review; auto-merge and
  delete-on-merge enabled.
- Never commit secrets, tokens, or personal data; use synthetic data in issues and docs.
- Every rule carries a stable ID and enforcement annotation ([rule index](rules/index.md)); IDs are never renumbered or reused.
- Markdown is formatted only by `mdformat` and linted only by `markdownlint-cli2` with the pinned configs, in CI — never reformatted manually.

## AI autonomy

- AI agents may commit locally and, after explicit owner approval, push branches and open pull requests.
- Merging is always a human decision; AI agents never merge pull requests.
