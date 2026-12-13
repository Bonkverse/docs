---
title: Rendering and visual effects
sidebar_position: 10
description: PixiJS scenes, state interpolation, ability graphics, particles and audio.
---

The v49 client presents simulation data through PixiJS. Rendering transforms physical quantities into visual objects and effects; it is distinct from computing the next physics state.

## Renderer and scene architecture

The archived initialization creates separate game, thumbnail and avatar renderers. The game renderer starts at 730 by 500 pixels, uses the device pixel ratio and enables antialiasing according to a quality setting.

CanvasHandler builds a stage with a background, environment, disc and foreground fade containers. Its render method receives neighboring states and rebuilds visual objects when the round changes or a resize occurs. It creates and destroys player and projectile graphics as the underlying state changes.

GraphicsHandler has another rendering path, including editor and thumbnail branches. The two paths should not be treated as identical.

## Coordinate systems and interpolation

A physics coordinate is converted into display space using pixels per simulation unit and the renderer's scale ratio. Body geometry follows fixture and shape references, while each body has its own position and angle.

For interpolation, a position between snapshots A and B at fraction t is A + (B − A) × t. When the current state requests no interpolation, CanvasHandler substitutes the current state for the previous state.

The following independent example interpolates direction vectors rather than raw angles, which avoids the discontinuity between 359 and 0 degrees for nearby directions.

```js
function interpolateAngle(a, b, t) {
  const x = (1 - t) * Math.cos(a) + t * Math.cos(b);
  const y = (1 - t) * Math.sin(a) + t * Math.sin(b);
  return Math.atan2(y, x);
}
console.log(interpolateAngle(0, Math.PI / 2, 0.5));
// Approximately 0.7854 radians
```

Opposite directions can create a degenerate interpolated vector; independent renderers should decide how to handle this. The example is not a full native interpolation implementation.

## Grapple visualization

A stored grapple anchor is relative to the attached body. For each neighboring state, rotate the local attachment by that body's angle and add its world position. Interpolate the resulting world points, scale by PPM and renderer scale, and subtract the disc container's position to obtain the endpoint in player-local display coordinates.

```text
Body-local anchor
  → rotate with body
  → add body position
  → interpolate world endpoints
  → scale to display units
  → convert to player-local coordinates
```

| Visual attribute | Observed value |
|---|---|
| Rope color | #cccccc |
| Rope opacity | 0.5 |
| Rope width | 2 × renderer scale ratio |
| Endpoint radius | 0.2 × PPM × renderer scale ratio |

The stored constraint length is not necessarily the visible straight-line endpoint distance.

## Bows and arrows

The bow aim path interpolates direction vectors derived from the aim angle. Draw-dependent geometry uses the square root of the draw counter scaled by disc radius. The aim graphic is hidden when the draw counter is zero.

Arrows are rectangular sprites with a 2:1 aspect ratio and centered anchors. Death arrows use a generated rectangular texture with a black outline. The native texture is 40 by 20 units with a line width of 6 in texture coordinates; final display scaling and tint affect its appearance.

## Particles and screen shake

ParticleRenderer creates a reusable square texture and tracks effects associated with disc deaths and bounces. Death effects vary with quality settings. This is presentation data, not a separate source of authoritative collision events.

CanvasHandler responds to a shake vector with a 50-millisecond tween toward the target and an 800-millisecond return tween. The shake offsets the blur container.

## Audio

SoundHandler uses Howler and game sound resources. It checks mute settings, limits sound instances and accumulated volume by sound type, and suppresses recent duplicate type-and-step pairs. The recent-history buffer is bounded, so this is not a general guarantee of exactly-once sound playback.

Offline playback tools should manage presentation events carefully when seeking or recomputing historical state. The inspected CanvasHandler also clears a state sound-event field after rendering, so consumers should not assume presentation is completely side-effect-free.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Semantic record | Readable lines |
|---|---|
| `rendering.pixi` | 27778–27796 |
| `rendering.canvas` | 10869–10893 |
| `rendering.frame` | 10947–11039 |
| `rendering.body` | 10655–10675 |
| `rendering.skin-texture` | 11893–11925 |
| `rendering.grapple` | 12100–12156 |
| `rendering.bow` | 12157–12185 |
| `rendering.arrow` | 15607–15656 |
| `rendering.particles` | 12474–12513 |
| `rendering.shake` | 11011–11032 |
| `rendering.audio` | 16325–16395 |
| `rendering.graphics` | 17436–17465 |

See [architecture](architecture.md), [replay playback](replays.md) and [methodology](methodology.md). Camera behavior, complete asset and particle coverage, and pixel/audio parity have not yet been validated.
