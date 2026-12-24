---
id: EG-COD-54
title: Evidence is reported honestly
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Evidence is reported honestly

Decisions need trustworthy evidence; faked or missing evidence deceives. Checks that did not run are reported as not run, with the affected check and the
reason. A skipped test is acceptable, a silently faked test is not. Successful unrelated checks never replace missing evidence.
