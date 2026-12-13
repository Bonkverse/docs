---
title: Reading the reference
sidebar_position: 2
description: Versions, source evidence, terminology and compatibility.
---

## Version conventions

The first edition refers to archived client v49, not necessarily the live client. Client version and map format version are distinct. All numbered source locations in this edition refer to the readable v49 variant unless stated otherwise.

| Source variant | Meaning |
|---|---|
| Original | Archived obfuscated JavaScript |
| Unnamed | Processed code without semantic renaming |
| Readable | Processed code with additional naming |

The readable variant is pinned to SHA-256 `3da7454aa4b223bffc30afba4e005c3063e9197022c983a61a907726ef79802d`. Research snapshot: `20ca97f86fc5bed899df41ce35675b92396cd179`.

## Evidence and confidence

Observed behavior refers to inspected static source. Derived equations follow from that source under specified assumptions. Illustrative examples explain an idea without promising identical native execution. Unknown behavior is left unresolved. Source ranges describe the private archive and are not links to public client code.

Cross-variant provenance links a source anchor to containing callable candidates. Nested candidates can exist. Correspondence does not prove semantic equivalence.

## Terminology

- **Simulation step:** a discrete update of game state, normally at 30 steps per second.
- **Render frame:** presentation of state; it can occur at a different frequency.
- **Room slot:** a participant index within a room, not an account database ID.
- **PPM:** pixels per simulation unit.
- **Codec:** encoding and decoding of a data representation.

## Compatibility

Do not assume historical client internals are supported APIs. Use offline fixtures and authorized testing for compatibility; server-side rules are not established by client inspection. Public documentation is independently authored and does not distribute the private source archive.
