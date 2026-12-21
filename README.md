<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering guidelines 💻

The golden master for how I build software: conventions and guidelines that apply across all my repositories — written so that humans *and* AI agents can work
with them.

## Rule IDs and enforcement

Every rule carries a stable ID (`EG-<AREA>-<NN>`, for example `EG-COD-06`) and an enforcement annotation (`enforced: pipeline` | `enforced: linter` |
`enforced: pre-commit` | `enforced: review` | `convention`). From `v1.0.0` onward, IDs are never renumbered and deleted IDs are never reused.

## Repository status

This README is the authoritative location for the private 0.x playground exception. During that phase, direct pushes to `main` are allowed and the pull-request,
issue, and human-review requirements do not yet apply. The exception ends automatically at the first stable release or when the repository becomes public,
whichever happens first.

This repository is public and has stable releases, so the exception has expired here. Public repositories follow the [Git conventions](git.md#branching) and the
[contribution ground rules](CONTRIBUTING.md#ground-rules).

## Rule conflict resolution

Rule conflicts must not be resolved silently through individual interpretation. Open an issue that records the conflicting rules, available options, and
affected enforcement artifacts. While the conflict is escalated, apply higher-priority instructions; obtain the owner's decision when the hierarchy does not
resolve it.

The resolving issue or pull request must identify the decision and authoritative rule. Update all affected documents, examples, templates, and checks in the
same change. [#84](https://github.com/johkoenig/engineering-guidelines/issues/84) records the conflict between EG-COD-02 and EG-GIT-21 and selects EG-GIT-21 as
authoritative for commit structure and attribution.

## Contents

### Conventions

- 📝 [Markdown conventions](markdown.md) — formatting and linting rules for Markdown files
- 🌿 [Git conventions](git.md) — Conventional Commits, Semantic Versioning, branching, tagging
- 📖 [Documentation conventions](documentation.md) — language rules and changelog rules
- 📦 [Dependency conventions](dependencies.md) — mandatory automatic dependency updates
- ⌨️ [Coding conventions](coding.md) — rules for AI-assisted coding, consistency, and tests
- 🧪 [Testing conventions](testing.md) — test pyramid, coverage floor, and test discipline
- 🔒 [Privacy conventions](privacy.md) — no personal data in projects, synthetic data only
- 🛡️ [Security conventions](security.md) — SECURITY.md, disclosure channel, secrets, trust boundaries
- ⚙️ [CI/CD conventions](ci.md) — quality gates, least-privilege workflows, human review
- 🔍 [Code review conventions](code-review.md) — what a reviewer checks
- ⚖️ [License conventions](license.md) — LICENSE file, SPDX headers, third-party inventory
- 🔁 [Reproducibility conventions](reproducibility.md) — pinned versions, lockfiles, logging
- 🏗️ [Project structure conventions](project-structure.md) — Python/Java standards, AGENTS.md

### Repository tooling and meta

- 🚀 [Rollout concept](rollout.md) — how the guidelines reach new and existing projects
- 🙋 [Authors](AUTHORS.md) — named contributors (git history and GitHub contributors page are authoritative)
- 📜 [Changelog](CHANGELOG.md) — notable changes, per the documentation conventions
- 📌 [`.guidelines-version`](.guidelines-version) — the pinned golden-master version this repository applies to itself (dogfooding)
- 🧰 `template/` — files copied into every new project generated from this template repository
- 🤖 `plugins/engineering-guidelines/` — agent-plugins.org plugin with two workflow skills: `apply-guidelines` (audit a repo against the guidelines) and
  `orchestrate-dev-stream` (end-to-end development stream)
- 📋 [`.markdownlint.yaml`](.markdownlint.yaml) — pinned markdownlint rule configuration
- 🎨 [`.mdformat.toml`](.mdformat.toml) — deterministic Markdown formatting configuration
- 🧹 [`.editorconfig`](.editorconfig) — cross-IDE base settings (charset, LF, final newline, indentation)

## Usage

All guidelines are written in English. Generate a new project from this template repository ("Use this template"), or run the `apply-guidelines` skill against
an existing repository to get issues for every deviation. Formatters and linters run in CI with the pinned configs.

## Inspired by

Others have already put significant energy into these problems before us, and their efforts should not remain untold. While all rules in this repository were
set up by myself, some structural guidance and general ideas were taken over from the following guideline repos.

- [C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines)
- [18F development guide](https://github.com/18F/development-guide)
- [JetBrains Go modern guidelines](https://github.com/JetBrains/go-modern-guidelines)

Full license inventory: [THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md).
