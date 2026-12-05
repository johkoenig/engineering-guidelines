# Dependency Conventions

- Dependencies must be kept up to date at all times.
- An automatic dependency updater is mandatory: use Dependabot or Renovate.
- Dependency updates are checked at least weekly. Configure the updater with a weekly schedule,
  for example `schedule: weekly` in `.github/dependabot.yml`.
- Dependency update pull requests must pass CI before merging, like any other pull request.
