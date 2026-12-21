<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Pull request

## Summary

## Verification evidence

- Exact head SHA:
- Required run links for that SHA:
- Checks not run or skipped, with reason:
- Failure classification and comparable base-branch evidence (if applicable):

## Checklist

- [ ] Repository-wide pre-push gates ran with pinned tooling
- [ ] CI is green for the exact head SHA
- [ ] Tests added or updated (coverage floor 80 percent)
- [ ] Final diff reviewed after iterative fixes, including discarded or replaced approaches
- [ ] Documentation updated (English; user-facing docs may add translations per project)
- [ ] No secrets, tokens, or personal data included
- [ ] Diagnostics use structured field selection and synthetic data, with no raw logs, request data, cookies, or unredacted stack traces
- [ ] Commit messages follow Conventional Commits with mandatory scope
