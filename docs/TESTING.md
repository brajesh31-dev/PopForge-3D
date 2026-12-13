# Testing and verification

Use `npm ci` before running `npm run typecheck`, `npm run lint`, `npm test`, `npm run build:pages` and `npm run build`. The CI workflow checks Node 22 and 24 and audits the entire dependency tree at high severity. Tests cover action controls, audio banks, game mechanics, collision and physics, tool model validation, touch handling, toybox interactions and saved preferences.

The Chromium smoke workflow serves the real static build under a subpath, waits for model initialization, validates malformed stored preferences, enters and pauses the game in desktop and mobile contexts, watches for page errors and failed assets, and uploads screenshot evidence. Chromium software rendering is not proof of GPU performance or every browser's compatibility.

Review workflow runs for the exact commit being released. A cancelled or queued run is not a passing run. See [Actions](https://github.com/brajesh31-dev/PopForge-3D/actions). Dependency changes need fresh tests even if the previous deployment succeeded.
