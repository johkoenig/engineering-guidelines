---
id: EG-DOC-41
title: Changelog entries are short and contain a link
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog entries are short and contain a link

A standardized changelog raises readability; the changelog is user-facing, so only user-visible functional changes belong in it, no commit messages, typos,
or refactorings. The changelog is mandatory and follows Keep a Changelog. Entries are short — at most two lines, without the 72-character commit limit — and
contain a link: to the ticket in which the content stands, or to the pull request when no ticket exists. Internal changes without user-visible effect — for
example refactorings or typo fixes — are omitted; they do not need an issue and do not belong in the changelog. A release adds a new version heading rather
than an entry. Format and line count are checked in CI (`.github/workflows/tools/check_changelog.py`); the entry checks apply to the Unreleased section and
to releases newer than the documented baseline version, older history is grandfathered.
