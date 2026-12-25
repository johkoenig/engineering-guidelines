<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AGENTS.md — working rules for this repository

> Language: English only — developer-facing documents are never translated. This repository is the golden master; its rules apply to itself (dogfooding), pinned
> via [`.eg.yaml`](.eg.yaml). How we work — identical for humans and AI agents: [CONTRIBUTING.md](CONTRIBUTING.md).

## Non-negotiables

- EG is the gate: `.github/workflows/eg.yml` runs the quality gates (lint, format, SPDX headers, tool tests, coverage, metadata checks) on every pull request
  and every push to `main`; never merge before it is green.
- `main` is protected (this repository is public): changes only via pull request referencing an issue, with at least one human review; auto-merge and
  delete-on-merge enabled.
- Never commit secrets, tokens, or personal data; use synthetic data in issues and docs.
- Every rule carries a stable ID and enforcement annotation ([rule index](rules/index.md)); IDs are never renumbered or reused.
- Markdown is formatted only by `mdformat` and linted only by `markdownlint-cli2` with the pinned configs, in CI — never reformatted manually.

## Pull request creation

When an AI agent creates a pull request:

1. **Use the PR template**: Fill in `.github/PULL_REQUEST_TEMPLATE.md` — never create a PR with an empty or custom body.

2. **Identify affected review rules**: Determine which rules with `enforcement: review` (see [rule index](rules/index.md#by-enforcement)) are touched by the
   changes. List them explicitly in the PR body.

3. **Self-check each review rule**: For every affected review rule, perform an AI-side pre-check and state in the PR body whether the rule is complied with or
   not, with a brief rationale. Format:

   ```markdown
   ### AI-based review rule pre-check

   | Rule | Compliant? | Rationale |
   |---|---|---|
   | EG-COD-12 | ✅ Yes | Names are descriptive and consistent |
   | EG-DOC-10 | ❌ No | Documentation duplicated in README and docs/ |
   ```

4. **Reference an issue**: The PR body must reference the issue it resolves (for example `Closes #42`), unless marked as trivial.

## AI autonomy

- AI agents may commit locally and, after explicit owner approval, push branches and open pull requests.
- Merging is always a human decision; AI agents never merge pull requests.
