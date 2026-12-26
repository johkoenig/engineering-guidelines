<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# EG Metadata workflow rollout and migration

Pull request metadata gates (EG-DEV-30, EG-DEV-31) run in the dedicated `EG Metadata` workflow (`.github/workflows/eg-metadata.yml`), separate from the full EG
pipeline in `eg.yml`. A separate workflow is required because GitHub evaluates only the latest check suite per workflow when satisfying required checks; a
metadata-only run inside `eg.yml` would not preserve the previous full EG result. See
[GitHub Docs: Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks).

## Required checks

Both aggregates are required checks in the branch protection ruleset; the context string must exactly match the job `name:` field:

- `EG / DEV-50: all checks are green before merge` (existing, stays)
- `EG Metadata / DEV-50: metadata checks are green before merge` (new)

## Required repository labels

Repository labels are settings, not versioned files. Create them before enforcement; matching is case-insensitive:

- `small-fix` — small, self-contained corrections such as typos, link repairs, and similarly limited fixes; not features, refactorings, dependency changes, or
  release mechanics (EG-DEV-30)
- `release` — pull requests that exclusively bump versions or change release metadata such as changelog entries and generated release notes
- `documentation` — documentation-only changes (usually already present)

The labels are declarations for the gate; the human reviewer checks their scope and corrects misuse by adding an issue reference or removing the label.

## Root cutover (this repository)

Pause merges during the cutover:

1. Open the pull request that splits the metadata jobs into `eg-metadata.yml`.
2. Verify both workflow aggregates are green on its head.
3. Add `EG Metadata / DEV-50: metadata checks are green before merge` to the ruleset while retaining the existing `EG` required check.
4. Confirm both required checks are green on the exact head, then merge without an intervening merge.

## Consumer migration (two phases)

Consumer repositories migrating from an older guidelines version avoid both an unprotected interval and a permanently expected check:

1. **Phase 1:** Add `eg-metadata.yml`, the shared tools, and the required labels while retaining the old metadata jobs in `eg.yml`. After a green `EG Metadata`
   run, add the metadata required check to the ruleset.
2. **Phase 2 (follow-up pull request):** Remove the old metadata jobs from `eg.yml` and from its aggregate `needs` list.

Label events (`labeled`, `unlabeled`) trigger only `eg-metadata.yml`, never `eg.yml`; late label changes revalidate the metadata without rerunning the full EG
pipeline.
