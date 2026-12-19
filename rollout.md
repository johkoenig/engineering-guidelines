<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Rollout concept

This repository is the golden master for software development guidelines. It is consumed in two
ways: as a template for new projects and as a checklist skill for existing projects.

## Two tracks, one source of truth

- New projects are generated from this repository via GitHub "Use this template". The `template/`
  folder contains everything a new project needs on day one: `AGENTS.md`, lint and format configs,
  the CI workflow, Dependabot config, issue/PR templates, and `SECURITY.md`.
- Existing projects are migrated with the `apply-guidelines` skill from the agent-plugins.org
  plugin `plugins/engineering-guidelines/`: an AI runs a defined checklist against the repository and creates
  one GitHub issue per violation (label `guidelines`, linked to the rule in this repository),
  prioritized as blocking or backlog.

Both tracks always reference the pinned version of this repository, so there are never two versions
of the rules.

## Versioning

- This repository is versioned with SemVer git tags (`vX.Y.Z`) per the release flow in
  [Git conventions](git.md); the first public release is `v1.0.0`. This tag is the single
  version of everything in the repository.
- The plugin mirrors the repository version: `plugin.json` `version` always equals the
  current repo tag and is bumped in the same release. It ships both skills (`apply-guidelines`,
  `orchestrate-dev-stream`).
- Skills carry no own version: a skill inherits the version of the plugin and repository it
  ships in. The `SKILL.md` frontmatter therefore contains only `name` and `description`.
- Consuming projects pin the guidelines version they apply (`.guidelines-version` file, or a note
  in `AGENTS.md`); bumping it is a normal pull request. The skills reference the pinned
  repository version and never embed rule text — the Markdown documents are the single source
  of truth.

## Re-applying rule changes

When the rules change, this repository gets a new release tag. Each project pins a guidelines
version, and bumping that version is a normal pull request (same rules as a dependency update:
green CI, human review, auto-merge). After a bump, the apply-guidelines skill runs diff-based — only
new or changed rules are checked — and creates issues for new violations.

## Done criteria per project

Pinned guidelines version, active CI quality gate, `AGENTS.md` present, and an apply-guidelines run
without open blocking issues — for every new and every existing project.

## Status

1. `template/` structure — done
2. `plugins/engineering-guidelines/` agent plugin with the skills `apply-guidelines` and
   `orchestrate-dev-stream` — done
3. Pilot the skill read-only on the reference projects `PickTheBest` and `mistralai-workflows` —
   open
4. Tag this repository `v1.0.0` and wire the re-apply mechanism — open
