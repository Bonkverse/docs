# S0-02 synthetic staging and review workflow (v2)

Run `python3 -m unittest -v` in this directory. This is a local synthetic-only prototype; no command publishes anything. SQLite schema v2 is migrated transactionally from the original v1 schema by `connect`. Back up the local database before opening it with the new code. Legacy reviews remain in the database, but legacy approvals cannot authorize v2. Legacy rejections still block staging. Experimental v1 payloads are not accepted by v2; no public consumer was released.

## Local workflow

1. Insert synthetic research candidates into the local database or import a strict v2 payload with `workflow.import_candidates(db, payload, manifest, artifacts=...)`. Import verifies byte hashes, schema and premise closure, is atomic, and never imports approvals or persists a release. Existing revisions must match exactly; a revision greater than one requires the previous revision already in the database. Imported metadata is synthetic asserted metadata, not a rights determination.
2. Inspect `workflow.prepare_review(db, edition, claim_id, revision, artifacts=...)` (canonical bytes containing the exact selected claim and all transitive premises). Review factual meaning, derivation, source correspondence, and rights separately.
3. Record a decision with `workflow.record_review(..., expected_sha256=digest(snapshot), artifacts=...)`. If any reviewed content changed, it refuses the decision. Review snapshots are append-only; any rejection blocks the revision, requiring a corrected revision for reconsideration. New approval of an updated snapshot cannot erase a rejection. Working evidence metadata can be edited, but old approval bytes are preserved and stale approvals cannot authorize changed content.
4. Stage with `staging.stage(db, edition, release, selection, artifacts=...)`. Supply explicit pairs of claim ID and revision, including every premise. Observed and derived records are supported; unknown and validation-only records are blocked. Derived records require a nonempty derivation and explicit, acyclic, same-edition, current and independently approved premises. An approval binds the entire premise closure, not just IDs.
5. Persist staged bytes with `workflow.record_release(db, edition, release, selection, artifacts=...)`. It re-runs validation in a transaction and records immutable payload/manifest bytes; repeating identical inputs is idempotent. A recorded or legacy release ID cannot be reused with changed bytes.
6. Use SQLite backup while the source connection has no pending write transaction, and reopen the backup with `connect`. Tests compare both staged byte streams and review snapshots.

Supply exactly the referenced artifacts as a dictionary of artifact ID to local UTF-8 bytes. For review, this is the closure of that claim; for staging/import, the full selected set. Hashes use exact bytes; CRLF/CR normalization is only for counting lines, and a terminal newline does not create an extra evidence line. Source bytes, paths and reviewer identities are not exported.

## Trust boundary

Only synthetic editions are accepted. All evidence must have approved metadata, all selected records must have bound approvals, and disputes block staging. Schema validation, matching bytes and checksums do not prove factual correctness, derivation arithmetic, original/readable correspondence, rights approval, or reviewer authenticity. Local SQL access is trusted; these triggers are not protection from a privileged writer. No source files, database or generated payloads should be committed to this public repository. Human review and a separate publication PR remain mandatory.

Remaining: separately reviewed real arrow candidate, final engine evaluation/approval, and adoption/publication decision. Production Docs and private research remain unchanged.
