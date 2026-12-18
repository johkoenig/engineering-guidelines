<!-- SPDX-License-Identifier: MIT -->

# Dependency conventions

Every rule carries a stable ID (`EG-DEP-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

- **EG-DEP-02.** An automatic dependency updater is mandatory: Dependabot on GitHub; on
  other platforms a local solution such as a self-hosted Renovate. (enforced: review)
- **EG-DEP-03.** Dependency updates run at least weekly and automatically create pull
  requests. Configure the updater with a weekly schedule, for example `schedule: weekly`
  in `.github/dependabot.yml`. Enforced by a dependabot configuration check in CI.
  (enforced: pipeline)
- **EG-DEP-04.** Updates are grouped per ecosystem: minor and patch updates of one
  ecosystem go into a single pull request, major updates stay separate. Enforced by
  the same configuration check. (enforced: pipeline)
- **EG-DEP-05.** Dependency update pull requests follow the same rules as any other pull
  request: CI must pass, at least one human review, auto-merge to `main`.
  (enforced: pipeline)
- **EG-DEP-06.** Audit gates (`uv audit`, `bun audit`) fail on any known vulnerability in
  the committed lock. Advisories without an available fix follow the known-unfixed
  policy: a machine-readable list at the repository root (one entry per advisory with
  `id`, `package`, `reason`, `added`, `review_by` and a mandatory `issue` field; changes
  go through pull request review, so an entry cannot be deleted silently; the CI gate
  reads only this file, a missing file counts as an empty list) plus one open
  `security`-labeled issue per advisory. The gate re-evaluates fix availability on
  every run: a fix available fails even when listed (the entry is stale), no fix and
  not listed fails, no fix and listed warns. When upstream ships a fix: bump the lock,
  remove the entry, close the issue. (enforced: pipeline)
