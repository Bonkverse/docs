---
title: Multiplayer synchronization
sidebar_position: 4
description: Input-driven multiplayer, prediction, fixed-step scheduling and rollback.
---

Bonk.io's archived client uses local simulation rather than simply receiving an image or a stream of rendered player positions. Player input history drives physics updates.

## Two transport paths

The client sends input changes through the room server and open peer connections. Receipt bookkeeping handles duplicate arrivals and correction cases. Time synchronization helps coordinate the match timeline.

```text
Local controls
     |
Input change
     |-------- room server --------|
     |-------- peer channel -------|
                                   v
                         Remote input history
                                   |
                         Local simulation
```

Neither path proves the server's authorization or validation rules. The server implementation was not part of this audit.

## Prediction and rollback

When a remote input change has not arrived, the client uses the latest known input. A delayed release can temporarily produce incorrect movement. After a correction, the simulation recomputes affected historical states.

Consider an illustrative one-dimensional simulation, with a unit movement per step. Paste into Node.js to see the difference between an input predicted as held and an input released at step three:

```js
function simulate(inputs, steps) {
  let position = 0;
  let held = false;
  const history = [position];
  for (let step = 0; step < steps; step++) {
    if (inputs.has(step)) held = inputs.get(step);
    if (held) position += 1;
    history.push(position);
  }
  return history;
}

const predicted = new Map([[0, true]]);
const corrected = new Map([[0, true], [3, false]]);
console.log(simulate(predicted, 6)); // [0, 1, 2, 3, 4, 5, 6]
console.log(simulate(corrected, 6)); // [0, 1, 2, 3, 3, 3, 3]
```

This example demonstrates hold-last prediction and recomputation; it omits native physics, peer transport and live game state.

## Simulation timing

The normal lobby accumulator advances the simulation at 30 steps per second. Rendering uses the remaining fractional time to interpolate adjacent states. Network latency, rendering stalls and expensive simulation can therefore affect presentation in different ways.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Semantic record | Readable lines |
|---|---|
| `networking.time-sync` | 9696–9721 |
| `networking.redundant-delivery` | 10088–10100 |
| `networking.prediction` | 28894–28907 |
| `networking.rollback` | 29263–29283 |
| `networking.interpolation` | 29350–29354 |
| `networking.join-progress` | 29003–29045 |

Static observations establish predictive fixed-step behavior, not measured latency, cross-platform determinism or server policy. See [methodology](methodology.md) and [client architecture](architecture.md).
