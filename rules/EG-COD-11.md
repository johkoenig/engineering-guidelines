---
id: EG-COD-11
title: Projects follow the standard layout of their framework or language
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Projects follow the standard layout of their framework or language

Standard layouts are understood by tools and humans without convention overhead. The project layout follows the standard structure of the framework or
programming language in use. A structure check in CI verifies the layout. For this repository the check
(.github/workflows/tools/Test/test_repository_contracts.py) verifies the pipeline-tools layout: the directory .github/workflows/tools exists, holds the pipeline
tool modules, and every tool module has a matching test module in its Test/ subdirectory.
