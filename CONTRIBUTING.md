<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Contributing

Thanks for your interest in improving these guidelines.

## Project status

This repository is pre-release (no version tag yet). Per Semantic Versioning it is treated as a playground: direct pushes to `main` are currently permitted for
the repository owner. Once the first release is tagged, all changes go through pull requests only.

## Ground rules

- **No pull request without an issue.** Every pull request references the issue it resolves (for example `Closes #42`). The only exceptions are trivial fixes
  that cannot reasonably be discussed first (typos, link repairs) — state the reason in the pull request.
- **One branch solves one problem. One commit makes one step.**
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/) with a mandatory scope, for example `docs(git): clarify branch naming`. Subjects
  are in English, imperative mood, max. 72 characters.
- Every pull request requires green CI and at least one human review before merge.

## AI-assisted contributions

AI-assisted coding is welcome, but the guidelines apply without exception. In particular:

- Commit authorship with AI assistance follows [EG-GIT-21](git.md#commit-messages).
- No placeholder content (stubs, `TODO-fill-me`).

## What to contribute

- Issue metadata follows [EG-GIT-17](git.md#issues-and-pull-requests).
- Guideline improvements: open an issue first describing the problem the rule solves. Rules should state their rationale and how they are enforced.
- New guidelines: propose the motivation and the enforcement path in the issue before writing the document.

## Style

- All documents are written in English.
- Markdown follows the pinned rules in `.markdownlint.yaml`; formatting is done with `mdformat` (`.mdformat.toml`), never by hand.
- Line length is 160 characters, tables and code blocks excepted.

## License

This repository is licensed under the MIT License; see [LICENSE](LICENSE). By contributing, you agree that your contributions are licensed under the MIT
License.
