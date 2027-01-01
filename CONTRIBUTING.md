<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Contributing

Thanks for your interest in improving these guidelines.

## Ground rules

- **No pull request without an issue.** Every pull request references the issue it resolves (for example `Closes #42`). The only exceptions are pull requests
  opened by `dependabot[bot]` and pull requests carrying one of the labels `small-fix`, `release`, or `documentation` (case-insensitive) within their documented
  scope (EG-DEV-30); a note or reason in the pull request body is not an exception.
- **One branch solves one problem. One commit makes one step.**
- Commits follow [Conventional Commits](https://www.conventionalcommits.org/) with a mandatory scope, for example `docs(git): clarify branch naming`. Subjects
  are in English and imperative mood; the binding limits are pinned in `commitlint.config.mjs`.
- Every pull request requires green CI and at least one review before merge.
- **Rule conflicts** follow the [rule-conflict policy](#rule-conflicts).

## Rule conflicts

Rule conflicts must not be resolved silently through individual interpretation. Open an issue that records the conflicting rules, available options, and
affected enforcement artifacts. While the conflict is escalated, apply higher-priority instructions; obtain the owner's decision when the hierarchy does not
resolve it. The resolving issue or pull request identifies the decision and the authoritative rule; update all affected documents, examples, templates, and
checks in the same change.

## AI-assisted contributions

AI-assisted coding is welcome, but the guidelines apply without exception. In particular:

- Commit authorship with AI assistance follows EG-DEV-40.
- No placeholder content (stubs, `TODO-fill-me`).

## What to contribute

- Issue metadata follows EG-DEV-31.
- Documents **reference each other** in a reference chain instead of replicating content; each audience has exactly one authoritative document.
- Architecture decisions are recorded as ADRs in [docs/adr/](docs/adr/). ADRs follow the [MADR](https://adr.github.io/madr/) template standard; the template
  variant is pinned per repository. Each ADR has a sequential number (for example `0001-rule-catalog-v2.md`). New rules follow the extension guide in ADR-0001.
- Guideline improvements: open an issue first describing the problem the rule solves. Rules should state their rationale and how they are enforced.
- New guidelines: propose the motivation and the enforcement path in the issue before writing the document.

## Style

- All documents are written in English.
- Markdown follows the pinned rules in `.markdownlint.yaml`; formatting is done with `mdformat` (`.mdformat.toml`), never by hand.
- Line length is 160 characters, tables and code blocks excepted.

## License

This repository is licensed under the MIT License; see [LICENSE](LICENSE). By contributing, you agree that your contributions are licensed under the MIT
License.
