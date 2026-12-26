<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Pull request

## Summary

Closes #<issue-number> (replace with the issue or issues this pull request
resolves, EG-DEV-30)

<!-- Issue reference (EG-DEV-30): issue traceability is the default. Without an
     issue reference, the pull request passes only with explicit metadata, never
     with body keywords: the actor dependabot[bot] or one of the labels
     `small-fix`, `release`, or `documentation` (case-insensitive). Set exactly
     one exempt label that matches the change:
     - `small-fix`: small, self-contained corrections such as typos, link
       repairs, and similarly limited fixes; not features, refactorings,
       dependency changes, or release mechanics.
     - `release`: exclusively version bumps or release metadata such as
       changelog entries and generated release notes; application code, tests,
       and workflow logic require an issue.
     - `documentation`: documentation-only changes.
     The human reviewer checks that `small-fix` and `release` stay within this
     scope and corrects misuse by adding an issue reference or removing the
     label. A note or reason in the body does not exempt the pull request. -->

<!-- Write for human readers: state the problem this PR solves, what changed at
     a high level, and how to verify the change. A reviewer who has not read
     the diff yet must be able to tell all three from this section alone.
     Do NOT restate the diff file by file, paste raw tool output, or pad with
     filler. Agent-only details (prompts, plans, tool logs) go into the
     collapsed details block at the bottom. -->

## Verification evidence

- Required CI run links (EG-DEV-50):
- Checks not run or skipped, with reason:
- Failure classification, if applicable:

## AI disclosure

- [ ] This PR contains AI-assisted code, documentation, or tests
- [ ] If yes: AI usage is declared here and commit trailers follow EG-DEV-40
      (Co-Authored-By plus one `AI: <model>` line)

## Checklist

- [ ] Tests added or updated where applicable (EG-COD-50)
- [ ] Documentation and changelog updated where applicable (EG-COD-60, EG-DOC-41)
- [ ] No secrets, tokens, or personal data included (EG-SEC-10, EG-SEC-11)
- [ ] Diagnostics use structured field selection and synthetic data (EG-SEC-11)
- [ ] Commit messages follow Conventional Commits (EG-DEV-10) with AI attribution (EG-DEV-40)
- [ ] PR description is written for human readers: problem, high-level change, and verification are clear without reading the diff
- [ ] Agent-only details (prompts, plans, tool logs) are collapsed in a `details` block below, not in the visible text

---

<details>
<summary>Agent-only details (collapsed — optional)</summary>

<!-- Prompts, plans, tool logs, and other agent-only information goes here.
     Human reviewers can skip this section. -->

</details>
