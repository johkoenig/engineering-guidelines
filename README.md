<!-- SPDX-License-Identifier: MIT -->

# Guidelines

This repository collects conventions and guidelines that apply to all files across repositories.

## Contents

- [Markdown conventions](markdown.md) — formatting and linting rules for Markdown files
- [Git conventions](git.md) — Conventional Commits, Semantic Versioning, branching, and tagging
- [Documentation conventions](documentation.md) — language rules and changelog rules
- [Dependency conventions](dependencies.md) — mandatory automatic dependency updates
- [Coding conventions](coding.md) — rules for AI-assisted coding, consistency, and tests
- [Testing conventions](testing.md) — functional tests, generated fixtures, and golden files
- [Agent session environment](agent-environment.md) — sandbox persistence, merge paths, secret bindings
- [Code review conventions](code-review.md) — what a reviewer checks in every pull request
- [Privacy conventions](privacy.md) — no personal data in projects, synthetic data only
- [Security conventions](security.md) — SECURITY.md, disclosure channel, secrets handling
- [CI/CD conventions](ci.md) — quality gates, least-privilege workflows, human review
- [Reproducibility conventions](reproducibility.md) — pinned versions, lockfiles, mandatory logging
- [Project structure conventions](project-structure.md) — Python/Java standards and AGENTS.md
- [License conventions](license.md) — LICENSE file and SPDX-License-Identifier headers
- [Open questions](open-questions.md) — decisions still to be made
- [Rollout concept](rollout.md) — how the guidelines are applied to new and existing projects
- `template/` — files copied into every new project generated from this template repository
- `plugins/guidelines/` — agent-plugins.org plugin (manifest + `apply-guidelines` skill) that checks
  an existing repository and creates issues
- [`.markdownlint.yaml`](.markdownlint.yaml) — pinned markdownlint rule configuration
- [`.mdformat.toml`](.mdformat.toml) — deterministic Markdown formatting configuration

## Usage

All guidelines are written in English. Copy the configuration files into new projects and run the
formatters and linters described in the individual guideline documents via pre-commit or CI.
