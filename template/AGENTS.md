<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing documents are never translated. Full guidelines:
> [johkoenig/engineering-guidelines](https://github.com/johkoenig/engineering-guidelines). How we work — identical for humans and AI agents:
> [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- CI is the gate: every pull request and every push to `main` must be green before merging.
- `main` is protected: no direct pushes; changes only via pull request with at least one human review; auto-merge and delete-on-merge are enabled.
- Never commit secrets, tokens, or personal data. Use synthetic data in tests, issues, and docs.
- Never push placeholder content; half-done work stays on a local branch.
- The project owner defines how far AI agents may act autonomously (for example pushing or opening pull requests). The permission holder may delegate approving
  and merging to a human or AI agent. The repository owner remains responsible for the system-side approval.
- Follow the Conventional Commits, branching, release, and documentation conventions from the guidelines repository.
