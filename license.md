<!-- SPDX-License-Identifier: MIT -->

# License conventions

Every rule carries a stable ID (`EG-LIC-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

- **EG-LIC-01.** Every repository carries a `LICENSE` file at its root that states
  the project's license in full. Enforced by the repo-contract check.
  (enforced: pipeline)
- **EG-LIC-02.** There is no default license for new projects: choosing the license is
  a deliberate per-project decision, made when the project is created and recorded in
  the project specification and README. (convention)
- **EG-LIC-03.** The licenses of all dependencies are recorded in the project
  specification (dependencies including their licenses). (enforced: review)
- **EG-LIC-04.** This repository (johkoenig/engineering-guidelines) is licensed under
  the MIT License, including its configuration files, template, and plugin code.
  (convention)
- **EG-LIC-05.** Every file whose format supports comments carries an
  `SPDX-License-Identifier: <license>` header naming the repository's license.
  Markdown files use an HTML comment before the first heading, YAML and TOML files a
  comment on the first line. Exempt are formats without comment syntax (for example
  JSON manifests) and the `LICENSE` file itself, which stays verbatim license text.
  The pinned markdownlint configuration allows the header comment before the H1
  (`MD041: allow_preamble: true`). Checked by a header script that runs as a
  pre-commit hook and as a CI step. (enforced: pre-commit)
- **EG-LIC-06.** Vendored third-party test fixtures (sample documents, templates,
  media) may only be committed when their license is verifiably compatible with the
  repository license, verified via upstream metadata (for example a CC0 category in
  the upstream wiki API or a CC0 statement in the corpus README), never via a search
  snippet or a license-less download site. Per-file provenance (source URL, upstream
  file, license) is recorded in a README next to the fixtures and in the
  third-party-licenses inventory. (enforced: review)
