---
id: EG-DEV-11
title: Versions follow Semantic Versioning
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Versions follow Semantic Versioning

Deterministic versions; exactly one tagged release commit makes releases unambiguously identifiable. Version numbers follow Semantic Versioning 2.0.0
([semver.org](https://semver.org/)). Development proceeds through pre-release suffixes (dev, alpha, rc), which are never tagged. Each release has exactly one
commit that carries the release version without suffix, and that commit is tagged — release tags are the only tags. When the release commit is prepared, every
rule whose `last-change` marker is a pre-release is stamped with the release version (`.github/workflows/tools/stamp_release_markers.py`, ADR-0002). After a
release, work continues directly with the next dev version.
