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
