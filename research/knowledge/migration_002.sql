-- Preserve v1 records without granting their unbound approvals publication rights.
CREATE TABLE claim_premise (
 edition_id TEXT NOT NULL, claim_id TEXT NOT NULL, revision INTEGER NOT NULL,
 premise_id TEXT NOT NULL, premise_revision INTEGER NOT NULL,
 PRIMARY KEY(edition_id,claim_id,revision,premise_id,premise_revision),
 FOREIGN KEY(edition_id,claim_id,revision) REFERENCES claim(edition_id,id,revision),
 FOREIGN KEY(edition_id,premise_id,premise_revision) REFERENCES claim(edition_id,id,revision),
 CHECK(claim_id != premise_id)
);
CREATE TABLE bound_review (
 edition_id TEXT NOT NULL, claim_id TEXT NOT NULL, revision INTEGER NOT NULL,
 id TEXT NOT NULL, decision TEXT NOT NULL CHECK(decision IN ('approved','rejected')),
 reviewer TEXT NOT NULL, reviewed_at TEXT NOT NULL, snapshot BLOB NOT NULL,
 snapshot_sha256 TEXT NOT NULL CHECK(length(snapshot_sha256)=64 AND snapshot_sha256 NOT GLOB '*[^0-9a-f]*'),
 PRIMARY KEY(edition_id,claim_id,revision,id),
 FOREIGN KEY(edition_id,claim_id,revision) REFERENCES claim(edition_id,id,revision)
);
CREATE TABLE staged_release (
 edition_id TEXT NOT NULL REFERENCES edition(id), id TEXT NOT NULL,
 payload BLOB NOT NULL, manifest BLOB NOT NULL, PRIMARY KEY(edition_id,id)
);
CREATE TRIGGER bound_review_no_update BEFORE UPDATE ON bound_review BEGIN SELECT RAISE(ABORT,'append review'); END;
CREATE TRIGGER bound_review_no_delete BEFORE DELETE ON bound_review BEGIN SELECT RAISE(ABORT,'preserve review'); END;
CREATE TRIGGER staged_release_no_update BEFORE UPDATE ON staged_release BEGIN SELECT RAISE(ABORT,'immutable release'); END;
CREATE TRIGGER staged_release_no_delete BEFORE DELETE ON staged_release BEGIN SELECT RAISE(ABORT,'immutable release'); END;
PRAGMA user_version=2;
