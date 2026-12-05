# Dependency conventions

- Dependencies must be kept up to date at all times.
- An automatic dependency updater is mandatory: Dependabot on GitHub; on other platforms a local
  solution such as a self-hosted Renovate.
- Dependency updates run at least weekly and automatically create pull requests. Configure the
  updater with a weekly schedule, for example `schedule: weekly` in `.github/dependabot.yml`.
- Updates are grouped per ecosystem: minor and patch updates of one ecosystem go into a single
  pull request, major updates stay separate.
- Dependency update pull requests follow the same rules as any other pull request: CI must pass,
  at least one human review, auto-merge to `main`.
