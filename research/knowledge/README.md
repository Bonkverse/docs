# S0-02 local knowledge prototype

Experimental schema v2 (migration from v1), implementing the initial relational model from [RFC-0001](../../planning/internals/rfc/0001-knowledge-foundation.md). Not canonical, not a public data contract, and not connected to Docusaurus.

Run with Python 3.11+ (standard library only): from this directory, run `python3 -m unittest -v`. Tests use synthetic records in memory or temporary directories. No credentials, network, paid services or actual game research needed.

SQLite is a zero-setup baseline for evaluating the relational model and backup mechanics, not a final engine decision. PostgreSQL remains the RFC candidate; compare migrations, integrity, concurrent review workflows, deployment cost and restore before adoption. SQLite-specific triggers and version pragmas will need translation if PostgreSQL is selected.

Edition-scoped composite keys prevent accidental cross-edition references. Claim corrections append revisions rather than editing history. Schema versions, client versions and release IDs are separate. Evidence stores references only, not source bodies. Reviews are separate from claims; recording an approval is not authorization to publish.

Keep real working databases, archive files and exports outside this public repository. The directory ignore file is defense in depth, not a security boundary. Do not force-add private records. Existing publication contract remains authoritative.

The synthetic staging gate now provides deterministic payloads, strict schema checks, artifact-byte verification, reviewed imports, premise closure, content-bound immutable review snapshots, immutable recorded staged releases and restore-to-export tests. See [STAGING.md](STAGING.md) for the experimental API and trust boundaries.

See [ENGINE.md](ENGINE.md) for the local engine evaluation and offline private-candidate checker. Next gate: maintainer review of the candidate, approval of the database recommendation and a real import/adoption plan. The workflow remains synthetic-only; review authenticity and actual rights decisions are manual, not inferred from checksums. No public data publication or canonical adoption is authorized.
