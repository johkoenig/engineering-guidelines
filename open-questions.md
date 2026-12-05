# Open questions

Decisions that still need to be made before the guidelines are finalized. Each item includes a
recommendation based on the current state of the art. The reference projects `PickTheBest`
(Java, Maven) and `mistralai-workflows` (Python, uv workspaces) show the intended target state.

## Markdown

- Should the remaining markdownlint rules be reviewed and either pinned or explicitly disabled
  (for example MD031/MD032 blank lines around lists and code blocks, MD042 empty links, MD045
  image alt text)?
- How are `mdformat` and `markdownlint` wired into projects: pre-commit hooks, CI, or both?
- Which table formatter is the standard, `tabulate` (`tablefmt="github"`) or `mdtables`, and how
  is it invoked?
- Are the pinned rule parameters final: line length 160, ordered list style `one`, 2-space list
  indent, ATX headings, dash bullet marker?

## Git and releases

- Is the commit scope optional or mandatory, and is the 72-character subject limit final?
- Should commit messages be validated with a linter such as `commitlint`, and with which
  configuration?
- Are pre-release versions (for example `v1.2.3-alpha.1`, `v1.2.3-rc.1`) allowed, and how are they
  tagged?
- Are releases created manually or automated (for example with `release-please` or
  `semantic-release`), and are tags signed?

## Documentation and changelog

- Which documents count as user-facing and therefore need a `.de.md` translation (is the README
  included)?
- Is the changelog hand-written or generated from Conventional Commits (for example with
  `conventional-changelog`), and is the file name `CHANGELOG.md`?
- Should changelog links use full URLs or the `#123` shorthand, and which issue tracker is assumed?
- Is a `CONTRIBUTING.md` mandatory, and are architecture decisions recorded as ADRs in `docs/`?

## Dependencies

- Which updater is the standard: Dependabot or Renovate?
- Should dependency update pull requests be grouped (for example by package ecosystem), and is
  auto-merge allowed for patch-level updates?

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
- What happens on violations: does CI fail or only warn?
- Should this repository stay private or become public?
