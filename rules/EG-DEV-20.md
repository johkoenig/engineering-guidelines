---
id: EG-DEV-20
title: main is protected and changes go through pull requests
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# main is protected and changes go through pull requests

main is the gate; nothing unchecked reaches main. main is protected: no direct pushes, no force pushes. Every change goes through a pull request with passing
CI; main is never broken.
