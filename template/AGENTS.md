<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing documents are never translated. Full guidelines:
> [johkoenig/engineering-guidelines](https://github.com/johkoenig/engineering-guidelines). How we work — identical for humans and AI agents:
> [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- CI is the gate: every pull request and every push to `main` must be green before merging.
- `main` is protected: no direct pushes; changes only via pull request; auto-merge and delete-on-merge are enabled.
- Never commit secrets, tokens, or personal data. Use synthetic data in tests, issues, and docs.
- Never push placeholder content; half-done work stays on a local branch.
- The project owner or PO decides review, approval, merging, and how far AI agents may act autonomously (for example pushing or opening pull requests).
- Follow the Conventional Commits, branching, release, and documentation conventions from the guidelines repository.
