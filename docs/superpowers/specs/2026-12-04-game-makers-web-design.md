# Game Makers Online: design spec

**Date:** 2026-12-04
**Status:** draft, waiting for review
**Visual design:** https://claude.ai/artifact/F2tNsY9o5v4GfWoKSUqsRW (Night Arcade canvas: Home, Playground, Animated lesson, Cheat sheets, two phone screens)
**Lives in:** this file moves to the new `game-makers-web` repo when that repo is created.

## 1. Goal

A website where Game Makers students (ages 10-16) can follow the course and run its code from anywhere: phone, tablet or computer, with nothing to install.

Success means:

- A student opens the site on a school tablet, picks Session 5, and runs `s05_move_the_ship_starter.py` in the browser, unchanged from the desktop file.
- Every answer file and starter in `game_makers/code/` runs in the browser and behaves like the desktop version (same keys, same art, same text).
- A student who gets a red error sees what it means in one plain sentence, with the line highlighted.
- A student on a phone can play their game with on-screen buttons and type code without hunting for `:` and `[`.
- Work survives closing the tab. No accounts, no student data leaves the device.

### What the teacher said vs what is assumed

Said:
- Integrated code space: write code or open course files.
- Output space: the game window, or a terminal for simple programs.
- Simplified, animated lessons and cheat sheets.
- Works on phone, tablet and computer.
- Separate repo (approved).
- The rest is up to the designer.

