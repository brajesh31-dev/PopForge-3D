<div align="center">

# PopForge 3D

**A tactile first-person playground for a wonderfully unnecessary amount of popping.**

[![Pages](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/pages.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/pages.yml)
[![CI](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/ci.yml)
[![CodeQL](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/codeql.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[**Enter the arena**](https://brajesh31-dev.github.io/PopForge-3D/) · [Gameplay recording](docs/GAMEPLAY.md) · [Documentation](docs/README.md)

</div>

## The playground

Pop individual bubbles, swing a mallet, send a bowling ball across the room, or chase three moving targets. All nine tools are available from the start. There is no account, score upload, payment, or backend required by the standalone game.

| Tool | Interaction |
| --- | --- |
| Fingertip | Trace individual bubbles |
| Mallet and bat | Sweep through the wrap |
| Bowling ball | Charge and release |
| Pop blaster | Aim at moving targets |
| Pop bomb | Trigger a spreading ripple |
| Rocket launcher | Launch an in-game projectile |
| Bowling cannon | Launch bouncing balls |
| Pop vacuum | Gather loose props |

![Nine-tool model library](docs/meshy-toolkit.png)

The image is a Blender asset contact sheet, not a browser screenshot. See the [actual gameplay recording](docs/GAMEPLAY.md) and [asset workflow](art/README.md).

## Run locally

Use Node.js 22.13 or newer, npm and a WebGL 2-capable browser.

```bash
git clone https://github.com/brajesh31-dev/PopForge-3D.git
cd PopForge-3D
npm ci
npm run dev:standalone
```

Open the local URL printed by Vite, then select **Enter the arena**. The optional Vinext development entry is `npm run dev`.

| Action | Desktop | Touch |
| --- | --- | --- |
| Move / look | WASD / right-drag | Left stick / drag |
| Use tool | Left click or F | Tap or action button |
| Switch tools | T, 1–9 or scroll | Equipped tool |
| Grab / drop | E | Grab |
| Jump | Space | Jump |
| Pause | Esc | Pause |
| Reinflate | R | Fresh wrap |

## Engineering

React and TypeScript drive the interface; Three.js renders the world and Rapier handles physics. The standalone Vite build shares the same game engine as the optional Vinext entry. Audio atlases have synthesized fallbacks. Embedded GLB textures and locally served fonts reduce runtime external dependencies.

```bash
npm run typecheck
npm run lint
npm test
npm run build:pages
npm run preview:pages
```

See [architecture](docs/ARCHITECTURE.md), [testing](docs/TESTING.md), [deployment](docs/DEPLOYMENT.md), [accessibility](docs/ACCESSIBILITY.md), [security](SECURITY.md), and [release process](docs/RELEASE-PROCESS.md). Workflow badges report live status; they do not establish a released version by themselves.

## License and credits

[MIT License](LICENSE) © 2026 Brajesh Kumar. Third-party asset notices are preserved in [audio credits](public/audio/CREDITS.md), [Geist font license](public/font-license.txt) and [model production notes](art/README.md). See [NOTICE.md](NOTICE.md) for distribution scope.
