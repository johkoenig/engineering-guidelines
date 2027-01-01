<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering guidelines 💻

The golden master for how I build software: a small, checkable rule catalog that applies across all my repositories — written so that humans *and* AI agents can
work with them. This repository applies its own rules to itself (dogfooding), pinned via [`.eg.yaml`](.eg.yaml).

## 🧭 Quick tour

- **New here?** Start with the [rule index](rules/index.md): every rule is one short file with a stable ID, a one-line rationale, and its enforcement.
- **Curious about the why?** Design decisions live as ADRs in [docs/adr/](docs/adr/): [ADR-0001](docs/adr/0001-rule-catalog-v2.md) extends the catalog, and
  [ADR-0004](docs/adr/0004-reference-implementation.md) defines the reference implementation.
- **Want to join in?** See [CONTRIBUTING.md](CONTRIBUTING.md): how we work is identical for humans and AI agents; agent-specific working rules live in
  [AGENTS.md](AGENTS.md).

## 📚 The catalog

Every rule carries a stable ID (`EG-<SUBJECT>-<NN>`) and belongs to exactly one subject. Each rule states its enforcement and its binding (`MUST` or `SHOULD`).
Enforcement is listed by value, highest first: `repo-config` (GitHub repository settings verified once as one-time setup outside the CI pipeline), then
`pipeline`, then `review`. IDs are stable from the first release; during the development phase rules may be renumbered to close gaps.

| Subject | Prefix | Covers |
|---|---|---|
| 💻 code | `EG-COD` | How code is written: structure, typing, APIs, tests, code documentation |
| 📖 docs | `EG-DOC` | Documentation, Markdown, links, changelog, ADRs |
| 🌿 dev | `EG-DEV` | How code emerges: commits, versions, branches, pull requests, EG gates |
| 🛡️ sec | `EG-SEC` | Secrets, synthetic data, scanning, workflow hardening, dependencies |
| ⚖️ law | `EG-LAW` | License, SPDX headers, authors, third-party licenses |

All rules with their titles and enforcement: [rules/index.md](rules/index.md).

## 🚀 Use it in your repository

1. Pin the version you apply and record intentional rule deviations in [`.eg.yaml`](.eg.yaml) — its structure is defined by
   [ADR-0003](docs/adr/0003-eg-yaml-deviations.md), [docs/eg-conf-structure.md](docs/eg-conf-structure.md), and the JSON Schema
   [eg.schema.json](eg.schema.json); CI validates it with the `eg-config` gate. The pin is an EG-internal SemVer marker; your own project versions follow
   [EG-DEV-11](rules/EG-DEV-11.md) in SemVer or PEP 440.
2. Choose how to apply the EG gates. The existing root workflows and tools are the single self-applying reference implementation
   ([ADR-0004](docs/adr/0004-reference-implementation.md)). Consumers choose their own implementation and may use the root only as an informative reference;
   copying files does not prove conformance. Upgrading from 2.x? See the [template removal migration guide](docs/eg-template-removal.md).
3. Check your repository against the rules, in value order: repo-config rules are verified once against the repository settings, pipeline rules are enforced by
   the EG pipeline, review rules by the reviewer with every pull request. When adopting the dedicated `EG PR Metadata` workflow, follow the
   [rollout and migration guide](docs/eg-metadata-rollout.md) (required labels, required checks, cutover order).
4. After pulling a newer version, re-check the rules whose `last-change` marker is semver-newer than your pinned version — the index view
   [By last change](rules/index.md#by-last-change) lists them with their markers, newest first (ADR-0002).

## 🙌 Inspired by

Some structural guidance and general ideas were taken over from these guideline repos; the full license inventory is in
[THIRD-PARTY-LICENSES.md](THIRD-PARTY-LICENSES.md):

- [C++ Core Guidelines](https://github.com/isocpp/CppCoreGuidelines)
- [18F development guide](https://github.com/18F/development-guide)
- [JetBrains Go modern guidelines](https://github.com/JetBrains/go-modern-guidelines)

## 🗂️ Meta

- 🙋 [Authors](AUTHORS.md) — named contributors
- 📜 [Changelog](CHANGELOG.md) — notable changes
- 🔒 [Security policy](SECURITY.md) — confidential vulnerability reporting
- 📋 [`.markdownlint.yaml`](.markdownlint.yaml) and 🎨 [`.mdformat.toml`](.mdformat.toml) — pinned Markdown lint and format configs