Assumed (correct me):
- Students use the site in class and at home. The teacher still runs the session; the site does not replace the teacher.
- No logins. Progress and files stay on the device. A student who changes device moves work with export/import.
- Answer files stay visible (they are already in the course), labelled "answer".
- English only for v1.
- One course for everyone: no age tracks, no badges, no XP (from the course's own rules).

## 2. Scope

The full idea is too big for one build, so it ships in phases. Each phase gets its own implementation plan.

| Phase | What ships | Done when |
|---|---|---|
| 0. Runtime spike | Throwaway test page. Answers the open questions in section 6. | Go / no-go written up, approach for each risk chosen |
| 1. Playground + site shell | Home with course map, Playground (desktop + phone), course files, starter mode, error helper, local save, export/import, cheat sheets, deploy | Every `code/*.py` passes the smoke test (section 10) on Chromium and WebKit |
| 2. Animated lessons | Lesson framework and widgets, lessons for Sessions 3-6, predict questions, "break it on purpose" button | Four lessons done end to end, used in one real class |
| 3. The rest | Lessons for Sessions 0-2 and 7-13, arcade share links, teacher/projector mode, offline (PWA) | All 14 sessions have a lesson; site works with wifi off after first visit |

Out of scope (all phases): accounts, cloud save, a class dashboard, grading, chat, badges/XP, age tracks, translations, a backend of any kind.

## 3. Repos and the content pipeline

Two repos:

- **`game-makers-course`** (this repo): stays the single source of truth for sessions, code, assets, cheat sheets and PDFs. Nothing in it changes for the website.
- **`game-makers-web`** (new): the website. It has a normal `.gitignore` (unlike this repo). It includes the course repo as a git submodule at `course/`.

At build time a script reads the submodule and produces site data:

| Source in `course/game_makers/` | Becomes |
|---|---|
| `code/sNN_*.py` | Playground "Course files", grouped by session number from the filename. `*_starter.py` is labelled "fill in", the rest "answer". `make_assets.py`, `pg_test.py`, `test.py` are skipped. |
| `code/assets/*` | Files placed in the Python virtual filesystem at `assets/`, and sprite thumbnails in the Playground |
| `student_cheat_sheets/*.md` | Cheat sheet cards: each `## N. Title` section is one card; fenced code blocks become the code; the first paragraph becomes the one-line explanation |
| `student_cheat_sheets/*.pdf`, `EVENTS_Cheat_Sheet.pdf` | "Print the PDF" downloads |
| `GLOSSARY.md` | Glossary page, and the data for tap-a-word definitions in lessons |
| `README.md` schedule table | Course map: session number, title, "ends with" |

Session files (`sessions/S*.md`) are teacher-facing (minute plans, unplugged activities), so they are not shown to students as-is. Lessons are written separately (section 7).

Updating: edit the course here, then in `game-makers-web` run `git submodule update --remote` and push. The site rebuilds.

The build fails loudly if a parser finds something it does not understand (a cheat sheet section with no code, a code file with no session number), so content drift is caught at build time, not by a student.

## 4. Architecture

- **Framework:** Astro, static output. Content pages (home, map, cheat sheets, glossary, lessons) are plain Astro pages. Interactive parts (Playground, lesson widgets) are React islands.
- **Editor:** CodeMirror 6 with the Python language, a custom Night Arcade theme, and two extensions: starter-blank highlighting and error-line highlighting. Chosen over Monaco because Monaco does not work with phone keyboards.
- **Python:** Pyodide (WebAssembly CPython) with the `pygame-ce` package, self-hosted under `/pyodide/` (only the core files and the packages the course needs), so school firewalls that block CDNs do not break it.
- **Hosting:** Hostinger shared hosting (already paid for), at `https://pygame-with-ramzi.com`. Apache sets the `Cross-Origin-Opener-Policy` / `Cross-Origin-Embedder-Policy` headers through `.htaccess`, which the terminal runner needs (section 5); the Phase 0 spike confirmed they reach the browser through the Hostinger CDN. CI publishes the built site to a `deploy` branch, and Hostinger's Git auto-deploy serves it. (Changed from Cloudflare Pages on 2026-12-04.)
- **Storage:** IndexedDB through `idb-keyval`. Export/import as `.zip` with `fflate`.
- **Styling:** CSS custom properties for the Night Arcade tokens (below), no CSS framework. Motion for lesson animations. At most two or three ReactBits/Eldora effects on the home page.

### Units

Each unit has one job and can be tested alone.

| Unit | Job | Depends on |
|---|---|---|
| `content/` build scripts | Turn the submodule into JSON + static files | course submodule |
| `runtime/terminal-runner` | Run text programs (Sessions 1-2) in a Web Worker: `print`, `input()`, stop | Pyodide |
| `runtime/game-runner` | Run pygame programs drawing into a `<canvas>`: start, stop, key input | Pyodide, `loop-transform` |
| `runtime/loop-transform` | Rewrite source so the browser gets control back each frame, keeping line numbers | nothing (pure function) |
| `runtime/pick-runner` | Decide terminal or game: `import pygame` present means game | nothing |
| `errors/explain` | Turn a traceback + source into a friendly message and a line number | rules JSON |
| `storage/` | Save and load files, progress, settings; export/import zip | IndexedDB |
| `playground/` (React) | Editor, file list, output panel, top bar, phone tabs, touch controls | all of the above |
| `lessons/` (React widgets + MDX) | Lesson player and widgets | Motion, `playground/` for "try it" |

### Design tokens (from the canvas)

| Token | Value | Use |
|---|---|---|
| `--bg` | `#0B0B26` | page ground (close to the course's `SPACE_BLUE`) |
| `--surface` / `--surface-2` | `#14143A` / `#1D1D4D` | cards, panels |
| `--line` | `#2E2E66` | borders |
| `--text` / `--muted` | `#F2F3FF` / `#A9AED6` | text |
| `--accent` | `#00FF64` | primary buttons, done states (the course's `GREEN`) |
| `--coin` | `#FFC83D` | "you are here", starter blanks, hints |
| `--danger` | `#FF5C7A` | errors, Stop |
| `--info` | `#6CCBFF` | lesson highlights |

Fonts: Bricolage Grotesque (headings), Inter (body), JetBrains Mono (code), Press Start 2P (logo and in-game labels only). All text meets 4.5:1 contrast; touch targets are at least 44 px. Sprites use `image-rendering: pixelated`. All animation stops under `prefers-reduced-motion`.

## 5. Running Python in the browser

### Two runners

**Terminal runner** (programs without `import pygame`, Sessions 1-2):
- Pyodide in a Web Worker.
- `input()` blocks the worker on a `SharedArrayBuffer` until the student types in the terminal panel and presses Enter. This needs cross-origin isolation, hence the hosting choice.
- Stop: Pyodide's interrupt buffer raises `KeyboardInterrupt`; if the program does not stop within 1 s, the worker is terminated and a fresh one is started.

**Game runner** (programs with `import pygame`):
- Pyodide on the main thread, drawing into the Playground's `<canvas>` (`pyodide.canvas.setCanvas2D`). The canvas is 800 × 600 internally and scaled with CSS to fit.
- Code runs with `runPythonAsync` after the loop transform below.
- Files: the course `assets/` folder is written into the virtual filesystem next to the student's file, so `os.path.join("assets", "ship_0.png")` works as on the desktop.
- Stop: sets a flag that the transformed loop checks each frame, then calls `pygame.quit()` and clears the canvas.

### The loop transform

Course programs use a `while running:` loop that never gives control back. In a browser that freezes the tab. Checked in the course code: every game file has its loop and its `clock.tick(60)` at the top level of the file (helper functions never contain the loop), and none use `asyncio`.

The transform makes two same-line edits, so traceback line numbers still match what the student sees:

1. `clock.tick(N)` becomes `(await __gm.tick(clock, N))`. `__gm.tick` calls the real `tick` (so `dt` values stay correct), then yields to the browser.
2. Every top-level `while <cond>:` becomes `while await __gm.go(<cond>):`. `__gm.go` returns the condition unchanged, yields if more than 16 ms have passed since the last yield, and raises a stop exception if Stop was pressed. This means a loop with no `tick` (a common student mistake) slows down instead of freezing the tab, and Stop always works.

Implemented with Python's `tokenize` module (run inside Pyodide), not `ast.unparse`, so comments, spacing and line numbers are kept. Only the copy that runs is changed; the student's file is never touched.

Limit: a `while` loop with a `tick` inside a `def` is not transformed. The course never does this. If a student does, the game runner shows: "Your game loop is inside a function. Move it to the bottom of the file, outside any def." (Phase 3 can lift this limit by making such functions async.)

### Things the course uses that need checking in the spike

| Course code | Risk | Plan if it fails |
|---|---|---|
| `pygame.font.SysFont("Arial", 30)` | No system fonts in a browser | Ship one free sans font in the virtual filesystem and point `SysFont` at it |
| `pygame.mixer.Sound(...)` (Session 10, inside `try/except pygame.error`) | Audio may not work, or need a tap first | Course code already survives no sound. Add a "tap to enable sound" button |
| `pygame.key.get_pressed()` with touch buttons | On-screen buttons must reach SDL as key events | Dispatch synthetic `keydown`/`keyup` on the canvas; if SDL ignores them, inject through `__gm.press(key)` into pygame's event queue |
| `pygame.image.load` on PNGs | Needs PNG support in the build | Pre-check in spike |
| Load time on a cheap tablet | Pyodide + pygame-ce is roughly 10-15 MB | Start loading when the Playground opens, show progress, cache it (Phase 3 makes it fully offline) |

## 6. Phase 0 spike: questions to answer

A throwaway page (not kept) that answers, on a real iPad or Android tablet and a Windows laptop:

1. Does `pygame-ce` in Pyodide draw `s05_move_the_ship.py` into a canvas at 60 fps with the loop transform?
2. Do `s08` (fonts), `s09` (images), `s10` (sound) and `s13_coin_quest_levels.py` (biggest file) run and look the same as desktop?
3. Do synthetic key events from on-screen buttons reach `get_pressed()`?
4. Does Stop always work, including on a loop with no `tick`?
5. Does `input()` work in the worker under the COOP/COEP headers on the real host (Hostinger)?
6. How long does first load take on school wifi?

Outcome: a short written go/no-go. If question 1 fails, the fallback is pygbag (it packages pygame programs for the web), and this spec gets revised before Phase 1.

## 7. Screens and features

### Home (canvas: Home)
- Nav: Course, Playground, Cheat sheets, Arcade, Help; "Continue Session N" button.
- Hero with the animated mini Space Defender (CSS only, uses course sprites).
- "Continue where you left off" card from saved progress (hidden on first visit).
- Course map: three worlds (Python warm-up 0-2, Space Defender 3-10, Coin Quest 11-13). Every session is open. States: done, you are here, next. Students mark a session done themselves (Phase 1). From Phase 2, reaching a lesson's last step also marks it done. "Continue" opens the last lesson step, or in Phase 1 the last file edited.
- "Four moves" strip, toolbox (cheat sheets, error helper, glossary), arcade teaser, footer that says work stays on the device.

### Playground (canvas: Playground, Phone game, Phone code)
- **Computer layout (900 px and wider):** files on the left, editor in the middle, output on the right.
- **Phone/tablet portrait (under 900 px):** one panel at a time with tabs Code | Game | Lesson.
- **Files:** "My files" (create, rename, delete, duplicate) and "Course files" by session. Opening a course file makes a copy in My files (named without the `sNN_` prefix and `_starter`, e.g. `move_the_ship.py`), so the original is always available again. Assets shown as thumbnails; tapping one copies its path, e.g. `"assets/ship_0.png"`.
- **Top bar:** file name, session chip, starter-mode chip ("2 blanks left"), Break it on purpose (Phase 2), Reset (back to the course version, with confirm), Share (Phase 3), Run / Stop.
- **Starter mode:** turns on for files copied from `*_starter.py`. Every `____` is highlighted yellow; filled blanks show green until the file runs cleanly. The hint lines from the starter's header comment show above the editor.
- **Output panel:** tabs "Game window" and "Terminal". Game window shows the canvas, the keys to use, and Full screen. Terminal shows `print` output, `input()` prompts, and tracebacks with the error helper card underneath.
- **Phone extras:** on-screen controls (← → and FIRE for Space Defender; ← → and JUMP for Coin Quest, picked from which keys the file uses); a code key bar (`Tab ( ) : = [ ] "`) and word suggestions from names in the file.
- **Settings:** text size, reduced motion (follows the system), editor key bar on/off.

### Error helper (canvas: Playground terminal tab)
- Input: the traceback and the student's source.
- Output: one heading, one or two plain sentences, the line to highlight, and up to two actions (Go to line N, Show a bigger hint, link to a cheat sheet box).
- Rules live in `errors/rules.json`, hand-written from `TROUBLESHOOTING.md` section 2 (the 15 common mistakes) plus a starter rule (`____` still in the file). Each rule: an exception type, an optional message regex, an optional source check, and the text.
- No rule matches: show the plain traceback with a short "How to read a red error" box (from `TROUBLESHOOTING.md` section 1).
- The same helper is reachable from the Toolbox as a page where students paste an error.

### Cheat sheets (canvas: Cheat sheets)
- Tabs for sheets 1-3 and Events, search across all cards, Copy and Try it on each card (Try it opens the snippet as a new Playground file), Print the PDF.

### Animated lessons (canvas: Animated lesson), Phase 2
- One lesson per session, written in MDX in `game-makers-web/lessons/`. Student-facing and short: 5-8 steps, about one screen each.
- Step types: explain (text + animation widget), predict (multiple choice with feedback), try it (opens the Playground at the right file and line), break it, make it yours (the session's star challenges).
- First widgets: `LoopStepper` (EVENTS, UPDATE, DRAW with synced code lines and a moving ship, as on the canvas), `CoordinateGrid` (Session 4), `ListOfLasers` (Session 6), `Collide` (Session 7), `GravityGraph` (Session 11), `LetterMap` (Session 12).
- Code shown in a lesson must appear word for word in the named course file. A build check enforces this, so lessons cannot drift from the course.
- Glossary words are underlined; tapping one shows its sentence from `GLOSSARY.md`.

### Break it on purpose, Phase 2
- Each lesson can name a "break" (from the session's "Break it on purpose" block): a small edit applied to a copy of the student's file. The student predicts, then runs.

### Arcade, Phase 3
- Share makes a link with the code compressed into the URL fragment (`lz-string`). Opening it runs the game read-only with a Remix button that copies it into My files. Only course assets can be used. Links over 8 KB compressed show a warning that some chat apps cut long links.

### Teacher mode, Phase 3
- Toggle in settings: bigger fonts, editor line-by-line reveal for live coding, hides "answer" files from the file list on that device.

## 8. Data stored on the device

```ts
type GMFile    = { id: string; name: string; source: string; origin?: string /* course file it came from */; updatedAt: number };
type Progress  = { [session: string]: { step: number; done: boolean } };
type Settings  = { textSize: 's' | 'm' | 'l'; keyBar: boolean; teacherMode: boolean };
```

- Saved on every edit (debounced 500 ms) and on Run.
- Export: one `.zip` with `files/*.py` and `progress.json`. Import merges, renaming clashes (`move_the_ship (2).py`).
- If storage is unavailable (private browsing, blocked), the site still works and shows a one-line banner: "Your work will not be saved in this window. Use Export before closing."

## 9. Error handling

| Situation | What the student sees |
|---|---|
| Pyodide fails to download | "Python could not load. Check the internet and try again." Retry button. Editor still works. |
| Browser without WebAssembly or too old | Page explaining which browsers work; cheat sheets and lessons still readable |
| Python error | Error helper card, error line highlighted in the editor |
| Loop with no `tick` | Game runs slowly instead of freezing, plus a hint: "Your loop never waits. Is `clock.tick(60)` missing?" |
| Game loop inside a function | Message from section 5 |
| Program waits for `input()` | Blinking cursor in the terminal, prompt shown |
| Storage full | Banner asking to export and delete old files |
| Share link too long | Warning before copying |

## 10. Testing

- **Unit (Vitest):** loop transform (line numbers preserved, `while`/`tick` rewritten, strings and comments untouched), pick-runner, error rules (one test per rule, using the real error text), cheat sheet parser against the real course files, lesson snippet check, storage export/import round trip.
- **Course smoke test (Playwright):** for every `code/*.py` answer file, load it in the Playground, run it for 300 frames with scripted key presses, and fail on any Python exception. Starters must fail with the starter rule and nothing else. Runs on Chromium and WebKit (WebKit stands in for iPad Safari).
- **Layout (Playwright):** Home, Playground and a lesson at 390 px, 768 px and 1440 px wide: no horizontal page scroll, all controls reachable.
- **Accessibility:** axe checks on every page in CI.
- **Real devices before each phase ships:** one iPad, one cheap Android tablet, one phone, one school laptop.
- CI runs unit and smoke tests on every push to `game-makers-web`, and on submodule bumps, so a course change that breaks the browser version is caught before deploy.

## 11. Open questions

1. Should answer files be visible to students by default? (This spec assumes yes, labelled "answer"; teacher mode hides them per device.)
2. ~~Is a short custom domain wanted?~~ Decided 2026-12-04: `pygame-with-ramzi.com` (Hostinger free domain).
3. Any school device or browser restrictions known in advance (blocked sites, managed Chromebooks, old iPads)?
