<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Glossary

Central definitions for cross-cutting terms used across the rule catalog. Rules reference this glossary instead of duplicating definitions. Deviations follow
ADR-0003 and the reference implementation follows ADR-0004; both ADRs remain authoritative.

## Accompanying code and productive code

**Productive source code** implements or delivers runtime behavior. This includes:

- Shipped CLI and service entry points
- Modules distributed as a reference implementation (e.g., `.github/workflows/tools/*.py` under ADR-0004 in this repository)

**Accompanying code** comprises:

- Test code
- CI and workflow definitions
- Repository-local automation
- Maintainer helpers
- Documentation and examples
- Configuration
- Generated code
- Vendored or third-party code

**Distinct from:** Productive source code delivers runtime behavior; accompanying code supports the repository without delivering it.

**Used in:** EG-COD-10 (layer exemption), EG-COD-51 (coverage scope)

## Third-party code (vendored and adopted)

Third-party code is content adopted from external sources without being authored in this repository. It comprises:

- **Vendored code**: committed byte-identical to the external source (for example fixtures or scripts); it keeps its original headers and cannot carry local
  allow-pragmas
- **Adopted code**: third-party text or scripts adapted to local needs; adaptations carry an attribution with source and license (EG-LAW-21)

**Distinct from:** Code authored in this repository, whether productive or accompanying. Third-party code is identified by its provenance, not by its location.

**Used in:** EG-COD-51, EG-COD-60, EG-DOC-30, EG-LAW-11, EG-LAW-22, EG-SEC-10

## Consumer and consumer repository

A **consumer** is a repository that adopts these engineering guidelines by pinning a guidelines version (`.eg.yaml`); the **consumer repository** is that
adopting repository. The consumer decides concrete implementations (tools, manifest sets, scanning wiring) within the boundaries of the rules; deviations
require an explicit, documented configuration (EG-DEV-24, ADR-0003).

**Distinct from:** The reference implementation of this repository, which demonstrates the rules under ADR-0004.

**Used in:** EG-DEV-11, EG-DEV-24, EG-DEV-50, EG-DOC-30, EG-DOC-41
