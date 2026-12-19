<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English. User-facing documentation has German mirrors (`.de.md`); code, commits, and
> these rules are English-only. Full guidelines:
> [johkoenig/engineering-guidelines](https://github.com/johkoenig/engineering-guidelines).

## Non-negotiables

- CI is the gate: every pull request and every push to `main` must be green before merging.
- `main` is protected: no direct pushes; changes only via pull request with at least one human
  review; auto-merge and delete-on-merge are enabled.
- Never commit secrets, tokens, or personal data. Use synthetic data in tests, issues, and docs.
- Never push placeholder content; half-done work stays on a local branch.
- Follow the Conventional Commits, branching, release, and documentation conventions from the
  guidelines repository.
