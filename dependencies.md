<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Dependency conventions

- **EG-DEP-02.** An automatic dependency updater is mandatory: Dependabot on GitHub; on
  other platforms a local solution such as a self-hosted Renovate. (enforced: review)
- **EG-DEP-03.** Dependency updates run at least weekly and automatically create pull
  requests. Configure the updater with a weekly schedule, for example `schedule: weekly`
  in `.github/dependabot.yml`. Enforced by a dependabot configuration check in CI.
  (enforced: pipeline)
- **EG-DEP-04.** Updates are grouped per ecosystem: minor and patch updates of one
  ecosystem go into a single pull request, major updates stay separate. Enforced by the
  same configuration check. (enforced: pipeline)
- **EG-DEP-05.** Dependency update pull requests follow the same rules as any other pull
  request: CI must pass, at least one human review, auto-merge to `main`.
  (enforced: pipeline)
- **EG-DEP-06.** Audit gates (`uv audit`, `bun audit`, or the platform equivalent) fail on
  any known vulnerability in the committed lock. Advisories without an available fix are
  handled via a documented known-unfixed list at the repository root plus one open
  `security`-labeled issue per advisory; the gate re-evaluates fix availability on every
  run. When upstream ships a fix: bump the lock, remove the entry, close the issue.
  (enforced: pipeline)
