# Architecture

The app is a client-side game. `app/page.tsx` owns the React HUD, settings, dialogs, touch controls and engine lifecycle. `lib/game/game.ts` coordinates the frame loop, fixed-step physics, input, tool interactions, effects and snapshot publication. The render world, wrap surfaces and camera are implemented in `arena.ts`; `physics.ts` bridges Rapier bodies to scene objects. `targets.ts` controls repeatable moving panels. Tool descriptions and shortcuts live in `tool-info.ts`; the model loader and pose logic are separated from the HUD. `audio.ts` manages bounded voices and uses synthesized fallbacks when recorded banks fail.

The standalone entry in `platform/pages/main.tsx` imports the same UI. Its relative base and bundled assets allow hosting below a project subpath. The optional Vinext entry uses `app/layout.tsx` and `vite.config.ts`; it is not required to play the standalone game.

Settings are stored locally under the legacy storage key; `normalizeSettings` validates numbers, enumerations and booleans. No game persistence service is required. On unmount the engine cancels its animation loop, event listeners, physics and graphics resources; asset initialization checks disposal before completing.

Asset production lives outside the runtime: Blender and Meshy/Tripo workflows, audio preparation, and review scripts. Do not run generation scripts against production assets without reviewing the resulting manifest and license notices.
