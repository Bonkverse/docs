---
title: Game mechanics
sidebar_position: 6
description: Movement, heavy, grappling, arrows, VTOL and football.
---

This chapter describes selected v49 gameplay mechanics as state transitions. It is intended for offline analysis and educational visualization, not live-client modifications.

## Movement and heavy

In the active directional-force branch, the engine uses a force magnitude proportional to the square of the disc radius r. The baseline is 12 × r², or 20 × r² with the fast-movement setting. Up and left take precedence over their opposing keys; diagonal input is not normalized in this branch. Holding action multiplies the force vector by 0.7.

Classic and VTOL use an action resource between 0 and 1000, draining 10 per held step and recovering 5 per explicit released step. For an eligible heavy circle, density is (1 + 3.7 × resource / 1000) / π. Ideal circle mass follows by multiplying by π × r². VTOL can contain additional fixtures, so this is not its total mass.

```js
// Derived ideal circular mass, not the full engine.
function circleMass(radius, resource, heavy) {
  const charge = Math.max(0, Math.min(1000, resource));
  return radius ** 2 * (heavy ? 1 + 3.7 * charge / 1000 : 1);
}
console.log(circleMass(1, 1000, true)); // 4.7
```

At 30 steps/s the nominal full resource drains in about 3.33 seconds and recharges from empty in about 6.67 seconds. These are derived durations under uninterrupted eligible input.

## Grapple

The grapple is a physical distance constraint, not just a line on the screen. The recorded attachment has three fields:

| Field | Meaning |
|---|---|
| b | Attached body index |
| p | Two-dimensional body-local attachment point |
| l | Stored rope length |

When attached, the engine reconstructs a distance joint using the local anchor and stored length. It uses different spring-frequency settings when the rope is slack and taut. The grapple resource drains by 4 per attached step and recovers by 3 while unattached, with a break threshold below 500. The search examines eligible nearby surfaces rather than treating a body center as the attachment point.

The following standalone geometry example converts a local attachment into a world-space point, useful when drawing a recorded grapple on a moving platform.

```js
function localToWorld([x, y], [bx, by], angle) {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  return [bx + x * c - y * s, by + x * s + y * c];
}
console.log(localToWorld([2, 0], [10, 5], 0)); // [12, 5]
```

## Arrow modes

The bow uses a resource and a draw counter. During the active arrow-mode branch, the resource recovers by 8 per step. At full charge, holding the secondary action increments draw up to 100; directional aim changes in 5-degree increments. Releasing a drawn bow creates a projectile and resets the draw counter and resource (to zero and 500 respectively).

| Field | Observed role |
|---|---|
| a1a | Action resource |
| ds | Draw counter |
| da | Aim angle in degrees |
| projectiles | Serialized projectile records |

Arrow fixtures are rectangles with half extents 0.5 and 0.25 simulation units. Death-arrow mode has a distinct collision outcome. Physics fixtures and their rendered textures are separate concepts.

## VTOL and football

VTOL rotates thrust impulses into world coordinates and applies them at offset wing points. Applying unequal impulses creates torque as well as translation. The stored vt field describes a discrete thrust state used by presentation.

Football has its own engine. Kicks depend on readiness, proximity to the ball and action input; goal detection checks the ball's horizontal position during active phases.

## Respawn and round state

With the appropriate respawn setting, death processing restores stored spawn position and velocity, clears the grapple and marks the new state to avoid ordinary interpolation. Death records also carry position, velocity and cause for presentation.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Semantic record | Lines |
|---|---|
| `mechanics.movement` | 4256–4301 |
| `mechanics.heavy` | 3751–3764, 3788–3795 |
| `mechanics.grapple-energy` | 3748–3781 |
| `mechanics.grapple-constraint` | 4190–4210 |
| `mechanics.grapple-state` | 4930–4942 |
| `mechanics.bow-draw` | 4380–4409 |
| `mechanics.arrow-body` | 4212–4255 |
| `mechanics.vtol` | 4302–4379 |
| `mechanics.football-kick` | 9546–9568 |
| `mechanics.football-goal` | 9357–9384 |
| `mechanics.respawn` | 4943–4965 |

See [physics](physics.md) and [methodology](methodology.md). Full scoring, polygon selection tie-breaking, numerical parity and exhaustive state schemas are not yet verified.
