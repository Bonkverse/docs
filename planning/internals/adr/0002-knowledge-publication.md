# ADR-0002: Canonical knowledge and reviewed exports

Status: Proposed | Decisions D-02, D-10, D-11 | S0-01

## Context

The maintainer selected a dedicated research database, versioned exports, manually curated publication PRs and periodic releases. Current static articles are curated from private research. The database must not become a prerequisite for reading the website.

## Decision

Use a reviewed database as the eventual canonical catalog of meanings and evidence; immutable source artifacts remain evidence. Organize working notes by subsystem. Generate deterministic, versioned public exports from approved records using an explicit allowlist. Publish only after maintainer review in a documentation PR. Store stable identifiers, edition, scope, units, evidence references, review state and supersession. Keep observed facts, derived calculations and behavioral validation distinct. Search, Reference, MCP and Ask Bonk consume the same release, not independent mutable copies.

## Deferred

Select database engine after a small prototype and cost/backup evaluation. No database is canonical until import/export and restore are demonstrated. Periodic release mechanics and urgent reviewed corrections require a subsequent decision; existing Pages deployment remains unchanged.

Acceptance: staged export validates, excludes private fields, is reproducible from the same approved inputs, and supports correction/version boundaries. See the foundation RFC.
