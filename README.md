# PopForge 3D

A first-person bubble wrap sandbox by [Brajesh Kumar](https://github.com/brajesh31-dev). Trace a line of pops with your fingertip, bounce a bowling ball across the room, or chase three drifting targets. All nine tools are available from the start.

[Repository](https://github.com/brajesh31-dev/popforge-3d) · [Gameplay recording and timestamps](docs/GAMEPLAY.md) · [Design notes](DESIGN.md)

## Run locally

Use Node.js 22.13 or newer and npm.

```sh
git clone https://github.com/brajesh31-dev/popforge-3d.git
cd popforge-3d
npm ci
npm run dev
```

Open the local URL printed by Vite in a WebGL 2 browser. Select **Enter the arena** to begin.

## Controls

| Action | Desktop | Touch |
| --- | --- | --- |
| Move and look | WASD and right-drag | Left stick and drag the arena |
| Use a tool | Left click or F | Tap the arena or the action button |
| Switch tools | T, 1–9 or scroll | Tap the equipped tool |
| Grab or drop | E | Grab button |
| Jump | Space | Jump button |
| Pause | Esc | Pause button |
| Reinflate | R | Fresh wrap in the pause menu |

## Build and publish

Run `npm run typecheck`, `npm run lint` and `npm test` to check the project. Use `npm run build` and `npm start` for the Vinext app. Use `npm run build:pages` and `npm run preview:pages` for the standalone site.

In the repository, open **Settings → Pages** and select **GitHub Actions** as the deployment source. Push to `main` or run [the Pages workflow](.github/workflows/pages.yml) manually. It checks the project, builds it and publishes only `outputs/pages/site/`. The expected project URL is [brajesh31-dev.github.io/PopForge-3D/](https://brajesh31-dev.github.io/PopForge-3D/).

## License and credits

[MIT License](LICENSE) © 2026 Brajesh Kumar. See the [audio credits](public/audio/CREDITS.md), [Geist font license](public/font-license.txt) and [model production notes](art/README.md) for third-party assets.
