# CI/CD conventions

- There is a single quality-gate workflow that runs on every pull request and every push to
  `main`. Merging before a green run is forbidden.
- All quality gates run in the pipeline: tests, coverage floor, lint, type checks, Semgrep and
  CodeQL (see [Security conventions](security.md)).
- Workflow permissions are least-privilege, and `persist-credentials: false` is the default.
- Issue and pull request templates are provided (`.github/ISSUE_TEMPLATE/`,
  `.github/PULL_REQUEST_TEMPLATE.md`).
- Pull requests have no size limit; large refactorings may change many lines.
- Every pull request to `main` requires at least one human review before merging.
- Deployment pipelines trigger only on release tags (`vX.Y.Z`), never on pushes to `main`.
