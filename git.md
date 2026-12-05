# Git Conventions

## Commit Messages

- Use [Conventional Commits](https://www.conventionalcommits.org/): `<type>(<scope>): <subject>`.
- Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`,
  `chore`, `revert`.
- Write the subject in English, in imperative mood, without a trailing period, at most 72
  characters long.
- Separate the subject from the body with one blank line. Wrap the body at 160 characters.

## Semantic Versioning

- Version numbers follow [Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.
- Release tags are prefixed with `v`, for example `v1.2.3`.
- The version bump is derived from the commit types since the last release:

| Conventional commit      | Meaning                                | Version bump   |
|--------------------------|----------------------------------------|----------------|
| `feat`                   | New backwards-compatible functionality | MINOR          |
| `fix`                    | Backwards-compatible bug fix           | PATCH          |
| `BREAKING CHANGE` footer | Incompatible change                    | MAJOR          |
| any other type           | No release triggered by itself         | none           |
