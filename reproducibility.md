<!-- SPDX-License-Identifier: MIT -->

# Reproducibility conventions

Every rule carries a stable ID (`EG-RPD-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

- **EG-RPD-01.** Lockfiles are mandatory for every ecosystem (`uv.lock`, `bun.lock`,
  Maven/Gradle dependency locks). CI verifies that they are in sync with the manifests.
  (enforced: pipeline)
- **EG-RPD-02.** Dependencies are pinned to explicit versions. Maven must never use version
  ranges; CI verifies this. (enforced: pipeline)
- **EG-RPD-03.** GitHub Actions are pinned to full commit SHAs, kept current via the
  Dependabot github-actions ecosystem. (enforced: pipeline)
- **EG-RPD-04.** Docker base images are pinned, and CI checks them against the supported
  language version. (enforced: pipeline)
- **EG-RPD-05.** Language versions are pinned: `.python-version` and `requires-python` for
  Python, JDK/toolchain for Java. (enforced: pipeline)
- **EG-RPD-06.** Logging is mandatory: applications write logfiles so that runs are
  traceable and reproducible. (convention)
- **EG-RPD-07.** Use the standard logging framework of the language: SLF4J with a backend
  such as Logback for Java, the standard `logging` module for Python. (convention)
