# Open questions

Decisions that still need to be made before the guidelines are finalized. Each item includes a
recommendation based on the current state of the art. The reference projects `PickTheBest`
(Java, Maven) and `mistralai-workflows` (Python, uv workspaces) show the intended target state.

## Git and releases

- Which tooling implements the semi-automated release process that only repository administrators
  can trigger (for example `release-please`, `semantic-release`, or a custom workflow)?
  Recommendation: `release-please` or a custom GitHub workflow; both reference projects use a
  custom release workflow.
- Are release tags signed?

## Documentation and changelog

- Are architecture decisions recorded as ADRs in `docs/`?

## Dependencies

- Which updater is the standard: Dependabot or Renovate? Recommendation: Dependabot for
  GitHub-only repositories (native, simple `.github/dependabot.yml`); Renovate when more
  configuration, grouping control, or non-GitHub platforms are needed.

## Security

- Where does secret scanning run: `gitleaks` in pre-commit, Semgrep and CodeQL in CI, or both?
  Recommendation: both, with Semgrep and CodeQL as blocking checks on `main`.
- Is a `SECURITY.md` with a private disclosure channel mandatory in every repository?
  Recommendation: yes.
- How are secrets provided at runtime: repository secrets and environment variables only, with
  `.env.example` committed and `.env` ignored? Recommendation: yes.

## CI/CD and pull requests

- Is there a single quality-gate workflow that runs on every PR and every push to `main`, and is
  merging before a green run forbidden? Recommendation: yes.
- Are least-privilege workflow permissions and `persist-credentials: false` the default?
  Recommendation: yes.
- PR rules: description template, size limit (for example 400 changed lines), mandatory review
  checklist even for AI-written code — which of these become mandatory?

## Error handling and logging

- Structured logging (JSON) with defined log levels as the standard? Recommendation: yes.
- Exceptions must never be swallowed; configuration is validated at startup (fail fast)?
  Recommendation: yes.

## Adoption

- Do the guidelines apply retroactively to existing repositories or only to new ones?
- Should this repository stay private or become public?
