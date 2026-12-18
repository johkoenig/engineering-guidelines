<!-- SPDX-License-Identifier: MIT -->

# Agent session environment

Every rule carries a stable ID (`EG-AGT-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

- **EG-AGT-01.** In agent sandboxes, `/tmp` is per-call ephemeral: any file that
  must survive across tool calls (title and body files, patches, logs) is written
  under the workspace. When a command reports success but a follow-up call cannot
  find the file it created, suspect per-call `/tmp` isolation before assuming the
  command lied. (convention)
- **EG-AGT-02.** Merge paths are environment-specific: REST or CLI merges can be
  blocked by proxy policy or self-approval rules while a GraphQL mutation or the
  UI works. Each project records the merge path that works in its environment
  instead of assuming the CLI merge works from a sandboxed session. (convention)
- **EG-AGT-03.** Secret bindings are owner-managed: an agent session changes them in
  the owner console or leaves them untouched. A deploy from a session keeps existing
  bindings by omitting the secrets parameter; re-sending the full secret list is not
  attempted, and a 403 from the secrets API is surfaced as a blocker, not retried.
  (convention)
