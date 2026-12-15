# Local settings and game data

PopForge's standalone Pages build is a browser game. It does not require accounts, upload scores, or store player progress on a backend. It uses local browser storage for preferences such as volume and camera settings. The historic key is retained so existing preferences continue to work; changing sites or opening a clean browser profile uses separate storage.

GitHub Pages handles routine web requests independently from play. A local HTTP copy can be tested without the Pages origin. Do not attach real browser profiles or unrelated local storage to an issue. To report a preferences problem, use a small isolated reproduction and describe the changed option rather than exporting unrelated browser data. See [Accessibility](ACCESSIBILITY.md) and [Security](../SECURITY.md).
