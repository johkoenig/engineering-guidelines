<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Rollout concept

This repository is the golden master for software development guidelines. It is consumed in two ways: as a template for new projects and as a checklist skill
for existing projects.

## Two tracks, one source of truth

- New projects are generated from this repository via GitHub "Use this template". The `template/` folder contains everything a new project needs on day one:
  `AGENTS.md`, lint and format configs, the CI workflow, Dependabot config, issue/PR templates, and `SECURITY.md`.
- Existing projects are migrated with the `apply-guidelines` skill from the agent-plugins.org plugin `plugins/engineering-guidelines/`: an AI runs a defined
  checklist against the repository and creates one GitHub issue per violation (label `guidelines`, linked to the rule in this repository), prioritized as
  blocking or backlog.

Both tracks always reference the pinned version of this repository, so there are never two versions of the rules.

## Versioning

- This repository is versioned with SemVer git tags (`vX.Y.Z`) per [Git conventions](git.md#semantic-versioning) and the operational
  [Release tagging](#release-tagging) flow. This tag is the single version of everything in the repository.
- The plugin mirrors the repository version: `plugin.json` `version` always equals the current repo tag and is bumped in the same release. It ships both skills
  (`apply-guidelines`, `orchestrate-dev-stream`).
- Skills carry no own version: a skill inherits the version of the plugin and repository it ships in. The `SKILL.md` frontmatter therefore contains only `name`
  and `description`.
- Consuming projects pin the guidelines version they apply (`.guidelines-version` file, or a note in `AGENTS.md`); bumping it is a normal pull request. The
  skills reference the pinned repository version and never embed rule text — the Markdown documents are the single source of truth.

## Release tagging

The [Release tag workflow](.github/workflows/release-tag.yml) is the only automation that creates release tags. It runs only through manual `workflow_dispatch`;
ordinary pushes and pull requests cannot trigger it. The workflow reads its automation from the dispatch revision but reads all release metadata at the exact
input commit through the GitHub API.

1. Merge the release commit that contains matching `.guidelines-version` (`vX.Y.Z`), plugin `version` (`X.Y.Z`), and exactly one `CHANGELOG.md` heading
   `## [X.Y.Z] - YYYY-MM-DD`. SemVer pre-release and build suffixes are supported when all values match.
1. Create a draft GitHub release for the same tag, targeting the full 40-character lowercase release commit SHA. The draft makes the release available without
   creating its tag prematurely.
1. Manually dispatch **Release tag** with the same tag and commit inputs. The workflow validates the commit and all metadata before writing. It creates a
   missing lightweight tag directly on that commit and then verifies both tag and release. An existing correct lightweight or annotated tag is accepted;
   conflicting tags, targets, or metadata and missing releases fail closed without creating a tag.
1. Review the workflow run and publish the draft release manually. Re-running after publication is idempotent. Draft releases must still target the exact
   commit; published releases are verified through the tag identity.

## Re-applying rule changes

When the rules change, this repository gets a new release tag. Each project pins a guidelines version, and bumping that version is a normal pull request (same
rules as a dependency update: green CI, human review, auto-merge). After a bump, the apply-guidelines skill runs diff-based — only new or changed rules are
checked — and creates issues for new violations.

## Done criteria per project

Pinned guidelines version, active CI quality gate, `AGENTS.md` present, and an apply-guidelines run without open blocking issues — for every new and every
existing project.

## Status

1. `template/` structure — done
1. `plugins/engineering-guidelines/` agent plugin with the skills `apply-guidelines` and `orchestrate-dev-stream` — done
1. Pilot the skill read-only on the reference projects `PickTheBest` and `mistralai-workflows` — open
1. Tag this repository `v1.0.0` — done
1. Wire the re-apply mechanism — open
