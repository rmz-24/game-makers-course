# Runtime spike findings (Phase 0)

**Date:** 2026-12-04
**Status:** FINAL. Questions 1-5 answered on a Windows laptop (headless Chromium and WebKit through Playwright). Real-device checks (Task 5) passed on 2026-12-04.
**Plan:** `docs/superpowers/plans/2026-12-04-web-phase0-runtime-spike.md`

## Versions

| Thing | Version |
|---|---|
| Pyodide | 314.0.8 (the new version scheme: 314 = Python 3.14) |
| Python | 3.14.2 |
| pygame-ce | 2.5.7 (SDL 2.32.10), in Pyodide's package list, no extra dependencies |
| Test browsers | Playwright 1.65 Chromium and WebKit 27.2 (playwright webkit v2388) on Windows 11 |

## Answers

### 1. Does pygame-ce draw a course game into a canvas at 60 fps with the loop transform? **Yes.**

- `pyodide.canvas.setCanvas2D(canvas)` once, then `runPythonAsync(transformed, { globals, filename })`.
- s05 game loop runs at 61-62 frames a second in both engines. Chromium paints at 60 frames a second.
- Headless WebKit on Windows only painted 35-41 frames a second while the game loop still ran at 62. This is probably the headless Windows WebKit build, not Safari. Check on the iPad.
- The shim's `await asyncio.sleep(0)` after `clock.tick()` is enough. `clock.tick(60)` still sets the pace.

### 2. Do fonts, images, sound and the biggest file work? **Yes, with two notes.**

- All 11 answer files (s03-s13 including `s13_coin_quest_levels.py`) ran 200+ frames with no Python error in both engines. Screenshots match the desktop look (art, text, menu, level previews).
- **Fonts:** `pygame.font.SysFont("Arial", 30)` falls back to pygame's built-in default font by itself. Text shows correctly. The only problem: a `UserWarning: The system font 'Arial' couldn't be found...` line goes to stderr. **Phase 1:** hide that one warning (`warnings.filterwarnings("ignore", message="The system font")` in the loader) instead of shipping a font.
- **Sound:** Chromium: `pygame.mixer.init()` works (44100 Hz, 16-bit, stereo) and the AudioContext was already `running` with no tap (headless autoplay rules are loose). Playwright's WebKit on Windows has no Web Audio at all: `mixer.init()` raises `pygame.error: No audio context available`, and the course's own `try/except` keeps the game running silently. So the "no sound" path is proven. Real Safari sound is checked in Task 5.
- **Note for Phase 1:** `s13_coin_quest_levels.py`'s menu uses keys 1-5, ENTER and ESC, or a mouse click. Mouse clicks work (question 3), so on a tablet a tap picks a level. The ESC "back to menu" key has no touch button yet: add `escape` to `TouchKey` and `controlsFor` when the source uses `K_ESCAPE`.

### 3. Do on-screen buttons reach `get_pressed()`? **Yes, plain synthetic events work.**

- `canvas.dispatchEvent(new KeyboardEvent('keydown', { key, code, keyCode, which, bubbles: true }))` (and `keyup`) works. So does dispatching on `window` or `document`.
- Holding → moves the s05 ship 6 px per frame continuously and stops at the wall (x = 740). Releasing stops it.
- One Space tap in s06 fires exactly one laser (`KEYDOWN`).
- Mouse: on a canvas shown at 396 px wide, the centre reads as game (400, 298) and a click at 3/4 reads as (600, 448). SDL maps the CSS scaling correctly.
- The Python-side fallback is not needed.

### 4. Does Stop always work, including a loop with no `tick`? **Yes.**

- Stop (`__gm.request_stop()`, checked in `tick` and `go`) ends a run in 19-24 ms. Five Run/Stop cycles in a row work without reloading.
- The no-tick loop (`while True:` with no `clock.tick`) keeps the page responsive (4-11 ms to answer a script call while it runs). It draws, sends the `no_tick` hint after 2 s, and stops in about 20 ms.
- Pressing Run while a game runs stops the first run cleanly before starting the second.

### 5. Does `input()` work in a worker under the COOP/COEP headers? **Yes.**

- With `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`, `crossOriginIsolated` is true. Pyodide from the jsDelivr CDN still loads (page and module worker), so the headers do not force self-hosting. Phase 1 self-hosts anyway (school firewalls, offline).
- `s02_password_demo.py`: the prompt shows, typing `ramzi` prints `Welcome to the system`. `s02_guess_the_number.py` plays.
- `input()` prompts arrive because stdout uses `setStdout({ write })` (raw bytes), not `batched` (which waits for a newline).
- Stop while waiting in `input()`: writing a STOP flag into the stdin buffer ends the run in 4-9 ms. No worker restart needed. Run again afterwards works.
- `while True: print("hi")`: the page stays responsive (1-2 ms), output arrives in about 9 batched messages, the 1 MB cap note shows, Stop takes 1-2 ms.
- A busy loop with no printing and no input stops through the interrupt buffer in 1 ms.

### 6. First load time. **Laptop numbers only so far.**

| Where | Python ready | pygame-ce loaded | Ready to run |
|---|---|---|---|
| Laptop, localhost dev server, CDN, warm cache | 1.4-2.4 s | 1.5-2.7 s | 1.5-2.7 s |
| Laptop, first run, cold cache | 5.1 s | 6.6 s | 6.6 s |
| Real devices (Task 5), on `https://pygame-with-ramzi.com` | Passed; per-device times not recorded | | |

## Decisions for Phase 1

| Topic | Decision | Plan tasks affected |
|---|---|---|
| Pyodide version | Pin `pyodide` 314.0.8 (Python 3.14.2, pygame-ce 2.5.7) | 1, 4 |
| Game runner thread | Main thread with the loop transform, as planned | 6 |
| Yield in the shim | `await asyncio.sleep(0)` after `clock.tick()`, as planned | 5 |
| Fonts | No font file. Hide the `SysFont` warning in the loader | 4 |
| Sound | As planned. Missing audio is already handled by the course code. Add "tap to enable sound" only if the iPad needs it (Task 5) | 4, 11 |
| Touch keys | Synthetic `KeyboardEvent` on the canvas, as planned. Add `escape` key when the source uses `K_ESCAPE` | 6, 11 |
| Terminal stdout | `setStdout({ write })`, not `batched`, so `input()` prompts show | 7 |
| Terminal stop | STOP flag in the stdin buffer plus the interrupt buffer; `terminate()` stays as the 1 s fallback | 7 |
| Self-hosting | Not forced by COEP, kept for firewalls and offline | 4 |

## Device results (Task 5)

The teacher ran the device checklist (spike README, steps 1-9) on the deployed spike at `https://pygame-with-ramzi.com` (Hostinger, behind the Hostinger CDN, `crossOriginIsolated` true) and reported that the checks passed. Per-device details (device and browser names, load times, sound behaviour) were not recorded here.

This covers the open points from questions 1, 2 and 6: the game runs smoothly on the devices, touch controls and FIRE work, text and sound pass, and `input()` works in the worker.

PageSpeed on the same page (Lighthouse from Google's servers): performance 70 on mobile and desktop, 100 for accessibility, best practices and SEO. The remaining cost is Total Blocking Time (7.4 s mobile, 10.7 s desktop) from starting Pyodide at page open. Phase 1 loads Python on the first Run of a game instead (see the Phase 1 plan's Global Constraints).

## Go / no-go

**GO.** Every question passed on the laptop, and the real-device checks passed. Phase 1 can start with the decisions above.
