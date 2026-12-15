# Measuring the arena

Compare the same build, camera position, viewport and graphic settings. Separate initial shader/model/audio loading from steady interaction. A large first-frame pause and a repeatable dip while playing have different causes. Compare lower detail against the original at the same scene, rather than changing the resolution, effects and camera at once.

| Case | Record |
| --- | --- |
| Load and enter | Time to a usable Enter control; asset or initialization errors |
| Idle and focused | Viewport, graphic setting, motion option, expected motion and current frame pace |
| Sweep across the wrap | Repeated input at the same orientation and responsiveness of feedback |
| Pause, resume, rotate device | Unexpected redraws, changing input position or duplicated listeners |
| Repeat mount and cleanup | Whether scene, sound and keyboard resources accumulate |

The browser workflow uses software Chromium for repeatable smoke checks. Use a physical device when reporting real GPU or touch performance. For runtime ownership and fixed-step limits, read [Architecture](ARCHITECTURE.md). Do not advertise a universal FPS without a measured, reproducible profile.
