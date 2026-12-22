# S0-02D database engine evaluation

Status: recommendation for maintainer review, not canonical adoption. Related: ADR-0002, D-02, RFC-0001.

| Criterion | SQLite prototype | PostgreSQL candidate |
| --- | --- | --- |
| Local setup | Python standard library, no service | Requires a server/process, client driver and configuration |
| Integrity | Edition keys, revision constraints, review and release triggers exercised | Relational constraints and triggers would need a port and tests |
| Concurrent research | WAL reader saw committed state while write was pending; second immediate writer was locked | Candidate when multiple concurrent writers require a shared research service; not tested here |
| Migrations | v1→v2 tested, existing unbound approvals fail closed | Migration tooling and dialect conversion not implemented |
| Recovery | Local backup restores records and byte-identical staged exports | Backup/restore and deployment operations need an independent exercise |
| Cost/operations | No additional hosted service for a local maintainer | Hosted cost depends on deployment, backup and utilization; no provisioning or cost commitment |
| Public consumption | Static curated JSON; no database access | Same contract; static consumers remain independent of the engine |

Measured in the current local Python/SQLite environment: SQLite 3.55.0, the WAL two-connection experiment in `test_engine.py` confirmed isolation and single-writer contention. Existing integrity, migration, import and recovery tests use synthetic data. PostgreSQL and Docker were not installed in the test environment; no comparative throughput, scalability or price claims are made.

## Recommendation

Retain SQLite for the next local research pilot while maintaining a database-independent export contract. Evaluate PostgreSQL before adopting a shared, hosted or multi-writer canonical database. Do not adopt either as canonical or provision infrastructure until the maintainer approves the decision and reviews the real research import path. The private archive and existing publication contract remain authoritative.

## Before canonical adoption

- Review a real, edition-pinned candidate with original and readable evidence; check semantics, scope, source rights and provenance separately from byte integrity.
- Design the real import/review and access policy. The synthetic staging gate does not accept production research.
- Choose engine, backup retention, restore policy and migration approach; evaluate concurrency with representative research workloads if shared writing is required.
- Preserve existing research and the production site. Any public release remains a separate curated PR.

The private candidate checker is an offline integrity tool, not a real import/export or approval workflow. A candidate packet and its original/readable artifacts must stay in the protected archive or a private working directory. Run:

```sh
python3 private_candidate.py /private/candidate.json \
  --artifact readable=/private/readable.js \
  --artifact original=/private/original.js
```

It returns a packet digest, counts and explicit review-required/publication-disabled flags. It checks byte ranges for minified one-line originals as well as readable sources. It cannot prove semantic correspondence, evaluate arithmetic, authenticate the reviewer or authorize rights.
