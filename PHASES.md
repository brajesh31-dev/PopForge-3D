# PopForge 3D release phases

Run these phases in order. Mark a phase complete only when its exit criteria have evidence. Record commit SHAs, workflow links, and PR decisions here. Never waive a failed gate to publish. The first stable version in `package.json` is `1.0.0`.

| Phase | Status | Exit criteria |
| --- | --- | --- |
| 1. Baseline and plan | Complete | Inventory branches, open PRs, release state, distribution targets and failing workflows. |
| 2. Dependencies and Actions | In progress | Clean lockfile install; zero npm audit findings; resolve available security alerts; fix failures in CI, browser smoke, and the dependency-candidate workflow; make Pages, CodeQL and browser checks pass. Exercise gameplay on desktop and mobile without disabling the checks. |
| 3. Pull request resolution | Pending | Review every open PR against the repaired baseline. Integrate compatible changes after checks; close superseded, incompatible or redundant PRs with a specific disposition and preserve unique work. Verify zero open PRs. |
| 4. Branch cleanup and release candidate | Pending | Verify ancestry or preserve unique commits before deleting obsolete branches. Verify only `main` remains. Run CI, Pages, CodeQL and browser checks successfully on the exact final `main` SHA and verify the live site. |
| 5. Publish and verify | Pending | Run the gated release workflow; verify tag `v1.0.0` targets the tested SHA, both ZIPs are downloadable, checksums match, and Pages, PR count and branch count still satisfy the release criteria. |

## Phase 1 evidence

- Starting commit: `8bcb140f46346931327a0bb6672adbda48e34f94`.
- [Open PRs](https://github.com/brajesh31-dev/PopForge-3D/pulls): #5–#14, all Dependabot. The repository had 11 branches: `main` plus those ten heads. No GitHub release was published.
- [CI](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425198) failed its dependency audit: 1 critical, 7 high, 2 moderate and 1 low. Its Node 22 and 24 verify jobs passed.
- [Browser smoke](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425205) timed out waiting for the arena to become playable. [Dependency candidate](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425246) failed clean installation because its React and React Server Components versions did not match.
- Pages and CodeQL workflows passed on the baseline; CodeQL workflow success does not by itself establish that there are no open alerts. The [live preview](https://brajesh31-dev.github.io/PopForge-3D/) served the game page.
- Distribution: GitHub Pages plus downloadable source and web ZIPs and SHA-256 checksums. The private application manifest is not published to package registries. See [release process](docs/RELEASE-PROCESS.md).

## Handoff

Resume at Phase 2. Do not merge PRs or delete branches before their phases, and do not publish a tag until the final candidate has passed all checks.
