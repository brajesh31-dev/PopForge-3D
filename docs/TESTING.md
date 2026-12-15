# Testing and verification

Use `npm ci` before running `npm run typecheck`, `npm run lint`, `npm test`, `npm run build:pages` and `npm run build`. The CI workflow checks Node 22 and 24 and audits the entire dependency tree at high severity. Tests cover action controls, audio banks, game mechanics, collision and physics, tool model validation, touch handling, toybox interactions and saved preferences.

The Chromium smoke workflow serves the real static build under a subpath, waits for model initialization, validates malformed stored preferences, enters and pauses the game in desktop and mobile contexts, watches for page errors and failed assets, and uploads screenshot evidence. Chromium software rendering is not proof of GPU performance or every browser's compatibility.

Review workflow runs for the exact commit being released. A cancelled or queued run is not a passing run. See [Actions](https://github.com/brajesh31-dev/PopForge-3D/actions). Dependency changes need fresh tests even if the previous deployment succeeded.

## Pick the right test for a failure

| What failed | First check | Confirmation |
| --- | --- | --- |
| A link in a guide or the README | `node scripts/check-docs.mjs` | Open the linked heading and verify the described action |
| A stored setting after reopening | Preference and parsing tests | Try the exact live or local build with a fresh profile, then with saved settings |
| A blank arena or missing textures | Build the standalone output and serve it under the Pages subpath | Inspect browser errors and missing requests before changing the physics loop |
| Touch taps or pointer releases | Control unit tests plus mobile Chromium smoke | Repeat on the affected physical device; check reaction to cancellation and pause |
| A large first-frame pause or repeated frame dip | [Controlled performance case](PERFORMANCE.md) | Report loading and steady-play findings separately |
| A download mismatch | Tag-specific checksum manifest | Compare downloaded bytes and open the extracted web ZIP over HTTP |

The Pages build is the player-facing target. The worker build verifies a different entry point, not a requirement to deploy an additional server. Test the entry point the incident actually affects. A browser screenshot of the arena does not establish input handling or the release status.

## Local smoke environment

Install the Python packages in `tools/browser/requirements.txt` in a disposable environment, then install Playwright Chromium. For the exact server invocation and device arguments, follow the [browser workflow](../.github/workflows/browser.yml). This uses the generated Pages directory rather than the Vite development server so project-relative assets are tested as shipped. Check that the workflow completed on the same commit as the artifact you are reporting.
