<!-- SPDX-License-Identifier: MIT -->

# Dependency conventions

Every rule carries a stable ID (`EG-DEP-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

- **EG-DEP-01.** Dependencies must be kept up to date at all times. (convention)
- **EG-DEP-02.** An automatic dependency updater is mandatory: Dependabot on GitHub; on
  other platforms a local solution such as a self-hosted Renovate. (enforced: review)
- **EG-DEP-03.** Dependency updates run at least weekly and automatically create pull
  requests. Configure the updater with a weekly schedule, for example `schedule: weekly`
  in `.github/dependabot.yml`. (convention)
- **EG-DEP-04.** Updates are grouped per ecosystem: minor and patch updates of one
  ecosystem go into a single pull request, major updates stay separate. (convention)
- **EG-DEP-05.** Dependency update pull requests follow the same rules as any other pull
  request: CI must pass, at least one human review, auto-merge to `main`.
  (enforced: pipeline)
