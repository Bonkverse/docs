---
title: Replay format and playback
sidebar_position: 9
description: Replay containers, sparse input streams, recording and deterministic-style reconstruction.
---

A Bonk.io replay is a record of simulation data, not a video. Playback reconstructs gameplay by stepping a physics engine from a stored state with recorded inputs and settings.

## Container and data model

The readable client names its replay container Map. This is not the playable map codec MapParser or JavaScript's built-in Map. Keep those concepts separate when reading source or designing a decoder.

A replay includes a starting state, player metadata, sparse input streams, administrative input history and game settings. Map metadata can be retained independently of the playable map object.

## Sparse input history

Inputs are recorded as changes instead of storing an entire input object for every player and step. When a step has no new input, the renderer's input lookup carries forward the most recent available entry for that player.

The inspected input serialization starts with an unsigned 16-bit populated-record count. Each record contains:

| Field | Primitive | Bytes |
|---|---|---:|
| Player slot | uint16 | 2 |
| Simulation step | uint32 | 4 |
| Input flags | uint8 | 1 |

The six supported input flags are:

| Control | Bit value |
|---|---:|
| Left | 1 |
| Right | 2 |
| Up | 4 |
| Down | 8 |
| Action | 16 |
| Secondary action | 32 |

For example, left plus secondary action produces the value 33. The following independent decoder illustrates the bit representation without reading a native replay container.

```js
function decodeFlags(mask) {
  const names = [
    "left", "right", "up", "down", "action", "action2"
  ];
  return Object.fromEntries(
    names.map((name, i) => [name, Boolean(mask & (1 << i))])
  );
}
console.log(decodeFlags(33));
// left and action2 are true; the other four are false
```

A release is represented by changed input flags, not by the absence of an entry. An implementation that resets controls every missing step would reconstruct movement incorrectly.

## Encoding layers

The replay container first serializes its sparse input records into Base64. The complete object is then encoded with a version-pinned PSON dictionary, Base64-wrapped and URI-compressed using LZString. The historical database representation additionally reverses letter case at positions 0 through 100 inclusive. Decoding reverses these operations.

```text
Replay object
  → serialize sparse input history
  → PSON encoding
  → Base64
  → URI compression
  → historical case transformation
```

The input serialization method mutates the input field. Avoid serializing an already serialized representation again. This overview is not a complete implementation of PSON, its dictionary or the historical codec.

## Recording windows

Two inspected recording paths copy a starting state and player metadata, shift input indices relative to a selected origin and slice the administrative history. The round-oriented path searches backward to a round marker or a bounded 59-second history; the other path uses a separate origin helper.

These are observations of client recording routines, not guarantees about server retention, replay availability or the duration of all replays.

## Playback lifecycle

```text
Load replay and starting state
         |
Resolve inputs for step
         |
Advance physics state
         |
Interpolate adjacent states
         |
Render frame
```

The frame scheduler caps elapsed time at 100 milliseconds and uses playback speed multiplied by 30 to determine advancement. The inspected physics step is called at 30 steps per second. Playback also retains a bounded state history.

A main-menu replay switch occurs after 16 seconds in a particular playback path; it is not a general replay duration limit.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Evidence | Readable lines |
|---|---|
| Replay container | 5822–5977 |
| Input serialization | 5837–5910 |
| Database encoding and decoding | 5942–5976 |
| Replay dictionary | 5978, 6279 |
| Load replay | 5983–6023 |
| Hold-last input lookup | 6116–6129 |
| Frame advancement | 6141–6192 |
| Physics advancement | 6269–6277 |
| Recording routines | 28706–28853 |

See [architecture](architecture.md), [networking](networking.md) and [methodology](methodology.md). Independent round-trip fixtures, malformed replay tests and cross-version simulation parity remain outstanding.
