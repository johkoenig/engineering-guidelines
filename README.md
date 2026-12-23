<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering guidelines

The golden master for how I build software: rules that apply across all my repositories, written so that humans and AI agents can work with them. This
repository applies its own rules to itself (dogfooding), pinned via [`.guidelines-version`](.guidelines-version).

## Rule catalog

Every rule carries a stable ID (`EG-<SUBJECT>-<NN>`) and belongs to exactly one subject: code (`EG-COD`), docs (`EG-DOC`), dev (`EG-DEV`), sec (`EG-SEC`), or
law (`EG-LAW`). Each rule states its enforcement (`pipeline` or `review`) and its binding (`MUST` or `SHOULD`). IDs are never renumbered, and deleted IDs are
never reused.

Version 2 is a complete redesign and is being finalized on branch `djk/v2` (tracking issue
[#115](https://github.com/johkoenig/engineering-guidelines/issues/115)). The working drafts are [V2-CONCEPT-DRAFT.md](V2-CONCEPT-DRAFT.md) and the five
`V2-REGELN-*.md` rule drafts at the repository root; the repo-ready rule files will live under `rules/`.

## Usage

Reference the rules from your own repositories, or generate a new project from this template repository ("Use this template"): the `template/` directory is the
file blueprint every new project starts with.

## How to contribute

See [CONTRIBUTING.md](CONTRIBUTING.md) for how we work — identical for humans and AI agents. Agent-specific working rules live in [AGENTS.md](AGENTS.md).

## Inspired by

Some structural guidance and general ideas were taken over from these guideline repos; the full license inventory is in
[THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md):

- [C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines)
- [18F development guide](https://github.com/18F/development-guide)
- [JetBrains Go modern guidelines](https://github.com/JetBrains/go-modern-guidelines)

## Meta

- [Authors](AUTHORS.md) — named contributors
- [Changelog](CHANGELOG.md) — notable changes
- [Security policy](SECURITY.md) — confidential vulnerability reporting
- [`.markdownlint.yaml`](.markdownlint.yaml) and [`.mdformat.toml`](.mdformat.toml) — pinned Markdown lint and format configs
