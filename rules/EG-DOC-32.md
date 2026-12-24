---
id: EG-DOC-32
title: Links in documentation are valid
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Links in documentation are valid

This keeps dead links out of the documentation. Links in documentation are valid. A link checker in CI (`.github/workflows/tools/check_doc_links.py`) verifies
that internal file links resolve, that anchors match a heading in the target file, and that external links are well-formed HTTPS or mailto URLs; external
targets are not fetched live, which keeps the check deterministic.
