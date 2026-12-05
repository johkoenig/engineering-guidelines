# Coding conventions

## AI-assisted coding

- AI-assisted coding (AI coding, vibe coding) is allowed, but all rules in this document apply
  without exception.
- Before every change, check whether new code is really needed or whether existing code can be
  consolidated instead.
- Keep the big picture in mind: if a change simplifies things, the amount of code should shrink.
- AI-generated comments must be marked as such and must name the engine or LLM that generated
  them, for example `// AI: mistral-large-4-0` in Java or `# AI: mistral-large-4-0` in Python.
- AI-generated commits must be marked with the engine or LLM, for example with an `AI: <model>`
  trailer in the commit message. In the code itself no marking is needed, but the human who
  operated the AI must always be recorded as the author (for example `@author` in Javadoc).
- Never push placeholder content (stubs, `TODO-fill-me`). Exception: TODOs that depend on an
  upcoming release of a software or library and can only be fixed then.
- Within a branch the AI may delete files when a refactoring makes them obsolete; the git history
  protects against mistakes.

## Commits and branches

- One branch solves one problem. One commit makes one step.
- Steps must be traceable and well documented.

## Documentation

- Every method and class must be documented in the idiomatic form of the programming language:
  Javadoc for Java, docstrings for Python.
- Documentation is developer-facing and must contain information that is actually useful to a
  developer, not filler text. It is written in English (see
  [Documentation conventions](documentation.md)).

## Static checks

- Code must be checked structurally with the strictest available settings: `mypy --strict` and
  `pydoclint` for Python, the corresponding tooling for Java.

## Error handling

- Exceptions must never be swallowed: empty `catch` blocks are forbidden. Log with the full stack
  trace, then rethrow or wrap in a domain-specific exception.
- This rule is enforced by the linter (for example blind-except rules in `ruff` for Python, Error
  Prone for Java).
- Configuration is validated at startup (fail fast): missing or invalid values abort the start with
  a clear error message instead of failing later at runtime.

## Consistency

- Naming must be consistent across the whole codebase: if a variable is called `foo` in one
  function, it must use the same identifier and the same documentation in every other function.

## Architecture and tests

- Loose coupling is the default: units must be small and isolated so that they can be tested in
  isolation.
- The V-model must be implemented cleanly: unit tests, process tests, and integration tests.
- Each test checks only what it is supposed to check: an integration test verifies that a system
  runs through completely; it does not re-check correctness that belongs to the unit tests.
- CI enforces a minimum code coverage of 80 percent; below that the pipeline fails.
- Test frameworks: `pytest` for Python, JUnit 5 for Java.
