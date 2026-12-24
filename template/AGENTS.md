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
- The project owner defines how far AI agents may act autonomously (for example pushing or opening pull requests); merging is always a human decision.
- Follow the Conventional Commits, branching, release, and documentation conventions from the guidelines repository.

## Pull request creation

When an AI agent creates a pull request:

1. **Use the PR template**: Fill in `.github/PULL_REQUEST_TEMPLATE.md` — never create a PR with an empty or custom body.
2. **Identify affected review rules**: Determine which rules with `enforcement: review` from the
   [engineering-guidelines rule index](https://github.com/johkoenig/engineering-guidelines/blob/main/rules/index.md#by-enforcement) are touched by the changes.
   List them explicitly in the PR body.
3. **Self-check each review rule**: For every affected review rule, perform an AI-side pre-check and state in the PR body whether the rule is complied with or
   not, with a brief rationale.
4. **Reference an issue**: The PR body must reference the issue it resolves (for example `Closes #42`), unless marked as trivial.

## AI autonomy

- AI agents may commit locally and, after explicit owner approval, push branches and open pull requests.
- Merging is always a human decision; AI agents never merge pull requests.
