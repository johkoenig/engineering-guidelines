<!-- SPDX-License-Identifier: MIT -->

# Coding conventions

Every rule carries a stable ID (`EG-COD-<NN>`) and an enforcement annotation; see #2.
Where a tool enforces the catalog, its pinned configuration is the single source of
truth (tool rule, #2); this document states what is enforced and the conventions on
top.

## AI-assisted coding

- **EG-COD-01.** AI-assisted coding is allowed; all rules in this document apply to
  AI-assisted changes without exception. (convention)
- **EG-COD-02.** AI-generated code comments are marked as such and name the engine or
  LLM that generated them, for example `// AI: <model>` in Java or `# AI: <model>` in
  Python. (enforced: review)
- **EG-COD-03.** AI-generated commits carry the engine or LLM in the commit message,
  for example as an `AI: <model>` trailer. The human who operated the AI is always
  recorded as the author. (enforced: review)
- **EG-COD-04.** Placeholder content (stubs, `TODO-fill-me`) is never pushed.
  Exception: TODOs that depend on an upcoming release of a software or library and can
  only be fixed then. (enforced: review)
- **EG-COD-05.** Before every change, check whether existing code can be consolidated
  instead of adding new code; a change that simplifies must shrink the codebase.
  (convention)

## Changes and commits

- **EG-COD-06.** One branch solves one problem; one commit makes one step. Steps are
  traceable and well documented. (convention)

## Documentation

- **EG-COD-07.** Every method and class is documented in the idiomatic form of the
  programming language (Javadoc for Java, docstrings for Python). Documentation is
  developer-facing, written in English, and contains information that is actually
  useful to a developer, not filler text. (Enforced: linter)

## Static checks

- **EG-COD-08.** Code is checked structurally in CI with the strictest available
  settings of the chosen tooling (for example `mypy --strict` and docstring lint for
  Python, the corresponding strict tooling for Java). The pinned tool configuration is
  the binding catalog; violations are blocking. (enforced: pipeline)

## Error handling

- **EG-COD-09.** Exceptions are never swallowed: empty `catch` blocks are forbidden.
  Log with the full stack trace, then rethrow or wrap in a domain-specific exception.
  (enforced: linter)
- **EG-COD-10.** Configuration is validated at startup (fail fast): missing or invalid
  values abort the start with a clear error message instead of failing later at
  runtime. (enforced: review)

## Consistency

- **EG-COD-11.** Naming is consistent across the whole codebase: the same concept uses
  the same identifier and the same documentation everywhere. (convention)

## Architecture and tests

- **EG-COD-12.** Loose coupling is the default: units are small and isolated so that
  they can be tested in isolation. (convention)
- **EG-COD-13.** The test pyramid is implemented cleanly: unit tests, process tests,
  and integration tests all exist. (convention)
- **EG-COD-14.** Each test checks only what it is supposed to check: an integration
  test verifies that a system runs through completely; it does not re-check
  correctness that belongs to the unit tests. (convention)
- **EG-COD-15.** CI enforces a minimum code coverage of 80 percent; below that the
  pipeline fails. (enforced: pipeline)
- **EG-COD-16.** Test frameworks: `pytest` for Python, JUnit 5 for Java.
  (convention)

## Feature completeness and verification

- **EG-COD-17.** A published tool with side effects ships complete in one change:
  definition and schema, goldens, characterization fixture, registration and l10n
  entries, and its own effect transcript with a runner test. Transcripts are generated
  only via the project's explicit golden-update mechanism, and the diff is reviewed
  deliberately: it must show only the intended new entry. A caller of a native method
  whose name matches a version-gated API of another module is registered in that
  gate's name-clash map with a one-line reason. (enforced: review)
- **EG-COD-18.** Reflection-based guards are verified by running them against the
  real or stub signatures, never by reading API fixtures alone. Free third-party
  text (subjects, messages, links) goes through the full escaping helper; code-span
  helpers are reserved for exact-repeat technical values that contain no link or
  HTML syntax. (enforced: review)
- **EG-COD-19.** Non-ASCII characters in source code are written as real UTF-8
  bytes, never as `\uXXXX` escapes (in PHP only `\u{XXXX}` is valid; a plain
  `\uXXXX` stays a literal backslash sequence and can corrupt translation keys).
  Without a local interpreter, batched static pre-push checks (grep for literal
  backslash-u sequences, byte-size arithmetic for multibyte payloads) replace CI
  round-trips. (convention)
- **EG-COD-20.** Across serialization boundaries (workflow/activity, queue, cache),
  only JSON-safe types travel: strings, numbers, dicts, lists. Binary payloads are
  base64 strings and are decoded inside the receiving unit immediately before use,
  with input validation (mutual exclusion, strict base64, size caps) inside that
  unit so rejection happens before any I/O. Binary paths are regression-tested
  through the real engine, not only through direct function calls.
  (enforced: review)
