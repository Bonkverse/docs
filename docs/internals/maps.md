---
title: Playable maps
sidebar_position: 7
description: Map structure, geometry, binary serialization and version compatibility.
---

A playable map describes the initial environment of a match. It is not a replay: a replay records a simulation starting point and subsequent inputs.

## Map structure

The blank-map factory creates settings, physics arrays, spawn points, capture zones and metadata.

| Field | Purpose |
|---|---|
| v | Map format version |
| s | Map settings |
| physics | Shapes, fixtures, bodies, joints and scale |
| spawns | Initial player placements |
| capZones | Capture-zone descriptions |
| m | Map metadata |

The game client version is 49 in this archive, while its current map format version is 15. Do not use these version numbers interchangeably.

## Bodies, fixtures and shapes

```text
Body
  └─ fixture indices (fx)
       └─ Fixture
            └─ shape index (sh)
                 └─ Shape geometry
```

A body owns its transform and motion. A fixture associates geometry with physical properties. Several fixtures can refer to the same shape. An editor or renderer must resolve these references rather than assuming that a body, fixture and shape have the same index.

| Shape factory | Meaning | Database tag |
|---|---|---|
| bx | Box | 1 |
| ci | Circle | 2 |
| po | Polygon | 3 |
| ch | Chain | Not listed in this codec |

The chain factory exists, but the inspected database codec does not assign it a separate tag. Do not invent one.

An independent example of resolving shape references:

```js
const physics = {
  bodies: [{fx: [0, 1]}],
  fixtures: [{sh: 0}, {sh: 1}],
  shapes: [{type: "bx"}, {type: "ci"}],
};
const shapes = physics.bodies[0].fx.map(
  index => physics.shapes[physics.fixtures[index].sh]
);
console.log(shapes.map(shape => shape.type)); // ["bx", "ci"]
```

## Joint representation

| Type | Database tag |
|---|---|
| rv | 1 |
| d | 2 |
| lpj | 3 |
| lsj | 4 |
| g | 5 |

Non-gear joint payloads include body references and common settings. Gear joints have a separate representation. Factory defaults and serialized fields are not interchangeable with runtime constraints.

## Serialization

The database encoder writes an ordered binary representation using BonkView, wraps the used bytes in Base64, then compresses the string with LZString's URI-safe encoding. Decoding reverses these layers and reads version-dependent fields.

```text
Map object → ordered binary fields → Base64 → URI compression
```

The observed version-15 layout proceeds through these sections:

| Order | Section |
|---|---|
| 1 | Version and map settings |
| 2 | Metadata |
| 3 | Physics header and ordering array |
| 4 | Shapes |
| 5 | Fixtures |
| 6 | Bodies |
| 7 | Spawns |
| 8 | Capture zones |
| 9 | Joints |

Multibyte primitives are big-endian in the archived binary helper. String lengths count UTF-8 bytes. The nullable fixture fields fr, re and de use Number.MAX_VALUE as a sentinel; fp distinguishes null, false and true with values 0, 1 and 2.

Version gates matter: version 13 changes the gravity field's primitive representation; version 14 adds conditional force-zone fields; version 15 extends those fields. Older missing fields inherit defaults. The decoder rejects future format versions.

A separate PSON map encode/decode path exists; it must not be confused with the database codec or replay container.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Evidence | Readable lines |
|---|---|
| Database encoder | 7129–7353 |
| Database decoder | 7354–7607 |
| Blank map and factories | 7608–7850 |
| Shape tags | 7160–7191, 7408–7436 |
| Fixture sentinels | 7192–7226, 7437–7465 |
| Joint tags | 7294–7349 |
| Force-zone version gates | 7503–7516 |
| Separate PSON path | 7851–7858 |
| Client and map versions | 22558–22559 |

This is an overview of the inspected format, not a complete binary implementation. Round-trip fixtures, malformed-input tests and version compatibility remain open. See [methodology](methodology.md).
