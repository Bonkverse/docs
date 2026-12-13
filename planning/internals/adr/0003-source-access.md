# ADR-0003: Source rights and local archive access

Status: Proposed | Decisions D-05, D-14 | S0-01

## Decision

Publicly host independently authored explanations, approved excerpts and approved mapping metadata only. Availability of client code on the internet does not establish redistribution permission. Default to user-supplied local archives: verify the exact supported artifact hash, resolve approved mappings, display readable/original source side by side, and report ambiguity when requested. Unknown or mismatched hashes must not be presented as verified correspondence.

Local files and experiments stay on the device by default. Any backend processing requires explicit authorization and separate review. Never execute imported source automatically. Sandbox execution must be isolated from live games, accounts and production endpoints. Do not pass local source to hosted AI by default.

## Consequences

Full public source/asset hosting and native sandbox fidelity remain gated on permission and validation. If a mapping itself embeds restricted text or information, exclude it from public exports until cleared. A local archive workflow must not require private repository credentials in the browser.

Acceptance: threat model, rights inventory, hash mismatch test, no unauthorized outbound transfer, explicit consent before any upload. Implementation deferred to the relevant slice.
