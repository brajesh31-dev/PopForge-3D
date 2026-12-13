# Release process

A stable release is built from main. Require successful push runs of CI, Pages, CodeQL and browser verification for the exact release commit; review security findings separately. The workflow repeats installation, type-checking, lint, tests, audit and static build before producing a source ZIP, web ZIP and SHA256SUMS. It uses the version in package.json and rejects non-semver stable versions.

Run the **Publish verified GitHub release** workflow on main only after all gates pass. The workflow creates a version tag at the verified commit and attaches the archives. Do not overwrite a published tag. Verify the release assets and checksum, the live Pages URL, the zero-open-PR target and the branch inventory after publication.

The app's package is deliberately private; it is not a reusable npm library. npm, GitHub Packages and npm-backed CDNs would require a separately designed public package with a meaningful API. The supported distribution is GitHub Pages plus GitHub release archives.
