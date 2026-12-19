<!-- SPDX-License-Identifier: MIT -->

# Guidelines

This repository collects conventions and guidelines that apply to all files across repositories.

## Rule IDs and enforcement

Every rule carries a stable ID (`EG-<AREA>-<NN>`, for example `EG-COD-07`) and an enforcement
annotation (`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`). IDs are never renumbered; new rules take the next free
number, and deleted IDs are never reused.

## Contents

- [Markdown conventions](markdown.md) — formatting and linting rules for Markdown files
- [Git conventions](git.md) — Conventional Commits, Semantic Versioning, branching, and tagging
- [Documentation conventions](documentation.md) — language rules and changelog rules
- [Dependency conventions](dependencies.md) — mandatory automatic dependency updates
- [Coding conventions](coding.md) — rules for AI-assisted coding, consistency, and tests
- [Testing conventions](testing.md) — test pyramid, coverage floor, and test discipline
- [Privacy conventions](privacy.md) — no personal data in projects, synthetic data only
- [Security conventions](security.md) — SECURITY.md, disclosure channel, secrets, trust boundaries
- [CI/CD conventions](ci.md) — quality gates, least-privilege workflows, human review
- [Code review conventions](code-review.md) — what a reviewer checks
- [License conventions](license.md) — LICENSE file and SPDX headers
- [Reproducibility conventions](reproducibility.md) — pinned versions, lockfiles, logging
- [Project structure conventions](project-structure.md) — Python/Java standards and AGENTS.md
- [Open questions](open-questions.md) — decisions still to be made
- [Rollout concept](rollout.md) — how the guidelines are applied to new and existing projects
- `template/` — files copied into every new project generated from this template repository
- `plugins/` — agent-plugins.org plugins (`guidelines` with the `apply-guidelines` skill,
  `dev-stream`)
- [`.markdownlint.yaml`](.markdownlint.yaml) — pinned markdownlint rule configuration
- [`.mdformat.toml`](.mdformat.toml) — deterministic Markdown formatting configuration

## Usage

All guidelines are written in English. Copy the configuration files into new projects and run the
formatters and linters described in the individual guideline documents in CI.
