<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Project structure conventions

Every rule carries a stable ID (`EG-STR-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

## Python

- **EG-STR-01.** Standard `src` layout; configuration lives only in `pyproject.toml`.
  Enforced by a structure check in CI. (enforced: pipeline)
- **EG-STR-02.** `uv` manages environments and the lockfile; `ruff` is used for linting
  and formatting. (enforced: pipeline)
- **EG-STR-03.** Packages ship a `py.typed` marker. Enforced by the repo-contract
  check. (enforced: pipeline)

## Java

- **EG-STR-04.** Maven standard layout with the Maven wrapper committed.
  (enforced: pipeline)
- **EG-STR-05.** Checkstyle and SpotBugs run in CI. ArchUnit tests enforce the layered
  architecture (domain, application, infrastructure, ui/bootstrap), and every package
  has a `package-info.java`. (enforced: pipeline)

## AI guidance files

- **EG-STR-06.** Every repository has an `AGENTS.md` at the root: the contract for human
  contributors and AI agents. Enforced by the repo-contract check.
  (enforced: pipeline)
- **EG-STR-07.** All other AI guidance files live in the `.agents/` subfolder.
  (convention)
