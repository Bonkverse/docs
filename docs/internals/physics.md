---
title: Physics and simulation
sidebar_position: 5
description: State reconstruction, coordinate systems, Box2D and fixed-step simulation.
---

The v49 regular game engine computes a new state from an earlier snapshot, player inputs, administrative events and settings. Rendering is a separate responsibility.

## From map to simulation

A playable map uses editor-space coordinates. The initializer copies its physics data and converts body centers into simulation coordinates. With pixels per unit (PPM) equal to p, a body centered at editor coordinates (x, y) becomes ((x + 365) / p, (y + 250) / p). Local shape coordinates are divided by p without adding the editor-origin offset. Polygon vertices additionally incorporate their local scale, rotation and center.

The initializer accepts PPM between 2 and 300, falling back to 15 outside that range. This is different from the blank-map factory default of 12.

```js
// Independent example: convert a body center, not a local vertex.
function bodyCenter(x, y, ppm) {
  const p = ppm >= 2 && ppm <= 300 ? ppm : 15;
  return [(x + 365) / p, (y + 250) / p];
}
console.log(bodyCenter(0, 0, 10)); // [36.5, 25]
```

## One simulation step

```text
Previous state + input history + settings
                 |
        Reconstruct bodies and joints
                 |
         Apply inputs and forces
                 |
         Advance Box2D / contacts
                 |
        Collect state and events
                 |
        Destroy temporary objects
                 |
              Next state
```

The regular engine lazily creates a Box2D world with initial gravity (0, 20), disables warm starting and resets the world each step. Contact callbacks accumulate events such as deaths, captures, sounds and shake. The state returned by the step is distinct from the temporary engine objects.

| Parameter | Observed value |
|---|---|
| Normal lobby rate | 30 steps/s |
| Solver pass duration | 1 / (steps per second × number of passes) |
| Default solver iteration arguments | 2, 6 |
| High physics quality (pq = 2) | 15, 15 |
| State history pruning | 1,800 steps behind current step |

A fixed simulation rate is not the same as a display refresh rate. The [networking chapter](networking.md) explains how the client predicts input and recomputes historical states.

## Collision and state boundaries

Contact handlers can mark disc deaths, capture events and team goals. Post-solve processing also accumulates impact feedback. A physics contact is not itself a rendered particle or played sound: presentation consumes the resulting events.

The regular engine is not the only engine: Football uses a separate physics path. Do not assume that all state fields or solver settings have identical meanings in both.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Semantic record | Lines |
|---|---|
| `simulation.initial-state` | 3016–3090 |
| `simulation.world` | 3523–3527, 3712–3717 |
| `simulation.disc-body` | 3718–3805 |
| `simulation.solver` | 4545–4554 |
| `simulation.cleanup` | 5102–5115 |
| `simulation.scheduler` | 28873–28893 |

See [methodology](methodology.md) for the archive hash. Static evidence is not a numerical parity test, and complete collision semantics and cross-platform determinism remain unverified.
