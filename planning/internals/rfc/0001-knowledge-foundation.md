# RFC-0001: Minimal knowledge foundation (S0-02)

Status: Proposed | Depends on S0-01 approval

## Objective

Prove the smallest database-to-reviewed-export workflow using a synthetic fixture and a separately reviewed arrow fact candidate. Do not provision paid services until the budget and provider choice are approved.

## Scope

1. Evaluate a local relational database prototype (PostgreSQL candidate) and migration/backup strategy. Separate source artifact references from public payloads.
2. Define minimal versioned contracts for edition, artifact metadata, symbol, evidence, claim, relationship, review and release manifest. Preserve native field names, units, conditions and explicit derivation.
3. Implement deterministic staging export, schema validation, stable ordering and checksums. Reject unknown or unapproved claims, cross-edition dangling references and non-allowlisted private fields. Keep fixture and candidate distinct from released knowledge.
4. Demonstrate backup/restore and repeatable export. Design for static consumers with no private credentials.
5. Document review and release procedures. Existing research and production pages remain unchanged until the next curated publication.

## Acceptance criteria

- Local reproducible setup with no paid provisioning or real credentials.
- Repeat exports are byte-identical for identical reviewed input; manifest hashes verify.
- Tests cover unapproved records, private fields, invalid source references, wrong editions, missing dependencies and superseded records.
- Reviewed candidate facts cite native evidence; derived results are labeled and scope preserved.
- Restore reproduces the approved dataset and export.
- Maintainer approves database choice before canonical adoption.

Out of scope: complete research migration, public schema release, hosted AI, source redistribution, runtime sandbox, navigation changes. Next S0-03 depends on approved version and UI contracts.
