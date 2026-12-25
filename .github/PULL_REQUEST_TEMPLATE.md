<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Pull request

## Summary

Closes #<issue-number> (replace with the issue or issues this pull request resolves, EG-DEV-30). If trivial, state the reason and mark with a label.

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
- [ ] If yes: AI usage is declared here and commit trailers follow EG-DEV-40 (Co-Authored-By plus one `AI: <model>` line)

## AI-based review rule pre-check

<!-- AI agents: list every rule with enforcement=review that this PR touches.
     For each, state whether it is complied with and why. -->

| Rule               | Compliant?     | Rationale                |
| ------------------ | -------------- | ------------------------ |
| <!-- EG-XXX-NN --> | <!-- ✅/❌ --> | <!-- brief rationale --> |

## Checklist

- [ ] Tests added or updated where applicable (EG-COD-50)
- [ ] Documentation and changelog updated where applicable (EG-COD-60, EG-DOC-41)
- [ ] No secrets, tokens, or personal data included (EG-SEC-10, EG-SEC-11)
- [ ] Diagnostics use structured field selection and synthetic data (EG-SEC-11)
- [ ] Commit messages follow Conventional Commits (EG-DEV-10) with AI attribution (EG-DEV-40)
- [ ] PR description is written for human readers: problem, high-level change, and verification are clear without reading the diff
- [ ] Agent-only details (prompts, plans, tool logs) are collapsed in a `details` block below, not in the visible text

______________________________________________________________________

<details>
<summary>Agent-only details (collapsed — optional)</summary>

<!-- Prompts, plans, tool logs, and other agent-only information goes here.
     Human reviewers can skip this section. -->

</details>
