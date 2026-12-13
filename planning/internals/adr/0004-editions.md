# ADR-0004: Client editions and durable navigation

Status: Proposed | Decision D-07 | S0-01

## Context

Users chose separate documentation editions for major client versions and a global version selector. Existing v49 introduction URLs are already public. Client version and format version are distinct.

## Decision proposal

Use stable edition identifiers (initially v49), version-aware article and symbol IDs, and a selected-edition context shared by all six experiences. New explicit edition URLs should be durable; retain existing URLs via compatibility links or redirects when routes are migrated. A latest-verified alias is not a claim about the current live game. Missing research for an edition should be shown explicitly, never silently substituted. Every export and AI answer must bind to the requested edition and release.

## Deferred

Exact URL structure and Docusaurus versioning integration require a routing prototype. Define which client updates merit separate editions based on verified changes; retain immutable evidence snapshots regardless. No routes change in S0-01.

Acceptance: deep links, version switching, missing-edition behavior, existing URLs, mobile navigation and search filtering tested before adoption.
