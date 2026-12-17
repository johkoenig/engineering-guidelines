<!-- SPDX-License-Identifier: MIT -->

# Security conventions

Every rule carries a stable ID (`EG-SEC-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

## Vulnerability disclosure

- **EG-SEC-01.** Every repository has a `SECURITY.md` that describes how vulnerabilities
  are reported. (enforced: review)
- **EG-SEC-02.** On GitHub the private channel is private vulnerability reporting (security
  advisories); the `SECURITY.md` links to it. (convention)
- **EG-SEC-03.** On other platforms the platform's own secure communication channel is
  used; at minimum the `SECURITY.md` names a security email mailbox that can be written
  to. (convention)

## Static security scanning

- **EG-SEC-04.** Semgrep and CodeQL both run in CI as the standard SAST tooling.
  (enforced: pipeline)
- **EG-SEC-05.** Both are blocking: if either tool reports a finding, the pipeline fails.
  (enforced: pipeline)

## Secrets

- **EG-SEC-06.** Secrets are stored as secrets on the code development platform (for
  example GitHub repository or organization secrets) and are only provided to the
  pipeline at runtime. (enforced: pipeline)
- **EG-SEC-07.** Secrets are never stored in the repository. (enforced: pipeline)
