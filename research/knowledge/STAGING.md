# S0-02B/C1 synthetic staging gate

Run `python3 -m unittest -v` in this directory. The staging function returns canonical JSON bytes and a SHA-256 manifest; it never writes or publishes files. It uses a SQLite savepoint for a consistent read snapshot and preserves any caller-owned transaction. Explicit claim selection is mandatory.

Supply exactly the referenced artifacts as a dictionary of artifact ID to local UTF-8 bytes through the required keyword argument `artifacts`. The stage gate verifies both artifact hashes and inclusive source line ranges; it never serializes source bytes. The previous experimental API without this argument is intentionally unsupported. Hashes use exact bytes; CRLF/CR normalization is only for counting lines, and a terminal newline does not create an extra evidence line.

Only synthetic editions and observed claims are supported. All linked evidence must have approved metadata; all reviews must approve, with disagreement blocking staging. Private reviewer identities are not selected. Superseded claims are rejected.

The strict experimental v1 validator rejects extra fields at every level, malformed or noncanonical JSON, unsupported types, invalid source ranges, inconsistent repeated references and duplicate or unordered IDs. The manifest binds exact payload bytes, edition, release and claim count. Tests restore a SQLite backup and check byte-for-byte export equality; all fixtures are synthetic.

Neither checksum verification nor source-byte matching proves factual correctness, rights approval, or authenticity. Explicit field projection cannot detect sensitive text inside approved fields; human rights review remains required. The database review and evidence rows are still mutable. Structured derivation premises, review-content binding, immutable release records, reviewed import and real candidate approval remain outstanding. No production integration or publication is authorized. Existing private research remains authoritative.
