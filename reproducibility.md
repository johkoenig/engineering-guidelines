<!-- SPDX-License-Identifier: MIT -->

# Reproducibility conventions

Every rule carries a stable ID (`EG-RPD-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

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
- **EG-RPD-07.** Logging is mandatory: applications write logfiles so that runs are
  traceable and reproducible, using the standard logging framework of the language:
  SLF4J with a backend such as Logback for Java, the standard `logging` module for
  Python. (convention)
- **EG-RPD-08.** Runtime version ranges depend on the artifact type: libraries declare the
  broadest practical range of runtime versions (a `requires-python` spanning all supported
  Python releases in Python, the lowest viable bytecode `--release` target in Java) so that
  any consumer environment can rely on them; applications may target current versions and
  pin their environment per EG-RPD-05. (convention)
- **EG-RPD-09.** Lock-affecting tooling is pinned to the exact version CI uses
  (e.g. `uv` via the `setup-uv` version input), and lock commands (`uv lock`,
  `uv lock --check`, `uv sync`) run only with that pinned binary. A lock-staleness
  report from a different tool version is noise until reproduced with the pinned
  binary; never re-lock with a drifted binary. (convention)
- **EG-RPD-10.** Environment and secret bindings follow a documented,
  machine-checkable name convention: exact names per key, copy-pasteable, anchored
  pattern. After every deploy that adds or changes a binding, registration is
  verified in the target (workflow list, startup logs): a fail-closed system
  surfaces a wrong name as absence, not as an error. Startup logs name incomplete
  profiles and their missing keys. (enforced: review)
