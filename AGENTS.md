<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing and AI-facing documents are never translated.
> This repository is the golden master; its rules apply to itself (dogfooding), pinned via
> [`.guidelines-version`](.guidelines-version).

## Non-negotiables

- CI is the gate: `.github/workflows/ci.yml` runs the markdown lint/format checks and the SPDX
  header check on every pull request and every push to `main`; never merge before it is green.
- `main` is protected (once public): changes only via pull request referencing an issue, with
  at least one human review; auto-merge and delete-on-merge enabled. Until the first release
  tag, `main` is a playground and direct pushes are permitted.
- Never commit secrets, tokens, or personal data; use synthetic data in issues and docs
  ([Privacy conventions](privacy.md)).
- Every rule carries a stable ID and enforcement annotation ([README](README.md)); IDs are never
  renumbered or reused.
- Markdown is formatted only by `mdformat` and linted only by `markdownlint-cli2` with the pinned
  configs, in CI — never reformatted manually.
