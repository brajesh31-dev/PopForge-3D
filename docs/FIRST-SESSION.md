# First session in PopForge 3D

Open the [live arena](https://brajesh31-dev.github.io/PopForge-3D/) in a WebGL 2-capable browser. No sign-in is required. Wait for the **Enter the arena** button, then start. Rendering, model preparation, and sound readiness do not necessarily finish on the same frame.

## Pop one bubble

1. Select **Fingertip** using the equipped tool control if it is not already selected.
2. Walk toward the wrap. On desktop, use WASD and right-drag; on touch, use the left stick and drag to look. Movement and aim are separate inputs.
3. Aim at a bubble and make one input: **F** or left click on desktop, or a tap or the action button on touch.
4. Look for one bubble changing and the local count increasing. If the arena reacts but is silent, check mute and **Pop volume** before diagnosing input. **Test the new pop** in Settings tests sound separately.
5. Pause with Esc or the pause button. Use **Fresh wrap** before comparing the same action again. On desktop, R also refreshes the wrap in play.

If you prefer pointer lock, press **L** to toggle mouse look while in play. Right-drag is available if you don't want pointer lock. Esc releases the cursor and pauses. For the complete input table see the [README](../README.md#run-locally).

## Change one setting at a time

| What feels wrong | What to try | How to tell if it helped |
| --- | --- | --- |
| Looking jumps too far | Lower **Look sensitivity** one step | Repeat the same short movement without moving across the room |
| Impact movement is uncomfortable | Turn off **Camera shake** | Repeat a single pop; separate camera movement from other visual effects |
| Sound is distracting | Lower **Pop volume** or mute the game; optionally turn off **Pop as you walk** | Compare a stationary pop and walking separately |
| Interaction feels slow after entry | Turn off **Extra detail** and repeat the same short pass | Compare steady interaction, not the first moment of loading |
| No response to a keyboard shortcut | Resume if paused, close dialogs, then check the visible **View controls** panel | Confirm focus is in play before reporting a key binding |

See [Accessibility](ACCESSIBILITY.md) for tested and unsupported access paths. Reduced camera shake does not remove every effect or eliminate the need for visually guided aiming.

## Blank screen or broken download

If the live arena stays blank, begin with WebGL 2 availability and hardware acceleration. If the live arena works but the downloaded copy fails, host the extracted web ZIP over HTTP instead of opening it from disk. Do not move only the HTML file: it needs its assets beside it. For a bug report include the build or release, browser, device, and whether the failure reproduces after a fresh wrap. See [Deployment](DEPLOYMENT.md), [Testing](TESTING.md), and [Performance](PERFORMANCE.md).
