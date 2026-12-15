# Architecture

The app is a client-side game. `app/page.tsx` owns the React HUD, settings, dialogs, touch controls and engine lifecycle. `lib/game/game.ts` coordinates the frame loop, fixed-step physics, input, tool interactions, effects and snapshot publication. The render world, wrap surfaces and camera are implemented in `arena.ts`; `physics.ts` bridges Rapier bodies to scene objects. `targets.ts` controls repeatable moving panels. Tool descriptions and shortcuts live in `tool-info.ts`; the model loader and pose logic are separated from the HUD. `audio.ts` manages bounded voices and uses synthesized fallbacks when recorded banks fail.

The standalone entry in `platform/pages/main.tsx` imports the same UI. Its relative base and bundled assets allow hosting below a project subpath. The optional Vinext entry uses `app/layout.tsx` and `vite.config.ts`; it is not required to play the standalone game.

Settings are stored locally under the legacy storage key; `normalizeSettings` validates numbers, enumerations and booleans. No game persistence service is required. On unmount the engine cancels its animation loop, event listeners, physics and graphics resources; asset initialization checks disposal before completing.

Asset production lives outside the runtime: Blender and Meshy/Tripo workflows, audio preparation, and review scripts. Do not run generation scripts against production assets without reviewing the resulting manifest and license notices.

## Runtime ownership

| Layer | Owns | Start here |
| --- | --- | --- |
| HUD and menus | Dialogs, controls, saved preferences and the latest engine snapshot | [app/page.tsx](../app/page.tsx) |
| Engine | Simulation clock, current interaction, counters, camera state and snapshot publication | [lib/game/game.ts](../lib/game/game.ts) |
| World | Three.js scene, wrap surfaces and the Rapier body adapter | [arena.ts](../lib/game/arena.ts), [physics.ts](../lib/game/physics.ts) |
| Input | Browser events and touch deltas that feed engine actions | [input.ts](../lib/game/input.ts), [touch.ts](../lib/game/touch.ts) |
| Assets | Shared model resources and bounded audio voices | [tools.ts](../lib/game/tools.ts), [audio.ts](../lib/game/audio.ts) |

## From page load to HUD update

1. The page reads and validates preferences, dynamically imports `BubbleGame`, and initializes models and physics before reporting readiness.
2. When playing, the frame callback combines keyboard and touch movement and advances physics in fixed 1/60-second steps. Elapsed time and the accumulator are capped so a slow frame cannot trigger an unbounded catch-up loop.
3. The engine reads the player's position back from physics, updates the camera, interactions and effects, then draws the arena. The held-tool view, when present, is rendered separately after clearing depth.
4. During active frames the HUD receives a copied snapshot on a roughly 95 ms cadence; explicit transitions also publish directly. Hidden documents and unchanged paused frames skip rendering.

The `bubble-wrap-settings` storage key carries older preferences forward. An explicit saved shake preference takes precedence over the reduced-motion default; see the [accessibility guide](ACCESSIBILITY.md) for supported inputs and limitations.

## Feedback loop

```mermaid
flowchart LR
    X["Browser input"] --> B["Input adapter and game state"]
    B --> F["Bounded, fixed-step physics"]
    F --> R["World and camera rendering"]
    F --> S["Copied engine snapshot"]
    S --> H["React HUD and settings"]
    F --> A["Optional bounded audio and effects"]
    H --> B
```

Keep durable option changes in the validated settings flow and temporary visual feedback in the runtime. Don't derive a player option from a single rendered frame. Record the exact build and mode when testing the [performance cases](PERFORMANCE.md).

## Asset ownership and cleanup

The game owns one `ToolLibrary` for all loaded models. A held model or portrait can share materials and geometry with other instances, so removing a single instance must not dispose the shared data. The library disposes those resources when its owning game is torn down. If initialization fails after some models have loaded, the partial library is cleaned up; if loading finishes after unmount, it is not attached to the scene.

On unmount, the engine disconnects its resize observer, aborts listeners, stops the animation loop, releases pointer lock if it owns it, and disposes physics, audio and rendering resources. A new effect or listener should have an explicit owner and cleanup path.

## Verify a change where it ships

| Change | Verification |
| --- | --- |
| Input or controls | Run [interaction](../tests/interaction.test.ts) and [touch](../tests/touch.test.ts) tests; exercise enter, pause and resume with desktop and touch controls. |
| Movement or collision | Run the [physics](../tests/physics.test.ts) and [gameplay](../tests/gameplay.test.ts) checks and verify the visible result in the built game. |
| Audio or model assets | Run [audio](../tests/audio.test.ts) and [model](../tests/tool-models.test.ts) tests as applicable; check actual network requests and update [asset notices](../NOTICE.md) with any changed source or terms. |
| Hosting or asset paths | Run `npm run build:pages` and check `outputs/pages/site` under a project subpath, not only `/`. Also run `npm run build` for the optional Vinext entry. |

See the [testing guide](TESTING.md), [deployment notes](DEPLOYMENT.md), and [release process](RELEASE-PROCESS.md) for commands and release gates.
