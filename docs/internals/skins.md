---
title: Skins and avatar layers
sidebar_position: 8
description: Skin objects, layer transformations, encoding and preview rendering.
---

A Bonk.io skin is a circular base color with a collection of geometric layers. Each layer references a predefined shape and describes how it should be positioned and styled.

## Object representation

| Field | Purpose |
|---|---|
| bc | Base RGB color |
| layers | Array of shape layers |
| id | Shape identifier within a layer |
| x, y | Layer position |
| scale | Layer scale |
| angle | Layer rotation |
| color | Layer RGB color |
| flipX, flipY | Reflection flags |

The constructor initializes an empty layer array and a base color. The object import path accepts layer array lengths from 0 through 16 and then sanitizes the result. It assigns the supplied array rather than cloning it.

The inspected picker enumerates IDs 1–114, while the sanitizer accepts 1–115. These are different code paths; this discrepancy should not be resolved by guessing.

## Sanitizer versus editor policy

| Field | Observed sanitizer range |
|---|---|
| Shape identifier | 1–115 |
| x, y | -99999 through 99999 |
| scale | -10 through 10 |
| angle | -9999 through 9999 |
| RGB color | 0 through 16777215 |

Invalid fields are reset and null layers removed. These are historical sanitizer limits, not a recommendation for an independent editor or decoder. The string decoder does not explicitly enforce the same 16-layer test as object import.

## Preview geometry

The preview path iterates layers from last to first, so array index zero is drawn last among the layers. It uses a circle mask, center-anchored sprites, rotation in degrees, reflection flags and scaled positions. The raster scale and sprite scale are handled separately; the preview also normalizes scale to its absolute value.

An independently written point transformation demonstrates the geometry. It is not a reproduction of the native SVG rasterizer:

```js
function transform([x, y], layer) {
  const s = Math.abs(layer.scale);
  const a = layer.angle * Math.PI / 180;
  const px = x * s * (layer.flipX ? -1 : 1);
  const py = y * s * (layer.flipY ? -1 : 1);
  return [
    layer.x + px * Math.cos(a) - py * Math.sin(a),
    layer.y + px * Math.sin(a) + py * Math.cos(a),
  ];
}
console.log(transform([1, 0], {
  x: 3, y: 4, scale: 2, angle: 0,
  flipX: false, flipY: false
})); // [5, 4]
```

This point model omits asset dimensions, oversampling, texture loading, tinting and clipping. Gameplay texture generation and preview rendering are distinct paths.

## Skin serialization

The inspected version-2 writer uses a version header and layer count, followed by each layer's shape ID, scale, angle, position, reflection flags and color; it writes the base color afterward.

| Layer value | Primitive |
|---|---|
| id | Short |
| scale, angle, x, y | Float |
| flipX, flipY | Boolean |
| color | Integer |

The writer wraps its output in Base64 and URI encoding. The reader supports indexed and sequential layer sections, sanitizes decoded values and resets on exceptions. Empty input is a no-op in the inspected path.

An independent codec must enforce its own bounds rather than relying on the native sanitizer to handle all malformed input.

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`.

| Evidence | Readable lines |
|---|---|
| Shape picker | 478 |
| Constructor | 5514–5518 |
| Sanitizer | 5523–5562 |
| Object import | 5563–5571 |
| String writer | 5572–5607 |
| String reader | 5608–5674 |
| Avatar preview | 8705–8848 |

See [methodology](methodology.md). Independent round-trip fixtures, exhaustive malformed-input validation and pixel parity have not yet been established.
