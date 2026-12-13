# ADR-0001: Repository and archive boundaries

Status: Proposed for maintainer approval | Decision D-01 | S0-01

## Context

The product specification confirms new documentation product development in Bonkverse/docs, existing Docusaurus for articles, GitHub Pages for static delivery, Railway when needed, and shared Bonkverse UI components. The existing private Bonk Reference archive provides immutable evidence and provenance. Moving restricted raw files into the public repo would violate the current publication contract.

## Decision

Keep new documentation product code, tooling, schemas, approved exports, planning and tests in this repository. Keep historical source snapshots, restricted mappings and working private evidence in the protected archive; do not migrate them as part of S0-01. Shared reusable UI belongs in the existing UI library. No new public repository is required. Advanced apps may be separate build targets in this repository; exact deployment paths are deferred.

## Consequences

Public builds consume approved artifacts only and require no private credentials. The archive remains an evidence dependency, not the future canonical reviewed-knowledge database. Until the database is validated and adopted, existing research remains authoritative under the current publication contract. Any migration needs its own reviewed plan.

Acceptance: maintain clear public/private boundary, preserve existing site and archive, document responsibilities without moving data.
