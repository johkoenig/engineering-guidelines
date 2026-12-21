<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Coding conventions

Where a tool enforces the catalog, its pinned configuration is the single source of truth; this document states what is enforced and the conventions on top.
AI-assisted changes are allowed and follow the same rules as any other change.

## AI-assisted coding

- **EG-COD-01.** AI-generated code comments are marked as such and name the engine or LLM that generated them, for example `// AI: <model>` in Java or
  `# AI: <model>` in Python. (enforced: review)
- **EG-COD-02.** AI-assisted commits identify the engine or LLM in an `AI: <model>` line. Author and Co-Author selection follows
  [EG-GIT-21](git.md#commit-messages), including both authorship variants allowed there. (enforced: review)
- **EG-COD-03.** Placeholder content (stubs, `TODO-fill-me`) is never pushed. Exception: TODOs that depend on an upcoming release of a software or library and
  can only be fixed then. (enforced: review)
- **EG-COD-04.** Before every change, check whether existing code can be consolidated instead of adding new code; a change that simplifies must shrink the
  codebase. (enforced: review)

## Changes and commits

- **EG-COD-05.** One branch solves one problem; one commit makes one step. Steps are traceable and well documented. (convention)

## Documentation

- **EG-COD-06.** Every method and class is documented in the idiomatic form of the programming language (Javadoc for Java, docstrings for Python). Documentation
  is developer-facing, written in English, and contains information that is actually useful to a developer, not filler text. (enforced: linter)

## Static checks

- **EG-COD-07.** Code is checked structurally in CI with the strictest available settings of the chosen tooling (for example `mypy --strict` and docstring lint
  for Python, the corresponding strict tooling for Java). The pinned tool configuration is the binding catalog; violations are blocking. (enforced: pipeline)

## Error handling

- **EG-COD-08.** Exceptions are never swallowed: empty `catch` blocks are forbidden. Before catching a dependency exception, verify its class, namespace,
  inheritance, and meaning against the actual implementation of the pinned dependency version, not assumptions or documentation alone. Catch narrowly at the
  relevant trust boundary; broad catches must not hide unexpected programming errors. Rethrow or wrap in a domain-specific exception where appropriate.
  (enforced: linter)
  - Full stack traces are permitted only in access-controlled operational logs when necessary for diagnosis and permitted by the data classification. Issues,
    pull requests, commits, shared verification reports, and other project artifacts use structured field selection and synthetic data; raw logs, request data,
    cookies, secrets, and unredacted stack traces are forbidden.
  - Dependency example: after verifying `example-client==1.2.3`, catch `example_client.errors.TimeoutError` at the client boundary and wrap it in
    `DeliveryError`; do not catch `Exception` around the whole use case.
  - Diagnostics example: an access-controlled operational log may contain the full `TimeoutError` stack; the shared report contains only `check`, `status`,
    `error_type`, and a synthetic `revision` field.

Linter guidance rejects empty catches and flags broad catches where detectable. Reviewers verify the pinned dependency implementation and diagnostic field
selection because those checks require context that a catch-pattern linter cannot prove.

- **EG-COD-09.** Configuration is validated at startup (fail fast): missing or invalid values abort the start with a clear error message instead of failing
  later at runtime. (enforced: review)

## Consistency

- **EG-COD-10.** Naming is consistent across the whole codebase: the same concept uses the same identifier and the same documentation everywhere. (convention)

## Architecture

- **EG-COD-11.** Loose coupling is the default: units are small and isolated so that they can be tested in isolation. (convention)
