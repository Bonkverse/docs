---
title: Client architecture
sidebar_position: 3
description: How the browser client initializes and coordinates gameplay.
---

The v49 client combines browser UI, peer and server transport, a Box2D simulation and a rendering system. These are different responsibilities, even when their implementations share a JavaScript closure.

## Component overview

```text
Main menu
  └─ IngameManager
       ├─ NetworkEngine
       └─ LobbyHandler
            ├─ InputHandler
            ├─ Physics engine
            └─ Canvas / graphics renderer
```

| Component | Responsibility |
|---|---|
| MainMenu | Entry screens and room connection |
| IngameManager | Room and match lifecycle |
| NetworkEngine | Transport and time synchronization |
| LobbyHandler | Input history and simulation scheduling |
| InputHandler | Local controls |
| Physics engine | Compute subsequent game states |
| Canvas / graphics renderer | Present adjacent simulation states |
| ReplayRenderer | Reconstruct and present recorded gameplay |

## Startup and matches

The archived client loads Socket.IO, PeerJS and a modified Box2D module through RequireJS. DOM-ready initialization creates the menu and prepares thumbnails and layout. Connecting to a room constructs the manager responsible for transport and lobby lifecycle.

Starting a match selects a simulation and presentation path. Football uses separate physics and rendering implementations. Ending a match destroys the active world handler and creates a replacement for the next match.

## Simulation versus presentation

A renderer can receive two neighboring simulation snapshots and an interpolation fraction. It does not need to run the physics engine on every display frame.

The following independent example illustrates interpolation; it is not the native engine:

```js
function interpolatePosition(previous, current, fraction) {
  return {
    x: previous.x + (current.x - previous.x) * fraction,
    y: previous.y + (current.y - previous.y) * fraction,
  };
}

console.log(interpolatePosition({x: 0, y: 0}, {x: 8, y: 4}, 0.25));
// { x: 2, y: 1 }
```

## Source reference

Readable v49, research snapshot `20ca97f86fc5bed899df41ce35675b92396cd179`. See [methodology](methodology.md) for the archive hash and evidence conventions.

| Evidence | Readable lines |
|---|---|
| Module loader | 1 |
| Menu room connection | 14581–14590 |
| Transport creation | 927 |
| Lobby handler creation | 2004 |
| Match cleanup | 1674–1680 |
| Mode selection | 28963–28998 |
| Frame dispatcher | 22287–22321 |
| Replay initialization | 5979–6010 |

Semantic references include `architecture.main-menu`, `architecture.ingame-manager`, `architecture.network-engine`, `architecture.lobby-handler` and `architecture.frame-dispatcher`.

This is an observed client architecture, not a complete runtime call graph. Continue with [networking](networking.md).
