# Open Questions

Decisions that still need to be made before the guidelines are finalized.

## Markdown

- Should the remaining markdownlint rules be reviewed and either pinned or explicitly disabled
  (for example MD031/MD032 blank lines around lists and code blocks, MD042 empty links, MD045
  image alt text)?
- How are `mdformat` and `markdownlint` wired into projects: pre-commit hooks, CI, or both?
- Which table formatter is the standard, `tabulate` (`tablefmt="github"`) or `mdtables`, and how
  is it invoked?
- Are the pinned rule parameters final: line length 160, ordered list style `one`, 2-space list
  indent, ATX headings, dash bullet marker?

## Git and Releases

- Is the commit scope optional or mandatory, and is the 72-character subject limit final?
- Should commit messages be validated with a linter such as `commitlint`, and with which
  configuration?
- Are pre-release versions (for example `v1.2.3-alpha.1`, `v1.2.3-rc.1`) allowed, and how are they
  tagged?
- Are releases created manually or automated (for example with `release-please` or
  `semantic-release`), and are tags signed?

## Documentation and Changelog

- Which documents count as user-facing and therefore need a `.de.md` translation (is the README
  included)?
- Is the changelog hand-written or generated from Conventional Commits (for example with
  `conventional-changelog`), and is the file name `CHANGELOG.md`?
- Should changelog links use full URLs or the `#123` shorthand, and which issue tracker is assumed?

## Dependencies

- Which updater is the standard: Dependabot or Renovate?
- Should dependency update pull requests be grouped (for example by package ecosystem), and is
  auto-merge allowed for patch-level updates?

## Coding

- Which Java tooling is the equivalent of `mypy --strict` and `pydoclint` (for example Error Prone,
  NullAway, Checkstyle)?
- Should AI-generated commits be marked as well, or is marking AI-generated comments enough?

## Adoption

- Do the guidelines apply retroactively to existing repositories or only to new ones?
- What happens on violations: does CI fail or only warn?
- Should this repository be marked as a template repository, and should it stay private or become
  public?
