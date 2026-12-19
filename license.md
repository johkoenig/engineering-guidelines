<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# License conventions

- **EG-LIC-01.** Every repository carries a `LICENSE` file at its root that states
  the project's license in full. Enforced by the repo-contract check.
  (enforced: pipeline)
- **EG-LIC-02.** There is no default license for new projects: choosing the license is
  a deliberate per-project decision, made when the project is created and recorded in
  the project specification and README. (convention)
- **EG-LIC-03.** The licenses of all dependencies are recorded in the project
  specification (dependencies including their licenses). (enforced: review)
- **EG-LIC-05.** Every file whose format supports comments carries two SPDX headers naming
  the repository's license and its copyright holder:
  `SPDX-License-Identifier: <license>` and `SPDX-FileCopyrightText: <year> <holder>`.
  Markdown files use HTML comments before the first heading, YAML and TOML files a
  comment on the first line. Exempt are formats without comment syntax (for example
  JSON manifests) and the `LICENSE` file itself, which stays verbatim license text.
  The pinned markdownlint configuration allows the header comments before the H1
  (`MD041: allow_preamble: true`). Checked by a header script that runs as a
  pre-commit hook and as a CI step. (enforced: pre-commit)
- **EG-LIC-06.** Vendored third-party fixtures (sample documents, templates, media) may
  only be committed when their license is verifiably compatible with the repository
  license; per-file provenance (source URL, upstream file, license) is recorded next to
  the fixtures. (enforced: review)
- **EG-LIC-07.** External sources this repository draws on are listed with their licenses
  in `THIRD-PARTY-LICENSES.md`; adapted third-party text carries an attribution with the source
  and its license. (enforced: review)
