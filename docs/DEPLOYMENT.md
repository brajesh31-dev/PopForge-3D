# Deployment

GitHub Pages serves the standalone Vite output at the project subpath. `npm run build:pages` writes `outputs/pages/site`; `npm run preview:pages` serves it locally. Pages is configured to deploy from Actions, not a generated branch. The Pages workflow installs the lockfile, type-checks, lints, tests, builds and uploads only the site output.

Production URL: https://brajesh31-dev.github.io/PopForge-3D/ . Check the deployment workflow's actual environment URL and status before announcing an update.

The optional Vinext/Cloudflare build uses `npm run build` and `npm start`. It is a separate development/deployment option and is not necessary for the static site. Do not deploy a server build while its security audit fails. Use the release workflow to distribute source and a web archive with checksums.
