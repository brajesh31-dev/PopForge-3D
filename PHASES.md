# PopForge 3D release phases

Run these phases in order. Mark a phase complete only when its exit criteria have evidence. Record commit SHAs, workflow links, and PR decisions here. Never waive a failed gate to publish. The first stable version in `package.json` is `1.0.0`.

| Phase | Status | Exit criteria |
| --- | --- | --- |
| 1. Baseline and plan | Complete | Inventory branches, open PRs, release state, distribution targets and failing workflows. |
| 2. Dependencies and Actions | Complete | Clean lockfile install; zero npm audit findings; resolve available security alerts; fix failures in CI, browser smoke, and the dependency-candidate workflow; make Pages, CodeQL and browser checks pass. Exercise gameplay on desktop and mobile without disabling the checks. |
| 3. Pull request resolution | In progress | Review every open PR against the repaired baseline. Integrate compatible changes after checks; close superseded, incompatible or redundant PRs with a specific disposition and preserve unique work. Verify zero open PRs. |
| 4. Branch cleanup and release candidate | Pending | Verify ancestry or preserve unique commits before deleting obsolete branches. Verify only `main` remains. Run CI, Pages, CodeQL and browser checks successfully on the exact final `main` SHA and verify the live site. |
| 5. Publish and verify | Pending | Run the gated release workflow; verify tag `v1.0.0` targets the tested SHA, both ZIPs are downloadable, checksums match, and Pages, PR count and branch count still satisfy the release criteria. |

## Phase 1 evidence

- Starting commit: `8bcb140f46346931327a0bb6672adbda48e34f94`.
- [Open PRs](https://github.com/brajesh31-dev/PopForge-3D/pulls): #5–#14, all Dependabot. The repository had 11 branches: `main` plus those ten heads. No GitHub release was published.
- [CI](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425198) failed its dependency audit: 1 critical, 7 high, 2 moderate and 1 low. Its Node 22 and 24 verify jobs passed.
- [Browser smoke](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425205) timed out waiting for the arena to become playable. [Dependency candidate](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49180425246) failed clean installation because its React and React Server Components versions did not match.
- Pages and CodeQL workflows passed on the baseline; CodeQL workflow success does not by itself establish that there are no open alerts. The [live preview](https://brajesh31-dev.github.io/PopForge-3D/) served the game page.
- Distribution: GitHub Pages plus downloadable source and web ZIPs and SHA-256 checksums. The private application manifest is not published to package registries. See [release process](docs/RELEASE-PROCESS.md).

## Phase 2 evidence

Verified on `b304ec01d7b67736fa362de93d1b9d83f969595e`: [CI on Node 22 and 24](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49187034823), [desktop and mobile browser smoke](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49187034767), [CodeQL](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49187034815), and [Pages](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49187034793). The lockfile audit reports zero findings. Checked the GitHub security dashboard: no open Dependabot alerts, no open CodeQL alerts on `main`, and no secret-scanning findings. The [dependency-candidate check](https://github.com/brajesh31-dev/PopForge-3D/actions/runs/49186593375) passed on the preceding workflow commit with the same dependency files.

## Phase 3 PR disposition

| PR | Resolution |
| --- | --- |
| #5 | Configure Pages v6.0.0 was pinned and verified in Phase 2. |
| #6 | Deploy Pages v5.0.1 was pinned and verified in Phase 2. |
| #7 | Upload Pages Artifact v5.0.0 was pinned and verified in Phase 2. |
| #8 | Upload Artifact v7.0.2 was pinned and verified in Phase 2. |
| #9 | Checkout v7.0.1 was pinned and verified in Phase 2. |
| #10 | Three.js and its type declarations are updated together to the 0.187 series. |
| #11 | Oxlint 1.97.0 is paired with oxlint-tsgolint 7.0.2009; the isolated bump left an incompatible peer and referenced a removed rule. The React correctness rules remain enabled. |
| #12 | Input OTP is updated to 1.5.0. |
| #13 | Workers types 5.20261210.1 already superseded the proposed version and passed Phase 2. |
| #14 | Tailwind Merge is updated to 3.7.3. |

## Handoff

Resume at Phase 3. Do not merge PRs or delete branches before their phases, and do not publish a tag until the final candidate has passed all checks.
