# Game Makers Online, Phase 0: Runtime Spike Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Answer the six runtime questions in spec section 6 and write a go/no-go, so Phase 1 builds on facts.

**Architecture:** One throwaway Vite page outside both repos. It loads Pyodide from the jsDelivr CDN, runs course files in a `<canvas>` with a crude version of the loop transform, and runs text programs in a worker with `SharedArrayBuffer` stdin. The only kept output is the findings document.

**Tech Stack:** Vite (vanilla TS), Pyodide (latest stable that lists `pygame-ce`), Cloudflare Pages (`wrangler`).

**Spec:** `docs/superpowers/specs/2026-12-04-game-makers-web-design.md` (sections 5 and 6)

## Global Constraints

- Spike code lives in `C:\Projects\gm-runtime-spike\` and is never committed to either repo. It is deleted after the findings are approved.
- Course files are used unchanged, copied from `C:\Projects\game-makers-course\game_makers\code\`.
- Commits (findings doc only, in `game-makers-course`) are authored by Ramzi. No `Co-Authored-By` line, no mention of Claude or Claude Code.
- Every `.md` under `game_makers/` needs a PDF. The findings doc goes in `docs/`, which is outside `game_makers/`, so no PDF.
- Record exact versions (Pyodide, pygame-ce, Python, browsers, devices) in the findings.

## Review Focus

- A loop with no `clock.tick` must not freeze the tab, and Stop must still work: test it explicitly in Task 1, not only the happy path.
- Holding a touch button must behave like a held key (`get_pressed()` stays true while held), not one tap: Task 3 tests hold as well as tap.
- Sound may need a user tap before audio unlocks, especially on iPad Safari: Task 2 tests sound with and without a prior tap.
- `input()` must work after a Stop and a restart, not only on the first run: Task 4 tests run, stop, run again.
- First load on a cold cache over real school wifi, not localhost: Task 5 measures on the deployed site with the cache cleared.

---

### Task 1: Run `s05_move_the_ship.py` in a canvas, with Stop (questions 1 and 4)

**Files (throwaway):**
- Create: `C:\Projects\gm-runtime-spike\index.html`, `src\main.ts`, `src\gm_shim.py`, `public\assets\*` (copy of course `code/assets/`), `public\code\*.py` (copy of course `code/*.py`)

**Interfaces:**
- Produces (for findings only): the working sequence of Pyodide calls.

- [ ] **Step 1: Create the Vite project**

Run: `cd C:\Projects && npm create vite@latest gm-runtime-spike -- --template vanilla-ts && cd gm-runtime-spike && npm install`
Expected: `npm run dev` serves the Vite starter page.

- [ ] **Step 2: Load Pyodide and pygame-ce**

In `main.ts`: load `pyodide.js` from `https://cdn.jsdelivr.net/pyodide/v<latest>/full/`, call `loadPyodide()`, `await pyodide.loadPackage('pygame-ce')`, `pyodide.canvas.setCanvas2D(canvas)` on an 800 × 600 `<canvas id="canvas">`. Write every file of `public/assets/` into `/home/pyodide/assets/` with `pyodide.FS.mkdirTree` and `pyodide.FS.writeFile`.
Expected: console shows the pygame-ce version banner. Record Pyodide, Python and pygame-ce versions.

- [ ] **Step 3: Write `gm_shim.py` and a crude transform**

`gm_shim.py` (register as module `__gm` by writing it to `/home/pyodide/__gm.py`):
- `stop_requested: bool`, `request_stop()`, `class GMStop(Exception)`.
- `async def tick(clock, fps)`: calls `clock.tick(fps)`, then `await asyncio.sleep(0)`, raises `GMStop` if `stop_requested`, returns the tick result.
- `async def go(cond)`: if more than 16 ms since last yield, `await asyncio.sleep(0)`; raises `GMStop` if `stop_requested`; returns `cond`.

Crude transform in TS (regex is fine for the spike): `clock.tick(` + args + `)` becomes `(await __gm.tick(clock, ` + args + `))`; a line matching `^while (.*):$` becomes `while await __gm.go((\1)):`. Prepend `import __gm` on the same first line as the file's first statement is NOT needed for the spike; inject `__gm` into the globals dict instead.

- [ ] **Step 4: Run s05 and observe**

Run `pyodide.runPythonAsync(transformed, { globals })` with a fresh globals dict.
Expected to record: does the ship draw; FPS (use `requestAnimationFrame` counter on the page and `clock.get_fps()` printed every second); does ← → move it after clicking the canvas; CPU use in Task Manager.

- [ ] **Step 5: Stop**

Add a Stop button calling `__gm.request_stop()`; after the run promise settles, run `import pygame; pygame.quit()` and clear the canvas.
Expected to record: Stop ends the run within one frame; Run again works without reloading the page (do it 5 times).

- [ ] **Step 6: No-tick loop**

Run this program:
```python
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
x = 0
while True:
    x = x + 1
    screen.fill((x % 255, 0, 0))
    pygame.display.flip()
```
Expected to record: the tab stays responsive (page buttons clickable), the colour changes, Stop works.

### Task 2: Fonts, images, sound, biggest file (question 2)

**Files (throwaway):** `src\main.ts` (add a file picker for every `public/code/*.py`)

- [ ] **Step 1: Run each answer file**

Run `s03`, `s04`, `s06`, `s07`, `s08_space_defender_v1.py`, `s09_pictures_and_animation.py`, `s10_space_defender_final.py`, `s11_gravity.py`, `s12_platforms.py`, `s13_coin_quest.py`, `s13_coin_quest_levels.py`.
Expected to record, per file: runs / error text; looks the same as the desktop version (compare side by side with `python <file>` run from `game_makers/code`).

- [ ] **Step 2: Fonts**

Check `pygame.font.SysFont("Arial", 30)` in s08: text visible? If not, write a free TTF (e.g. DejaVu Sans) to `/home/pyodide/` and test `pygame.font.SysFont` falling back to it, and `pygame.font.Font(path, 30)`.
Expected to record: which approach shows text.

- [ ] **Step 3: Sound**

In s10, shoot with Space: (a) on first load with no prior tap on the page, (b) after a tap on a "Enable sound" button that resumes the `AudioContext`.
Expected to record: sound plays in (a)/(b) on desktop Chrome and on iPad Safari (Task 5).

### Task 3: On-screen buttons reach `get_pressed()` (question 3)

**Files (throwaway):** `src\main.ts` (add ← → Space buttons under the canvas)

- [ ] **Step 1: Synthetic keyboard events**

On `pointerdown` dispatch `new KeyboardEvent('keydown', { key: 'ArrowLeft', code: 'ArrowLeft', keyCode: 37, bubbles: true })` to the canvas (and also try `window`/`document`), `keyup` on `pointerup`/`pointercancel`/`pointerleave`.
Expected to record: in s05, holding ← moves the ship continuously; tap moves a little; in s06, Space tap fires one laser. Which target worked.

- [ ] **Step 2: Fallback if Step 1 fails**

Post events from Python: expose `__gm.press(key_const, down)` that calls `pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=...))`. Note: this fixes `KEYDOWN` but not `get_pressed()`. Record whether `get_pressed()` can be made to work (e.g. by wrapping `pygame.key.get_pressed` in the shim).
Expected to record: the approach Phase 1 should use.

### Task 4: `input()` in a worker (question 5)

**Files (throwaway):** `src\worker.ts`, `vite.config.ts`

- [ ] **Step 1: Cross-origin isolation in dev**

`vite.config.ts`: `server.headers` = `{ 'Cross-Origin-Opener-Policy': 'same-origin', 'Cross-Origin-Embedder-Policy': 'require-corp' }`.
Expected: `self.crossOriginIsolated === true` in the console. Note whether the jsDelivr CDN still loads under `require-corp` (if not, copy Pyodide into `public/`).

- [ ] **Step 2: Blocking stdin**

Worker loads Pyodide, `setStdout({ batched })` posts lines to the page, `setStdin({ stdin })` posts an `input-request` then blocks with `Atomics.wait` on a `SharedArrayBuffer` until the page writes the typed line into it. Interrupt: `pyodide.setInterruptBuffer(new Uint8Array(sab2))`, Stop writes `2`.
Expected to record: `s02_guess_the_number.py` plays a full game; Stop during `input()` ends it (and how: interrupt, or only `worker.terminate()`); run, stop, run again works.

- [ ] **Step 3: Print flood**

Run `while True: print("hi")`.
Expected to record: does the page stay responsive; does Stop work.

### Task 5: Deploy and test on real devices (question 6)

Needs the teacher: a Cloudflare account and the devices.

- [ ] **Step 1: Deploy**

Add `public/_headers` with the two headers from Task 4 for `/*`. Run `npm run build && npx wrangler pages deploy dist --project-name gm-runtime-spike`.
Expected: a `*.pages.dev` URL; `crossOriginIsolated` is `true` there.

- [ ] **Step 2: Device runs**

On a school laptop (Chrome or Edge), an iPad (Safari), a cheap Android tablet (Chrome) and a phone: with the cache cleared, time first load to "ready" over school wifi; time second load; run s05 with touch buttons, s08, s10 (sound), s13_coin_quest_levels; run s02 in the worker.
Expected to record: a row per device with the timings and pass/fail per check.

### Task 6: Findings and go/no-go

**Files:**
- Create: `C:\Projects\game-makers-course\docs\superpowers\specs\2026-12-04-runtime-spike-findings.md`

- [ ] **Step 1: Write the findings**

Sections: versions; answer to each of the six questions; per-file table from Task 2; device table from Task 5; decisions for Phase 1 (font approach, sound approach, touch-key approach, whether Pyodide can stay self-hosted under COEP, whether the game runner stays on the main thread); go / no-go. If question 1 failed, write the pygbag fallback outline and stop: the spec must be revised before Phase 1.

- [ ] **Step 2: Commit**

```bash
cd /c/Projects/game-makers-course
git add docs/superpowers/specs/2026-12-04-runtime-spike-findings.md
git commit -m "Add runtime spike findings for the Game Makers website"
```

- [ ] **Step 3: Update the Phase 1 plan**

Where the findings pick a different approach than `docs/superpowers/plans/2026-12-04-web-phase1-playground.md` assumes (Tasks 4, 5, 6, 7 and 11 name these), edit those tasks and commit with message `Update Phase 1 plan from spike findings`.
