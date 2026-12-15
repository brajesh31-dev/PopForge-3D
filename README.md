<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/popforge-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/popforge-light.svg" />
  <img src="docs/assets/popforge-light.svg" alt="PopForge 3D, a first-person browser playground by Brajesh Kumar" width="100%" />
</picture>

# PopForge 3D

**A tactile first-person playground for a wonderfully unnecessary amount of popping.**

[![Pages](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/pages.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/pages.yml)
[![CI](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/ci.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/ci.yml)
[![CodeQL](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/codeql.yml/badge.svg)](https://github.com/brajesh31-dev/PopForge-3D/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[**Enter the arena**](https://brajesh31-dev.github.io/PopForge-3D/) · [Gameplay recording](docs/GAMEPLAY.md) · [Documentation](docs/README.md) · [Download v1.0.0](https://github.com/brajesh31-dev/PopForge-3D/releases/tag/v1.0.0)

</div>

[Play](#the-playground) · [Download](#play-or-download) · [Local setup](#run-locally) · [Engineering](#engineering) · [Support](SUPPORT.md)

## Contents

- [The playground](#the-playground)
- [Play or download](#play-or-download)
- [Your first minute](#your-first-minute)
- [Run locally](#run-locally)
- [Engineering](#engineering)
- [License and credits](#license-and-credits)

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

## Play or download

Use the [live arena](https://brajesh31-dev.github.io/PopForge-3D/) for a quick start. The [v1.0.0 release](https://github.com/brajesh31-dev/PopForge-3D/releases/tag/v1.0.0) includes a ready-to-host web ZIP, a source ZIP, and `SHA256SUMS`. Compare the download against that manifest, extract the web ZIP, and serve it over HTTP. The live Pages build can change; the tagged bundles are the reproducible choice.

Start with [a first-session walkthrough](docs/FIRST-SESSION.md) if you want to verify the original controls, or [record a repeatable performance case](docs/PERFORMANCE.md). PopForge is a standalone browser game, not an npm library. See [deployment](docs/DEPLOYMENT.md) for hosting and [support](SUPPORT.md) if the arena does not load.

## Your first minute

Pick **Fingertip**, approach the wrap, and use one tap or press **F** once. Look for the struck bubble changing and the session counter updating. Start with one action before trying a sweep; that makes it easier to separate delayed input from rendering or audio problems. On touch, use the left stick for movement and drag separately to look. On desktop, right-drag works without capturing the pointer; **L** toggles optional mouse look.

Pause to adjust **Pop volume**, **Look sensitivity**, **Camera shake**, or **Extra detail**. Turn Extra detail off for a simpler comparison on a slower device. Choose **Fresh wrap** in the pause menu to repeat the same setup. The [first-session guide](docs/FIRST-SESSION.md) covers what to check if something feels wrong.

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
| Switch tools | T, 1–9 or scroll | Tap equipped tool |
| Grab / drop | E | Grab |
| Jump | Space | Jump |
| Pause | Esc | Pause |
| Reinflate | R | Fresh wrap in pause menu |

## Engineering

![PopForge feedback study: input, simulation and feedback](docs/assets/arena-flow.svg)

React and TypeScript drive the interface; Three.js renders the world and Rapier handles physics. The standalone Vite build shares the same game engine as the optional Vinext entry. Audio atlases have synthesized fallbacks. Embedded GLB textures and locally served fonts reduce runtime external dependencies.

```bash
npm run typecheck
npm run lint
npm test
npm run build:pages
npm run preview:pages
```

See [architecture](docs/ARCHITECTURE.md), [testing](docs/TESTING.md), [deployment](docs/DEPLOYMENT.md), [accessibility](docs/ACCESSIBILITY.md), [privacy](docs/PRIVACY.md), [security](SECURITY.md), [release process](docs/RELEASE-PROCESS.md), and [checklist coverage](docs/PROJECT-CHECKLIST.md). Workflow badges report live status; they do not establish a released version by themselves.

## License and credits

[MIT License](LICENSE) © 2026 Brajesh Kumar. Third-party asset notices are preserved in [audio credits](public/audio/CREDITS.md), [Geist font license](public/font-license.txt) and [model production notes](art/README.md). See [NOTICE.md](NOTICE.md) for distribution scope.
