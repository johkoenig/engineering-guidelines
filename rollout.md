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
  plugin `plugins/guidelines/`: an AI runs a defined checklist against the repository and creates
  one GitHub issue per violation (label `guidelines`, linked to the rule in this repository),
  prioritized as blocking or backlog.

Both tracks always reference the pinned version of this repository, so there are never two versions
of the rules.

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
2. `plugins/guidelines/` agent plugin with the `apply-guidelines` skill — done
3. Pilot the skill read-only on the reference projects `PickTheBest` and `mistralai-workflows` —
   open
4. Tag this repository `v1.0.0` and wire the re-apply mechanism — open
