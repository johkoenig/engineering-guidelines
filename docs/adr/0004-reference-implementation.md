<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0004: Root reference implementation and template deprecation

- Status: accepted
- Deciders: Johannes König (project owner)
- Date: 2026-12-26
- Technical Story: [#183](https://github.com/johkoenig/engineering-guidelines/issues/183)

## Context and Problem Statement

The repository maintains implementation assets in both the root and `template/`. This duplicates workflows and tools and keeps template copying as the primary
distribution contract. The target architecture is a normative rule catalog plus exactly one self-applying reference implementation in the root repository.

## Decision Drivers

- The root already provides the required self-applying implementation, so no parallel reference implementation is needed
- Consumers must pin the rules and choose their own implementation rather than treating a copied template as conformance
- Deprecation must be documentation-only in 2.1.0 to preserve compatibility; removal is reserved for 3.0.0
- Normative rules and informative implementation assets must remain distinguishable

## Considered Options

- Keep template copying as the primary distribution: rejected because it preserves duplicate implementation assets
- Remove the template in 2.1.0: rejected because this is incompatible and reserved for 3.0.0
- Add another reference implementation: rejected because the root already provides the required self-applying implementation

## Decision Outcome

Chosen option: "Use the existing root implementation as the single self-applying reference implementation and deprecate the template through documentation
only", because it establishes one reference without changing the 2.1.0 compatibility contract.

The rule catalog under `rules/` is normative. The existing root workflows and tools are the single self-applying reference implementation and apply to this
repository itself. For consumers, examples, templates, workflows, and tools are informative references only: consumers pin the rules, choose their own
implementation, and may use the root solely as an informative reference. Copying the template or reference implementation proves no conformance.

The `template/` directory is deprecated as of 2.1.0 and will be removed in 3.0.0 through [#184](https://github.com/johkoenig/engineering-guidelines/issues/184).
The 2.1.0 compatibility guarantee remains unchanged: template workflows, tools, configuration, schemas, requirements, and consumer copy behavior are not
modified by this deprecation. Changes to the reference implementation are not automatically rule changes; normative changes require an explicit rule catalog
change.

### Consequences

- Good, because the root is the single self-applying reference implementation and duplicate distribution is no longer presented as the primary path
- Good, because consumers remain responsible for pinning rules, choosing an implementation, and verifying conformance
- Good, because the 2.1.0 compatibility guarantee keeps all non-Markdown template assets byte-identical
- Bad, because the duplicated template assets remain until the planned 3.0.0 removal

## More Information

- Issue: [#183](https://github.com/johkoenig/engineering-guidelines/issues/183)
- Follow-up removal: [#184](https://github.com/johkoenig/engineering-guidelines/issues/184)
- Root usage documentation: [README.md](../../README.md#-use-it-in-your-repository)
- Deprecated template entry point: [template/README.md](../../template/README.md)
