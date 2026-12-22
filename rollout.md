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

The [Release tag workflow](.github/workflows/release-tag.yml) is the only automation that creates release tags and publishes GitHub releases. After the one-time
token setup below, merging a release pull request is the only regular human step; no manual draft, tag, dispatch, or publish step remains.

### One-time token setup

1. Create a fine-grained personal access token restricted to this repository. Grant **Metadata: Read**, **Contents: Read and write**, and **Workflows: Read and
   write**. The workflows permission is required when a tagged commit contains GitHub Actions workflow files. Issues, pull requests, and Actions permissions are
   not required.
1. Store the token as the Actions repository secret `RELEASE_TOKEN`. The workflow never prints it. The default `GITHUB_TOKEN` remains read-only and is used only
   to wait for CI; `RELEASE_TOKEN` is exposed only to the subsequent finalize step.

### Automatic finalization

Between releases, `main` carries the intended next version as a SemVer development prerelease: `.guidelines-version` holds `vX.Y.Z-dev.0` and the plugin
`version` holds `X.Y.Z-dev.0` (EG-GIT-06). The `-dev.N` marker means "work in progress toward X.Y.Z" and is never tagged.

1. Merge a reviewed, green release pull request that strips the development suffix: matching `.guidelines-version` (`vX.Y.Z`), plugin `version` (`X.Y.Z`), and
   exactly one `CHANGELOG.md` heading `## [X.Y.Z] - YYYY-MM-DD` with non-empty notes. SemVer pre-release and build suffixes are supported when all values match.
1. The push to `main` triggers **Release tag** when a version file or the changelog changes. The workflow waits a bounded time for the required CI check on the
   exact merge commit. An unchanged version skips finalization; a new version must have higher SemVer precedence than the previous `main` version and every
   other SemVer tag. A `-dev.N` development version never finalizes a release; after each release a follow-up bump pull request sets the next development
   version (for example `v1.4.1-dev.0`) and refreshes the `Unreleased` changelog section.
1. Before any write, the finalize step verifies the exact commit, all metadata, release notes, and existing tag/release state. Conflicting tags, targets, or
   metadata fail closed. It then creates or normalizes the draft to the full commit SHA and authoritative changelog notes, creates a missing lightweight tag on
   that exact commit, publishes the release, and verifies tag identity, target, notes, publication state, and prerelease flag. Every create or PATCH sends the
   complete authoritative identity, including `tag_name`; the response is verified before any subsequent write so a detached `untagged-…` draft cannot proceed.
1. Re-running is idempotent and resumes partial finalization without duplicating a correct tag. A healthy published release requires no further writes; an
   unhealthy published state fails for review instead of being overwritten implicitly.

For a release merged before this automation was installed, dispatch **Release tag** once with its explicit tag and full 40-character lowercase commit SHA. This
recovery path normalizes an existing draft and completes the same guards and health checks. Later releases use only the automatic push trigger.

If an earlier run published a release with an `untagged-…` placeholder, repeat the recovery dispatch with the same tag and commit plus the numeric `release_id`.
This exceptional path rebinds only that identified published release after verifying its placeholder tag, exact name, target, changelog notes, prerelease flag,
and existing exact tag. Missing, ambiguous, or mismatched state fails without a write; a healthy release already attached to the requested tag is not modified.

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
