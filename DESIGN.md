# PopForge 3D design notes

## Interface

The live Three.js room fills the viewport behind the controls. White surfaces and navy text keep counters legible over colored obstacles. Royal blue marks primary actions and selected tools. Teal highlights keyboard focus, the brand mark and contact feedback.

The equipped tool opens a three-by-three picker. Opening it pauses play so selecting a tool cannot also fire it. The picker scrolls on short screens. On desktop, use T to open it or 1–9 to select directly.

On touchscreens, the left stick moves the player. Tap the arena to use a tool or drag to look around. Each gesture tracks its own pointer. Cancelling a charged throw discards the charge. Camera shake can be disabled independently of tool animation.

## Materials and motion

- Separate neutral clear film from its colored backing. Use nonmetallic physical transmission with a small optical thickness, white dielectric reflections, restrained roughness, and no rainbow tint. The colored forms stay legible through the film.
- Replace the hemisphere-plus-torus silhouette with a shallow molded dome tapering into a flat weld. Small deterministic changes in height and rotation break the identical-stud look.
- Keep the perimeter intact when popping. Blend pocket vertices and normals toward a folded shape, strengthen fine wrinkle normals, and reset both geometry state and gameplay state on reinflation.
- Use continuous backing sheets with subtle grain and dark contact rings at the pocket welds. Mipmapped material maps avoid noisy texture shimmer at distance.
- Ground the room with a neutral, lower-saturation material palette, soft shadow filtering, lower ambient wash, and overhead area lights. Reflection panels match the overhead strips and establish long white highlights on the plastic.
- Keep GPU instancing. Balanced quality uses a smaller transmission buffer; high quality increases its resolution. No image downloads or external services are required during play.

Material implementation follows [Three.js physical transmission](https://threejs.org/docs/pages/MeshPhysicalMaterial.html) and [rectangular area lights](https://threejs.org/docs/pages/RectAreaLight.html). This remains a real-time approximation of packing film; it does not simulate cloth or air pressure.

## Models and audio

The game loads nine GLBs from `public/models/`. The picker renders portraits from the same models. The [asset workflow](art/README.md) distinguishes the current exports from earlier Blender libraries.

The two WAV banks load on demand. [Audio credits](public/audio/CREDITS.md) cover source recordings, edits and synthesized cues. The game can synthesize fallback sounds when a bank fails to load.
