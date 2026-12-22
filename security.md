<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Security conventions

Every rule carries a stable ID (`EG-SEC-<NN>`) and an enforcement annotation (`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules take the next free number. Deleted and migrated IDs are never reused.

## Vulnerability disclosure

- **EG-SEC-01.** Every repository has a `SECURITY.md` that describes how vulnerabilities are reported. (enforced: review)
- **EG-SEC-02.** On GitHub the private channel is private vulnerability reporting (security advisories); the `SECURITY.md` links to it. (convention)
- **EG-SEC-03.** On other platforms the platform's own secure communication channel is used; at minimum the `SECURITY.md` names a security email mailbox that
  can be written to. (convention)

## Static security scanning

- **EG-SEC-04.** Semgrep and CodeQL both run in CI as the standard SAST tooling. (enforced: pipeline)
- **EG-SEC-05.** Both are blocking: if either tool reports a finding, the pipeline fails. (enforced: pipeline)

## Secrets

- **EG-SEC-06.** Secrets are stored as secrets on the code development platform (for example GitHub repository or organization secrets) and are only provided to
  the pipeline at runtime. (enforced: pipeline)
- **EG-SEC-07.** Secrets are never stored in the repository. (enforced: pipeline)

## Server-side services and trust boundaries

- **EG-SEC-08.** Server-side requests to caller-supplied URLs are guarded against SSRF: reject non-public IP literals outright, resolve DNS names per request
  inside the I/O layer and reject when any resolved address is not globally routable (loopback, private, link-local, multicast, reserved, unspecified), follow
  redirects manually with a bounded hop count and re-validate every hop. An optional host allowlist may narrow egress further. (enforced: review)
- **EG-SEC-09.** Host-side credentials are bound to the request origin: a credential alias applies only when scheme, host and effective port of the request URL
  match the configured origin (parsed comparison, never a raw string prefix), otherwise the request fails closed without credentials. On redirects,
  credential-bearing headers and auth are stripped on the first cross-origin hop. Error messages never contain credential values or cookies. (enforced: review)
- **EG-SEC-10.** Caller-supplied addresses (mail recipients, notification targets) are validated as one bare address at a time: reject any input containing
  separators or control characters (comma, semicolon, whitespace, CR/LF) before the allowlist check, match the single parsed and normalized address against the
  allowlist, and use the validated list for both header and envelope, never the raw input string. (enforced: review)
- **EG-SEC-11.** URLs that leave a module (logs, error messages, results, returned fields) are sanitized: query string and fragment are stripped so signed URLs
  and tokens never leak. (enforced: review)
- **EG-SEC-12.** Resource caps are enforced before the expensive operation: size limits apply to the encoded or compressed input before decoding or allocation,
  never only after it. (enforced: review)

## Post-merge screening

- **EG-SEC-13.** After merging a feature, run a source-first security screening of the changed surface (trust boundaries, credential flow, logging, resource
  caps) in addition to the CI gates. (convention)

## Supply chain

- **EG-SEC-14.** Every `uses:` reference in workflow files is pinned to a full 40-character commit SHA (with the release version in a comment); mutable tags and
  branches are forbidden, so a compromised action repository cannot silently change the code your pipelines run. Local actions (`./…`) are exempt. (enforced:
  pipeline)
