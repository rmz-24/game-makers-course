# Game Makers Online, Phase 1: Playground and Site Shell Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship the Game Makers website's Phase 1: home with course map, a Playground that runs every course file in the browser on computer, tablet and phone, starter mode, the error helper, local save with export/import, cheat sheets, glossary, deployed on Hostinger at `https://pygame-with-ramzi.com`.

**Architecture:** Static Astro site in a new `game-makers-web` repo with the course repo as a git submodule at `course/`. A build script turns course files into JSON and static files. Python runs in the browser with self-hosted Pyodide: pygame programs on the main thread drawing into a `<canvas>` after a line-preserving loop transform, text programs in a Web Worker with `SharedArrayBuffer` stdin. The Playground is a React island; everything else is plain Astro pages.

**Tech Stack:** Astro (static), React, TypeScript, CodeMirror 6 (`codemirror`, `@codemirror/lang-python`, `@codemirror/autocomplete`), Pyodide + `pygame-ce`, `idb-keyval`, `fflate`, `lz-string`, `marked`, Fontsource, Vitest (+ `fake-indexeddb`), Playwright (+ `@axe-core/playwright`), `@astrojs/sitemap`, GitHub Actions, Hostinger shared hosting (Apache, Git auto-deploy).

**Spec:** `docs/superpowers/specs/2026-12-04-game-makers-web-design.md` (sections 1-5, 7-10; lessons, break-it, arcade, teacher mode and PWA are later phases)

**Before starting:** Phase 0 findings (`docs/superpowers/specs/2026-12-04-runtime-spike-findings.md`) must say "go". Where they chose a different approach, Tasks 4, 5, 6, 7 and 11 have already been edited to match.

## Global Constraints

- Repo: `game-makers-web`, private, on GitHub under the same owner as `game-makers-course` (`rmz-24`). Course submodule at `course/`, URL `https://github.com/rmz-24/game-makers-course.git`. The course repo is never modified by this plan.
- Git: commits authored by Ramzi only. Never add `Co-Authored-By`, "Generated with Claude Code", or any mention of Claude in commits, PRs or tags. The new repo's `CLAUDE.md` repeats this rule.
- The new repo has a normal `.gitignore` (`node_modules/`, `dist/`, `.astro/`, `src/generated/`, `public/course/`, `public/pdf/`, `public/pyodide/`, `test-results/`, `playwright-report/`).
- Static output only. No server code, no accounts, no analytics, no third-party requests at runtime (fonts and Pyodide are self-hosted; this also keeps `Cross-Origin-Embedder-Policy: require-corp` working).
- Headers on every path: `Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Embedder-Policy: require-corp`, `Cross-Origin-Resource-Policy: same-origin`. On Hostinger they come from `public/.htaccess` (Apache `mod_headers`, `Header always set`); the Phase 0 spike confirmed the Hostinger CDN passes them through and `crossOriginIsolated` is `true`.
- Hosting: Hostinger shared hosting, website `pygame-with-ramzi.com` (SSL, Force HTTPS and the Hostinger CDN are already on). CI builds the site and force-pushes `dist/` as a single commit to the `deploy` branch of `game-makers-web`; Hostinger's Git auto-deploy copies that branch into `public_html`. No Hostinger credentials are stored in GitHub. The Phase 0 spike currently occupies this website: it is replaced in Task 13, after the spike's device checks are done.
- Python loading: the home page and other content pages never load Pyodide. The Playground loads the game runtime on the first Run of a game file, not on page open (in Phase 0, loading at page open cost 7-12 s of Total Blocking Time in PageSpeed). The text-program worker may start loading in the background as soon as the Playground opens, because it does not block the page.
- Design tokens (CSS custom properties in `src/styles/tokens.css`): `--bg #0B0B26`, `--surface #14143A`, `--surface-2 #1D1D4D`, `--line #2E2E66`, `--text #F2F3FF`, `--muted #A9AED6`, `--accent #00FF64`, `--coin #FFC83D`, `--danger #FF5C7A`, `--info #6CCBFF`.
- Fonts: Bricolage Grotesque (headings), Inter (body), JetBrains Mono (code), Press Start 2P (logo and in-game labels only).
- Text contrast at least 4.5:1, touch targets at least 44 px, sprites `image-rendering: pixelated`, all animation off under `prefers-reduced-motion: reduce`.
- No page scrolls sideways at 390 px width. Playground layout switch at 900 px: three columns at 900 px and wider, tabs below.
- Copy rules: plain English for ages 10-16, short sentences, no emoji in UI, no badges, no XP, no age tracks.
- Answer files are visible, labelled "answer". Starters are labelled "fill in".
- Course files used unchanged. Skipped course code files: `make_assets.py`, `pg_test.py`, `test.py`. Any other `code/*.py` without an `sNN_` prefix fails the build.
- Supported browsers: current Chrome, Edge, Firefox, Safari (desktop and iPadOS/iOS). Anything without WebAssembly or `SharedArrayBuffer` goes to `/unsupported`.

## Review Focus

- Run pressed while a game is already running (or pressed twice fast) must stop the first run before starting the second: never two loops on one canvas. Test in Task 6.
- A program that calls `sys.exit()` or ends after `pygame.quit()` is a normal finish, not a red error. Test in Task 6.
- `while True: print("hi")` in the terminal must not freeze the page, the terminal keeps at most 2000 lines, and Stop works within 1.5 s. Test in Task 7.
- Student files with Windows line endings, tab indentation or accented letters in strings run exactly as typed, with correct line numbers. Test in Task 5.
- The first Run of a game file starts loading Python: the button turns into a disabled `Loading Python N%` and the file runs by itself when loading ends. Pressing Run again while loading does nothing, and nothing else is queued. A load failure shows an error card with a Try again button. Test in Task 11.

---

### Task 1: Create the repo and scaffold the site

**Files:**
- Create: `C:\Projects\game-makers-web\` with `package.json`, `astro.config.mjs`, `tsconfig.json`, `vitest.config.ts`, `playwright.config.ts`, `.gitignore`, `CLAUDE.md`, `README.md`, `public/.htaccess`, `public/robots.txt`, `public/llms.txt`, `src/styles/tokens.css`, `src/styles/global.css`, `src/layouts/Base.astro`, `src/pages/index.astro` (placeholder), `tests/unit/smoke.test.ts`
- Move: `docs/superpowers/specs/2026-12-04-game-makers-web-design.md`, `docs/superpowers/specs/2026-12-04-runtime-spike-findings.md`, and both `docs/superpowers/plans/2026-12-04-web-*.md` from `game-makers-course` into the same paths in `game-makers-web` (copy, then delete from the course repo in one course-repo commit)

**Interfaces:**
- Produces: npm scripts `dev`, `build`, `preview`, `test` (vitest run), `test:e2e` (playwright), `content`, `pyodide`; `predev`/`prebuild` run `content` then `pyodide`. `Base.astro` props `{ title: string; description?: string }`, loads fonts and `global.css`.

- [ ] **Step 1: Create the GitHub repo (confirm with the teacher first: this creates a remote repo)**

Run: `cd /c/Projects && gh repo create rmz-24/game-makers-web --private --clone && cd game-makers-web`
Expected: empty repo cloned at `C:\Projects\game-makers-web`.

- [ ] **Step 2: Scaffold Astro with React and TypeScript strict**

Run: `npm create astro@latest . -- --template minimal --typescript strict --install --no-git` then `npx astro add react --yes`. Run `npx astro add sitemap --yes`. Install: `npm i codemirror @codemirror/lang-python @codemirror/autocomplete @codemirror/view @codemirror/state idb-keyval fflate lz-string marked pyodide @fontsource-variable/bricolage-grotesque @fontsource-variable/inter @fontsource-variable/jetbrains-mono @fontsource/press-start-2p` and `npm i -D vitest fake-indexeddb tsx @playwright/test @axe-core/playwright`. Pin the installed versions exactly in `package.json` (no `^`). The `pyodide` npm version must equal the Pyodide version named in the spike findings.

- [ ] **Step 3: Add the submodule**

Run: `git submodule add https://github.com/rmz-24/game-makers-course.git course`
Expected: `course/game_makers/README.md` exists.

- [ ] **Step 4: Config files**

- `astro.config.mjs`: `site: 'https://pygame-with-ramzi.com'`, `output: 'static'`, `trailingSlash: 'ignore'`, React and sitemap integrations (sitemap filter drops `/test/` and `/unsupported`), `vite.server.headers` and `vite.preview.headers` = the three cross-origin headers.
- `public/.htaccess` (Apache on Hostinger; copied into `dist/` by the build):
  - `<IfModule mod_headers.c>`: `Header always set` for the three cross-origin headers; `Cache-Control "public, max-age=31536000, immutable"` for files under `/_astro/` (hashed names), via `<If "%{REQUEST_URI} =~ m#^/_astro/#">`.
  - `AddType application/wasm .wasm`, `AddType audio/wav .wav`; `<FilesMatch "\.py$"> ForceType text/plain </FilesMatch>` so course files are never run.
  - `Options -Indexes`; `ErrorDocument 404 /404.html`.
  - `mod_rewrite`: `www.pygame-with-ramzi.com` → `https://pygame-with-ramzi.com` (301), then HTTP → HTTPS (301), as in the spike's `.htaccess`.
- `public/robots.txt`: `User-agent: *`, `Allow: /`, `Disallow: /test/`, `Sitemap: https://pygame-with-ramzi.com/sitemap-index.xml`.
- `public/llms.txt`: a short plain-English description of the site (what the course is, the age range, that games run in the browser) and links to `/`, `/playground`, `/cheat-sheets`, `/glossary`, using full `https://pygame-with-ramzi.com/` URLs.
- `Base.astro`: `description` becomes required (every page gets a meta description); emits `<link rel="canonical">` from `Astro.url` and `Astro.site`, and the favicon link.
- `tokens.css`: the tokens from Global Constraints. `global.css`: `body { background: var(--bg); color: var(--text); font-family: 'Inter Variable', system-ui, sans-serif; }`, focus ring `outline: 3px solid var(--info)`, reduced-motion rule.
- `CLAUDE.md`: the git authorship rule, "course content comes from the `course/` submodule; never edit it here", and the update command `git submodule update --remote course`.
- `README.md`: setup (`git clone --recursive`, `npm ci`, `npm run dev`), how to update course content, deploy summary (push to `main` → CI → `deploy` branch → Hostinger).
- `playwright.config.ts`: `webServer` = `npm run build && npx astro preview --port 4321` (the preview server sends the cross-origin headers from `astro.config.mjs`; it does not read `.htaccess`, which the unit test below covers), `baseURL: 'http://localhost:4321'`, projects `chromium` and `webkit`, plus `phone` (`devices['iPhone 13']` on webkit).

- [ ] **Step 5: Failing then passing smoke test**

`tests/unit/smoke.test.ts`: `const h = readFileSync('public/.htaccess','utf8')`; expect it to contain `Header always set Cross-Origin-Opener-Policy "same-origin"`, `Header always set Cross-Origin-Embedder-Policy "require-corp"`, `AddType application/wasm .wasm` and `ErrorDocument 404 /404.html`. Run `npm test` before creating `.htaccess` (FAIL), after (PASS).

- [ ] **Step 6: Build**

Run: `npm run build` (temporarily set `content`/`pyodide` scripts to `echo skip` until Tasks 2 and 4)
Expected: `dist/index.html` exists, exit code 0.

- [ ] **Step 7: Commit both repos**

```bash
git add -A && git commit -m "chore: scaffold Astro site with course submodule"
git push -u origin main
cd /c/Projects/game-makers-course && git rm -r docs/superpowers && git commit -m "Move website spec and plans to game-makers-web"
```

### Task 2: Course content: schedule, files, glossary, starter helpers

**Files:**
- Create: `src/content/types.ts`, `src/content/parse-schedule.ts`, `src/content/course-files.ts`, `src/content/parse-glossary.ts`, `src/playground/starter.ts`, `scripts/build-content.ts`
- Test: `tests/unit/content.test.ts`, `tests/unit/starter.test.ts`

**Interfaces:**
- Produces:
  - `type SessionInfo = { n: number; title: string; endsWith: string; world: 1 | 2 | 3 }` (world: 0-2 → 1, 3-10 → 2, 11-13 → 3)
  - `type CourseFile = { name: string; session: number; kind: 'starter' | 'answer'; source: string }`
  - `type GlossaryEntry = { word: string; sentence: string; session: number }`
  - `type CourseData = { sessions: SessionInfo[]; files: CourseFile[]; glossary: GlossaryEntry[]; cheatSheets: CheatSheet[]; assets: string[] }` (`CheatSheet` from Task 3)
  - `parseSchedule(readme: string): SessionInfo[]`
  - `listCourseFiles(codeDir: string): CourseFile[]` (throws `Error("No session number: <name>")`)
  - `parseGlossary(md: string): GlossaryEntry[]`
  - `findBlanks(text: string): { from: number; to: number }[]`, `countBlanks(text: string): number`, `starterHints(source: string): string[]`
  - `scripts/build-content.ts` writes `src/generated/course.json` (`CourseData`), copies `course/game_makers/code/assets/*` to `public/course/assets/`, and every `.pdf` from `student_cheat_sheets/` plus `EVENTS_Cheat_Sheet.pdf` to `public/pdf/`.

- [ ] **Step 1: Write failing tests against the real course files**

```ts
const readme = readFileSync('course/game_makers/README.md', 'utf8');
test('schedule has sessions 0-13 with clean titles', () => {
  const s = parseSchedule(readme);
  expect(s.map(x => x.n)).toEqual([0,1,2,3,4,5,6,7,8,9,10,11,12,13]);
  expect(s[0]).toEqual({ n: 0, title: 'Setup', endsWith: 'A window that opens', world: 1 });
  expect(s[8].endsWith).toBe('Space Defender v1');          // ** stripped
  expect(s[5].world).toBe(2); expect(s[11].world).toBe(3);
});
test('course files', () => {
  const f = listCourseFiles('course/game_makers/code');
  expect(f.find(x => x.name === 's05_move_the_ship_starter.py')).toMatchObject({ session: 5, kind: 'starter' });
  expect(f.find(x => x.name === 's13_coin_quest_levels.py')).toMatchObject({ session: 13, kind: 'answer' });
  expect(f.some(x => x.name === 'make_assets.py')).toBe(false);
});
test('unknown file without session fails', () => { /* temp dir with foo.py */ expect(() => listCourseFiles(tmp)).toThrow('No session number: foo.py'); });
test('glossary', () => {
  const g = parseGlossary(readFileSync('course/game_makers/GLOSSARY.md', 'utf8'));
  expect(g[0]).toEqual({ word: 'program', sentence: 'A list of instructions the computer follows exactly.', session: 1 });
  expect(g.find(e => e.word === 'integer (int)')?.session).toBe(2);   // ** and backticks stripped
});
```
`tests/unit/starter.test.ts`:
```ts
const s05 = readFileSync('course/game_makers/code/s05_move_the_ship_starter.py', 'utf8');
test('blanks ignore comment lines', () => { expect(countBlanks(s05)).toBe(4); });
test('blank inside K_____ found', () => { expect(findBlanks('if keys[pygame.K_____]:')).toEqual([{ from: 16, to: 20 }]); });
test('hints from header', () => { expect(starterHints(s05)).toEqual([
  'Blank group 1: Left means x gets SMALLER. Which key? Which sign?',
  'Blank group 2: Right means x gets BIGGER.' ]); });
```

- [ ] **Step 2: Run, expect FAIL** — `npm test` (modules missing).

- [ ] **Step 3: Implement**

- `parseSchedule`: find the table whose header starts `| # | Session |`; columns 0 (n), 1 (title, drop a trailing `(…)`), 3 (ends with, strip `**`).
- `listCourseFiles`: `/^s(\d{2})_.+\.py$/`; `kind` from `_starter.py` suffix.
- `parseGlossary`: rows of the `| Word | One sentence | Session |` table; strip `**` and backticks.
- `findBlanks`: runs of 4+ underscores (`/_{4,}/g`) on lines whose first non-space character is not `#`. A run of 5+ attached to `K_` (as in `K_____`) counts the last 4 as the blank. Offsets are into the whole text.
- `starterHints`: lines in the first `# ====` header block matching `/^#\s+(Blank group \d+: .+)$/`.

- [ ] **Step 4: Run, expect PASS** — `npm test`

- [ ] **Step 5: Wire the build script**

Set `"content": "tsx scripts/build-content.ts"`. Run `npm run content`.
Expected: `src/generated/course.json` exists; `public/course/assets/ship_0.png` exists; `public/pdf/Cheat_Sheet_3_Move_and_Shoot.pdf` exists.

- [ ] **Step 6: Commit** — `git add -A && git commit -m "feat: build course data from submodule"`

### Task 3: Cheat sheet parser

**Files:**
- Create: `src/content/parse-cheatsheet.ts`; Modify: `scripts/build-content.ts` (add `cheatSheets`)
- Test: `tests/unit/cheatsheet.test.ts`

**Interfaces:**
- Produces:
  - `type CheatCard = { n: string; title: string; html: string; code: string; text: string }`
  - `type CheatSheet = { id: string; title: string; pdf: string; cards: CheatCard[] }` (`id`: `'1'`, `'2'`, `'3'`, `'events'`; `pdf`: `/pdf/<file>.pdf`)
  - `parseCheatSheet(md: string, id: string, pdf: string): CheatSheet`

Decision (small change from spec section 3): a card shows the whole box (text, bullets, inline SVG figure, code), not only the first paragraph, so the web card matches the paper box. `code` is all fenced blocks joined with a blank line (used by Copy and Try it); `text` is the plain text for search.

- [ ] **Step 1: Failing tests on real files**

```ts
const md3 = readFileSync('course/game_makers/student_cheat_sheets/Cheat_Sheet_3_Move_and_Shoot.md', 'utf8');
const sheet = parseCheatSheet(md3, '3', '/pdf/Cheat_Sheet_3_Move_and_Shoot.pdf');
test('title', () => expect(sheet.title).toBe('My Python Cheat Sheet 3: Sessions 5-6'));
test('cards numbered in order', () => expect(sheet.cards.map(c => c.n).slice(0, 3)).toEqual(['1', '2', '3']));
test('card 3 code', () => expect(sheet.cards[2].code).toContain('pygame.key.get_pressed()'));
test('svg figure kept', () => expect(sheet.cards[0].html).toContain('<svg'));
test('no name line', () => expect(sheet.cards.some(c => c.html.includes('Name: ____'))).toBe(false));
test('every card has code or text', () => sheet.cards.forEach(c => expect(c.code.length + c.text.length).toBeGreaterThan(0)));
test('all four sheets parse', () => { /* sheets 1, 2, 3 and EVENTS_Cheat_Sheet.md: each has >= 5 cards */ });
```

- [ ] **Step 2: Run, expect FAIL**

- [ ] **Step 3: Implement** — split on lines matching `/^## (\d+)\.\s+(.+)$/` (for `EVENTS_Cheat_Sheet.md`, accept `## ` headings without a number and number them in order); drop the `# ` title line, the `<p class="sub">` line and wrapper `<div class="card" markdown="1">`/`</div>` lines; render each section with `marked`; `text` = rendered HTML with tags stripped. Throw `Error("Empty card: <sheet> <n>")` if a card has neither code nor text.

- [ ] **Step 4: Run, expect PASS**; run `npm run content`, check `cheatSheets` has 4 entries in `course.json`.

- [ ] **Step 5: Commit** — `git commit -am "feat: parse cheat sheets into cards"`

### Task 4: Self-hosted Pyodide and the loader

**Files:**
- Create: `scripts/copy-pyodide.mjs`, `src/runtime/pyodide-loader.ts`
- Test: `tests/unit/copy-pyodide.test.ts`

**Interfaces:**
- Consumes: `CourseData.assets` (Task 2).
- Produces:
  - `type LoadProgress = { stage: 'python' | 'pygame' | 'assets' | 'ready'; percent: number }`
  - `getPyodide(onProgress?: (p: LoadProgress) => void): Promise<PyodideInterface>` (singleton; main thread)
  - After load: cwd `/home/pyodide`; `/home/pyodide/assets/<every asset>`; `/home/pyodide/__gm.py` and `/home/pyodide/gm_transform.py` (sources from Task 5, imported with `?raw`); `pygame-ce` loaded; `pyodide.canvas.setCanvas2D` is NOT called here (the game runner owns the canvas).

- [ ] **Step 1: Failing test**

```ts
test('copy-pyodide puts core files and the pygame-ce wheel in public/pyodide', () => {
  execSync('node scripts/copy-pyodide.mjs');
  for (const f of ['pyodide.mjs', 'pyodide.asm.wasm', 'python_stdlib.zip', 'pyodide-lock.json']) expect(existsSync(`public/pyodide/${f}`)).toBe(true);
  const lock = JSON.parse(readFileSync('public/pyodide/pyodide-lock.json', 'utf8'));
  const wheel = lock.packages['pygame-ce'].file_name;
  expect(existsSync(`public/pyodide/${wheel}`)).toBe(true);
});
```

- [ ] **Step 2: Run, expect FAIL**

- [ ] **Step 3: Implement `copy-pyodide.mjs`** — copy core files from `node_modules/pyodide/`; read the lock; download `pygame-ce` and every package in its `depends` (recursively) from `https://cdn.jsdelivr.net/pyodide/v<version>/full/<file_name>`; verify each file's `sha256` from the lock; skip files already present with the right hash. Exit non-zero on any mismatch.

- [ ] **Step 4: Run, expect PASS**; set `"pyodide": "node scripts/copy-pyodide.mjs"`.

- [ ] **Step 5: Implement `getPyodide`** — on any load failure the returned promise rejects and the singleton is cleared, so a later call retries from scratch. `loadPyodide({ indexURL: '/pyodide/' })` (progress `python` 0-60), `loadPackage('pygame-ce')` (`pygame` 60-85), fetch and write assets (`assets` 85-100, in steps), write the two Python modules, `ready` 100. Font and sound setup as decided in the spike findings goes here. Covered by Task 6's browser tests.

- [ ] **Step 6: Commit** — `git commit -am "feat: self-host Pyodide with pygame-ce and add loader"`

### Task 5: Loop transform and the `__gm` shim (Python)

**Files:**
- Create: `src/runtime/py/gm_transform.py`, `src/runtime/py/gm_shim.py` (installed as `__gm.py`)
- Test: `tests/unit/transform.test.ts` (runs the Python inside Pyodide under Node with the `pyodide` npm package)

**Interfaces:**
- Produces (Python):
  - `gm_transform.prepare(source: str, filename: str) -> tuple[str, list[str]]`: compiles the original first (raises `SyntaxError` with the student's own line text); returns the transformed source and warnings (`'loop_in_function'` when a `.tick(` call is inside a `def`/`async def`/`class` body).
  - `__gm`: `frames: int`, `stop_requested: bool`, `class GMStop(Exception)`, `reset() -> None`, `request_stop() -> None`, `async tick(clock, *args) -> int`, `async go(cond) -> object`. Calls JS hooks from the registered JS module `gm_js`: `gm_js.frame(n: int)`, `gm_js.hint(id: str)`.
- Transform rules (spec section 5): outside any `def`/`class` body, `X.tick(ARGS)` → `(await __gm.tick(X, ARGS))` (`X` any name; no args → `(await __gm.tick(X))`); `while COND:` → `while await __gm.go((COND)):`. Everything else is byte-for-byte unchanged, including line endings, tabs, comments and strings.

- [ ] **Step 1: Failing tests**

```ts
const t = async (src: string) => (await prepare(src, 'f.py'))[0];   // helper calling Python via pyodide
test('tick statement', async () => expect(await t('clock.tick(60)\n')).toBe('(await __gm.tick(clock, 60))\n'));
test('tick in expression', async () => expect(await t('dt = clock.tick(60) / 1000\n')).toBe('dt = (await __gm.tick(clock, 60)) / 1000\n'));
test('while', async () => expect(await t('while running:\n    pass\n')).toBe('while await __gm.go((running)):\n    pass\n'));
test('walrus while', async () => expect(await t('while x := f():\n    pass\n')).toBe('while await __gm.go((x := f())):\n    pass\n'));
test('multi-line condition keeps line count', async () => { const src = 'while (a and\n       b):\n    pass\n'; expect((await t(src)).split('\n').length).toBe(src.split('\n').length); });
test('strings and comments untouched', async () => { const src = 'print("while x: clock.tick(1)")  # clock.tick(60)\n'; expect(await t(src)).toBe(src); });
test('nested while under if is transformed', async () => expect(await t('if a:\n    while b:\n        c.tick(30)\n')).toBe('if a:\n    while await __gm.go((b)):\n        (await __gm.tick(c, 30))\n'));
test('tick inside def: untouched + warning', async () => { const [code, w] = await prepare('def main():\n    while True:\n        clock.tick(60)\n', 'f.py'); expect(code).toBe('def main():\n    while True:\n        clock.tick(60)\n'); expect(w).toEqual(['loop_in_function']); });
test('CRLF, tabs and accents preserved', async () => { const src = 'while ok:\r\n\tprint("Bravo é")\r\n'; expect(await t(src)).toBe('while await __gm.go((ok)):\r\n\tprint("Bravo é")\r\n'); });
test('syntax error uses original text', async () => { await expect(prepare('if x\n    pass\n', 'f.py')).rejects.toThrow(/expected ':'/); });
test('every course file transforms, compiles and keeps line count', async () => {
  for (const f of listCourseFiles('course/game_makers/code').filter(f => f.kind === 'answer')) {
    const [code] = await prepare(f.source, f.name);
    expect(code.split('\n').length).toBe(f.source.split('\n').length);
    await compileTopLevelAwait(code);   // compile(code, f.name, 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
  }
});
test('shim: go() raises GMStop after request_stop()', async () => { /* run: __gm.reset(); __gm.request_stop(); await __gm.go(True) -> GMStop */ });
test('shim: tick increments frames and calls gm_js.frame', async () => { /* fake clock with tick() returning 16; registerJsModule('gm_js', { frame: spy, hint: spy }) */ });
test('shim: no_tick hint after 2 s of go() with frames == 0, sent once', async () => { /* monkeypatch time.perf_counter */ });
```

- [ ] **Step 2: Run, expect FAIL**

- [ ] **Step 3: Implement `gm_transform.py`** (the algorithm the tests do not fully pin):

```
1. compile(source, filename, 'exec')  -> lets SyntaxError propagate unchanged.
2. Tokenize with tokenize.generate_tokens(io.StringIO(source).readline).
3. Walk tokens keeping: indent depth (INDENT/DEDENT), a stack of indent depths where a def/class body started
   (push when NAME 'def' or 'class' starts a logical line; pop when depth drops back to it), and bracket depth.
4. While inside no def/class:
   - NAME 'while' at the start of a logical line -> record span (end of 'while', start of the ':' OP at bracket depth 0).
   - NAME X, OP '.', NAME 'tick', OP '(' -> record span from X start to its matching ')'.
   Inside a def/class: a '.tick(' sequence adds warning 'loop_in_function' (once).
5. Convert (row, col) positions to string offsets using source.splitlines(keepends=True)
   (tokenize columns are character offsets, so accents are safe).
6. Apply replacements from last to first. A tick span inside a while span is skipped (outer while wins).
```
`gm_shim.py`: `go()` yields with `await asyncio.sleep(0)` when more than 0.016 s passed since the last yield (`time.perf_counter`); raises `GMStop` when `stop_requested`; sends `gm_js.hint('no_tick')` once if `frames == 0` and 2 s passed since `reset()`. `tick()` calls `clock.tick(*args)`, increments `frames`, calls `gm_js.frame(frames)`, yields, checks stop, returns the tick result. (Adjust the yield call if the spike findings chose another.)

- [ ] **Step 4: Run, expect PASS**

- [ ] **Step 5: Commit** — `git commit -am "feat: line-preserving loop transform and __gm shim"`

### Task 6: Game runner

**Files:**
- Create: `src/runtime/types.ts`, `src/runtime/pick-runner.ts`, `src/runtime/game-runner.ts`, `src/pages/test/runner.astro`, `src/errors/parse-traceback.ts` (only `cleanTraceback` here; parsing in Task 8)
- Test: `tests/unit/pick-runner.test.ts`, `tests/e2e/game-runner.spec.ts`

**Interfaces:**
- Consumes: `getPyodide` (Task 4), `__gm` and `prepare` (Task 5).
- Produces (`src/runtime/types.ts`):
```ts
export type RunFile = { name: string; source: string };
export type HintId = 'no_tick' | 'loop_in_function' | 'quick_exit' | 'input_in_game';
export type RunEvent =
  | { kind: 'stdout'; text: string } | { kind: 'stderr'; text: string }
  | { kind: 'frame'; count: number } | { kind: 'input-request'; prompt: string }
  | { kind: 'error'; traceback: string } | { kind: 'hint'; id: HintId }
  | { kind: 'exit'; reason: 'finished' | 'stopped' | 'error' };
export type TouchKey = 'left' | 'right' | 'up' | 'down' | 'space' | 'r';
export interface Runner { readonly running: boolean; run(file: RunFile): Promise<void>; stop(): Promise<void>; on(cb: (e: RunEvent) => void): () => void; }
export interface GameRunner extends Runner { pressKey(key: TouchKey, down: boolean): void; }
```
  - `pickRunner(source: string): 'game' | 'terminal'` (`/^\s*(import pygame|from pygame\b)/m` → game)
  - `createGameRunner(canvas: HTMLCanvasElement, py: PyodideInterface): GameRunner`
  - `cleanTraceback(raw: string, filename: string): string` (keeps the `Traceback` header, frames whose file is `"<filename>"`, the SyntaxError detail lines, and the last line; drops Pyodide-internal frames)
  - Test page `/test/runner` (has `<meta name="robots" content="noindex">`) exposes `window.gmTest = { ready: Promise<void>; run(name: string, source: string): Promise<void>; stop(): Promise<void>; events: RunEvent[]; press(key: TouchKey, down: boolean): void }`.

- [ ] **Step 1: Failing unit test** — `pickRunner` for `s05_move_the_ship.py` → `'game'`, `s02_guess_the_number.py` → `'terminal'`, `'# import pygame\nprint(1)'` → `'terminal'`.

- [ ] **Step 2: Failing e2e tests** (`/test/runner`, await `gmTest.ready`):
```ts
test('s05 runs and counts frames', ...)          // run s05 answer; within 3 s an event {kind:'frame', count >= 60}
test('stop ends the run', ...)                   // stop(); last event {kind:'exit', reason:'stopped'} within 500 ms
test('run while running stops the first run', ...) // run s05; run s05 again immediately; events contain exactly one exit 'stopped' before the second run's frames; frame counts restart from 1
test('no-tick loop stays responsive and stops', ...) // the Task 1 spike program; hint 'no_tick' arrives; page evaluate() still answers; stop works
test('sys.exit is a normal finish', ...)         // 'import pygame, sys\npygame.init()\npygame.quit()\nsys.exit()' -> exit 'finished', no 'error' event
test('program with no loop gives quick_exit', ...) // 'import pygame\npygame.init()\nscreen = pygame.display.set_mode((800, 600))' -> hint 'quick_exit', exit 'finished'
test('loop in function is refused', ...)         // hint 'loop_in_function', exit 'error', no frames
test('error traceback is clean', ...)            // 'import pygame\nx = 1\nprint(y)' -> error traceback contains 'File "t.py", line 3' and not '_pyodide'
test('held touch key moves the ship', ...)       // s05: press('right', true); wait 500 ms; read player.x via stdout probe -> greater than start
```
For the last test, append `print("X", player.x)` handling via a test-only copy of s05 that prints `player.x` every 30 frames.

- [ ] **Step 3: Run, expect FAIL**

- [ ] **Step 4: Implement `createGameRunner`**

`run`: if `running`, `await stop()` first. `py.canvas.setCanvas2D(canvas)`; `__gm.reset()`; `prepare(source, name)`; on `'loop_in_function'` emit hint, exit `'error'`, return. Fresh globals dict with `__name__ = '__main__'` and `__gm`. `setStdout`/`setStderr` batched to events; `setStdin` that emits hint `'input_in_game'` and raises `EOFError`. `await py.runPythonAsync(code, { globals, filename: name })`. Outcomes: `GMStop` → `'stopped'`; `SystemExit` → `'finished'`; other `PythonError` → `error` event with `cleanTraceback`, then `'error'`; normal end → `'finished'`, plus hint `'quick_exit'` if `frames === 0`. Always afterwards run `import pygame\npygame.quit()` (errors ignored) and clear the canvas. Register `gm_js` once with `frame` and `hint` forwarding to listeners. `stop`: `__gm.request_stop()`, resolves when the run promise settles. `pressKey`: the approach from the spike findings (default: dispatch `KeyboardEvent` `keydown`/`keyup` with the matching `key`/`code`/`keyCode` on the canvas).

- [ ] **Step 5: Run, expect PASS** — `npm test && npx playwright test tests/e2e/game-runner.spec.ts`

- [ ] **Step 6: Commit** — `git commit -am "feat: game runner with stop, hints and touch keys"`

### Task 7: Terminal runner (Web Worker)

**Files:**
- Create: `src/runtime/terminal-runner.ts`, `src/runtime/terminal-worker.ts`, `src/runtime/stdin-channel.ts`
- Modify: `src/pages/test/runner.astro` (add `gmTest.runText(name, source)`, `gmTest.sendInput(line)`, `gmTest.stopText()`)
- Test: `tests/unit/stdin-channel.test.ts`, `tests/e2e/terminal-runner.spec.ts`

**Interfaces:**
- Consumes: `Runner`, `RunEvent`, `RunFile` (Task 6), `cleanTraceback` (Task 6).
- Produces:
  - `createTerminalRunner(): Runner & { sendInput(line: string): void }`
  - `stdin-channel.ts`: `createChannel(bytes = 65536): { sab: SharedArrayBuffer }`, `writeLine(sab, line: string): void`, `writeStop(sab): void`, `readLineBlocking(sab): string | typeof STOP` (worker side, `Atomics.wait`). Layout: `Int32Array` at 0 = state (0 empty, 1 line ready, 2 stop), at 4 = byte length, bytes from 8 (UTF-8).
  - Worker messages: main → worker `{ type: 'init', stdin: SharedArrayBuffer, interrupt: SharedArrayBuffer }`, `{ type: 'run', file: RunFile }`; worker → main: `RunEvent`.

- [ ] **Step 1: Failing unit test** — `writeLine(sab, 'héllo')` then `readLineBlocking(sab)` (in the same thread, state already 1, so no wait) returns `'héllo'` and resets state to 0; `writeStop` then read returns `STOP`.

- [ ] **Step 2: Failing e2e tests**
```ts
test('password demo', ...)            // run s02_password_demo.py; wait for input-request 'Enter your password: '; sendInput('ramzi'); stdout contains 'Welcome to the system'; exit 'finished'
test('stop during input()', ...)      // run it again; at input-request call stop(); exit 'stopped' within 1.5 s
test('run, stop, run again', ...)     // second run reaches input-request again
test('print flood', ...)              // 'while True:\n    print("hi")'; after 1 s stop(); exit 'stopped' within 1.5 s; total stdout events <= 40 (batched); page responsive
test('error in text program', ...)    // 'print(1/0)' -> error event with 'ZeroDivisionError', exit 'error'
```

- [ ] **Step 3: Run, expect FAIL**

- [ ] **Step 4: Implement**

Worker: `loadPyodide({ indexURL: '/pyodide/' })`; `setStdin({ stdin: () => { post input-request; r = readLineBlocking(); if (r === STOP) throw new Error('gm-stop'); return r } })` (the prompt text is the last unflushed stdout; any error raised after a stop was requested ends the run as exit `'stopped'`, not `'error'`); `setInterruptBuffer(new Uint8Array(interruptSab))`. Stdout: buffer text and post when more than 50 ms passed since the last post or on exit; stop buffering after 1 MB per run and post `'\n[output cut: too much printing]\n'` once. Main side `stop()`: write `2` to the interrupt buffer and `writeStop`; if no `exit` within 1000 ms, `worker.terminate()`, start a new worker, emit exit `'stopped'`. `KeyboardInterrupt` → exit `'stopped'`.

- [ ] **Step 5: Run, expect PASS**

- [ ] **Step 6: Commit** — `git commit -am "feat: terminal runner with blocking input in a worker"`

### Task 8: Error helper

**Files:**
- Create: `src/errors/rules.json`, `src/errors/explain.ts`; Modify: `src/errors/parse-traceback.ts` (add `parseTraceback`)
- Test: `tests/unit/explain.test.ts` (real errors produced by Pyodide under Node)

**Interfaces:**
- Consumes: `countBlanks` (Task 2), `cleanTraceback` (Task 6).
- Produces:
  - `type ParsedError = { type: string; message: string; line: number | null }`
  - `parseTraceback(text: string, filename: string): ParsedError | null` (`type` is the text before the first `: ` of the last line, e.g. `NameError`, `pygame.error`; `line` from the last `File "<filename>", line N`)
  - `type Rule = { id: string; type: string; match?: string; source?: 'has_blanks'; title: string; body: string; cheat?: string }` (`type: '*'` matches any)
  - `type Explanation = { ruleId: string; title: string; body: string; line: number | null; cheat?: string }`
  - `explain(parsed: ParsedError, source: string): Explanation | null` (first matching rule wins; placeholders `{line}`, `{name}` = first quoted name in the message, `{code}` = the student's line trimmed, `{blanks}` = `"1 blank"` / `"N blanks"`)

Rules, in order (ids, from `TROUBLESHOOTING.md` section 2 row numbers; write titles and bodies in the course's voice, one or two short sentences, using the row's "The fix"):

| id | type | match / source |
|---|---|---|
| `starter` | `*` | source `has_blanks`; title `You still have {blanks} to fill` |
| `m1` | `SyntaxError` | `expected ':'` |
| `m2` | `IndentationError` | `expected an indented block` |
| `m3` | `IndentationError` / `TabError` | `unindent does not match\|inconsistent use of tabs` |
| `m4` | `NameError` | `is not defined` |
| `m5` | `SyntaxError` | `unterminated string literal` |
| `m6` | `TypeError` | `can only concatenate str` |
| `m7` | `ValueError` | `invalid literal for int\(\)` |
| `m8` | `TypeError` | `not supported between instances of 'str' and 'int'\|'int' and 'str'` |
| `m9` | `SyntaxError` | `Maybe you meant '=='` |
| `m10` | `FileNotFoundError` | body says course pictures live in `assets/`, e.g. `"assets/hero_0.png"` |
| `m11` | `pygame.error` | `video system not initialized` |
| `m14` | `IndexError` | `list index out of range` |
| `m15` | `ValueError` | `list.remove\(x\): x not in list` |

Rows 12 and 13 are not exceptions: row 12 is the game runner's `quick_exit` hint, row 13 is not detected in Phase 1.

- [ ] **Step 1: Failing tests** — one test per rule: run the snippet in Pyodide (Node), clean and parse the traceback, `explain` it, expect the rule id:
`m1` `'if True\n    pass'` · `m2` `'if True:\npass'` · `m3` `'if True:\n        x = 1\n    y = 2'` · `m4` `'player = 1\nprint(plyer)'` (also expect body contains `plyer` and line 2) · `m5` `'print("hi)'` · `m6` `'"Score: " + 5'` · `m7` `'int("abc")'` · `m8` `'"5" > 3'` · `m9` `'x = 1\nif x = 1:\n    pass'` · `m10` `'open("assets/nope.png")'` · `m11` literal text `'Traceback (most recent call last):\n  File "t.py", line 2, in <module>\npygame.error: video system not initialized'` · `m14` `'[1, 2][5]'` · `m15` `'a = [1]\na.remove(2)'` · `starter` source `'x = ____\n'` (expect title `You still have 1 blank to fill`, wins over `m4`) · unknown `'raise RuntimeError("boom")'` → `null`.

- [ ] **Step 2: Run, expect FAIL**

- [ ] **Step 3: Implement** `parseTraceback`, `explain`, `rules.json`.

- [ ] **Step 4: Run, expect PASS**

- [ ] **Step 5: Commit** — `git commit -am "feat: friendly error explanations from the course's common mistakes"`

### Task 9: Storage and export/import

**Files:**
- Create: `src/storage/db.ts`, `src/storage/names.ts`, `src/storage/zip.ts`
- Test: `tests/unit/storage.test.ts` (with `fake-indexeddb/auto`), `tests/unit/zip.test.ts`

**Interfaces:**
- Produces:
```ts
export type GMFile = { id: string; name: string; source: string; origin?: string; updatedAt: number };
export type SessionProgress = { step: number; done: boolean };
export type Progress = Record<string, SessionProgress>;
export type Settings = { textSize: 's' | 'm' | 'l'; keyBar: boolean; teacherMode: boolean; lastFileId: string | null };
export const DEFAULT_SETTINGS: Settings = { textSize: 'm', keyBar: true, teacherMode: false, lastFileId: null };
export class StorageFullError extends Error {}
storageAvailable(): Promise<boolean>; listFiles(): Promise<GMFile[]>; saveFile(f: GMFile): Promise<void>; deleteFile(id: string): Promise<void>;
getProgress(): Promise<Progress>; setSessionProgress(session: number, patch: Partial<SessionProgress>): Promise<void>;
getSettings(): Promise<Settings>; saveSettings(s: Settings): Promise<void>;
localName(courseFileName: string): string; uniqueName(name: string, taken: string[]): string;
exportZip(files: GMFile[], progress: Progress): Uint8Array; importZip(data: Uint8Array, existing: GMFile[]): { files: GMFile[]; progress: Progress };
```
  `idb-keyval` with one custom store per kind (`gm-files`, `gm-meta`). When `storageAvailable()` is false, every function uses an in-memory `Map` instead.

- [ ] **Step 1: Failing tests**
```ts
test('localName', () => { expect(localName('s05_move_the_ship_starter.py')).toBe('move_the_ship.py'); expect(localName('s13_coin_quest_levels.py')).toBe('coin_quest_levels.py'); });
test('uniqueName', () => expect(uniqueName('move_the_ship.py', ['move_the_ship.py', 'move_the_ship (2).py'])).toBe('move_the_ship (3).py'));
test('save, list, delete round trip', ...);
test('progress patch merges', ...);       // setSessionProgress(5, {step: 3}) then ({done: true}) -> {'5': {step: 3, done: true}}
test('settings default', ...);            // getSettings() on empty store equals DEFAULT_SETTINGS
test('works without indexedDB', ...);     // delete globalThis.indexedDB; storageAvailable() false; save/list still work in memory
test('storage full', ...);                // make the store's set reject with a DOMException named 'QuotaExceededError' -> saveFile rejects with StorageFullError (exported class)
test('zip round trip', ...);              // exportZip -> importZip with no existing: same names and sources; files/*.py and progress.json inside
test('import renames clashes', ...);      // existing move_the_ship.py -> imported one becomes 'move_the_ship (2).py'
```

- [ ] **Step 2: Run, expect FAIL** · **Step 3: Implement** · **Step 4: Run, expect PASS**

- [ ] **Step 5: Commit** — `git commit -am "feat: local storage for files, progress and settings with zip export"`

### Task 10: Code editor

**Files:**
- Create: `src/playground/editor/theme.ts`, `src/playground/editor/blanks.ts`, `src/playground/editor/error-line.ts`, `src/playground/editor/Editor.tsx`
- Test: `tests/unit/editor.test.ts` (vitest `environment: 'jsdom'` for this file)

**Interfaces:**
- Consumes: `findBlanks` (Task 2).
- Produces:
  - `nightArcadeTheme: Extension` (colours from the design canvas: background `#0F0F30`, keywords `#FF8FB1`, numbers `#FFC83D`, builtins/attributes `#6CCBFF`, comments `#8A8FBF`, gutter text `#5D6199`)
  - `blankHighlighter: Extension` (mark decoration class `cm-gm-blank`: yellow dashed outline, `rgba(255,200,61,0.18)` fill)
  - `setErrorLine: StateEffectType<number | null>`, `errorLineField: StateField<number | null>` (line decoration class `cm-gm-error-line`: `rgba(255,92,122,0.10)` background, 3 px left bar `#FF5C7A`; cleared on any document change)
  - `<Editor value onChange errorLine fontSize onView? />` with props `{ value: string; onChange(v: string): void; errorLine: number | null; fontSize: number; onView?(view: EditorView): void }`. Extensions: python, line numbers, history, bracket matching, close brackets, `indentUnit` of 4 spaces, `indentWithTab`, word autocompletion from the document (`completeAnyWord`), the three above.

- [ ] **Step 1: Failing tests**
```ts
test('blank marks', ...)        // EditorState with 'if keys[pygame.K_____]:' + blankHighlighter -> one decoration 16..20
test('error line set', ...)     // dispatch setErrorLine.of(2) -> field value 2
test('error line cleared on edit', ...) // then insert text -> field value null
```

- [ ] **Step 2: Run, expect FAIL** · **Step 3: Implement** · **Step 4: Run, expect PASS**

- [ ] **Step 5: Commit** — `git commit -am "feat: CodeMirror editor with starter blanks and error line"`

### Task 11: Playground UI

**Files:**
- Create: `src/pages/playground.astro`, `src/playground/Playground.tsx`, `src/playground/usePlayground.ts`, `src/playground/FileList.tsx`, `src/playground/TopBar.tsx`, `src/playground/OutputPanel.tsx`, `src/playground/Terminal.tsx`, `src/playground/ErrorCard.tsx`, `src/playground/TouchControls.tsx`, `src/playground/controls.ts`, `src/playground/KeyBar.tsx`, `src/playground/SettingsDialog.tsx`, `src/playground/ConfirmDialog.tsx`, `src/playground/playground.css`
- Test: `tests/unit/controls.test.ts`, `tests/e2e/playground.spec.ts`

**Interfaces:**
- Consumes: everything from Tasks 2-10.
- Produces:
  - `controlsFor(source: string): { key: TouchKey; label: string }[]`: one button per key constant found in the source, order left, right, up, down, space, r (`K_LEFT`/`K_a` → left, etc.); Space labelled `FIRE` if the source contains `laser`, else `JUMP`; `r` labelled `R`.
  - URL parameters: `?file=<course file name>` (opens the student's copy with that `origin`, creating it with `localName`/`uniqueName` if missing), `?session=N` (expands that session in Course files), `?new=<lz-string>` (creates `snippet.py`).
  - Canvas wrapper element has `data-testid="game"` and `data-frames="<count>"`; status text `data-testid="run-status"` shows `Loading Python N%`, `Ready`, `Running`, `Stopped`, `Finished` or `Error`.

Layout and behaviour follow the design canvas (Playground and both phone artboards) and spec section 7:
- 900 px and wider: file list (236 px), editor, output panel (max 560 px). Below 900 px: tabs `Code` and `Output` (the `Lesson` tab arrives in Phase 2), file list in a drawer opened from the top bar.
- Top bar: home link, file name (click to rename), session chip, starter chip `N blanks left` (only for files whose `origin` ends `_starter.py` while blanks remain), Reset (in-page confirm dialog, then source = course original), Run/Stop. Game files: the first Run calls `getPyodide` (never called on page open), the button shows the load percent while disabled, and the file runs when loading ends. Text files: the worker starts loading when the Playground opens (off the main thread); Run is disabled with the load percent until the worker is ready.
- Starter hint bar above the editor: `starterHints(origin source)` one at a time with a "next hint" button.
- File list: My files (new, rename, duplicate, delete with confirm), Course files grouped by session (labels `fill in` / `answer`; `Mark session N done` toggles `setSessionProgress`), Assets thumbnails (tap copies `"assets/<name>"` and shows `Copied`), Export and Import buttons.
- Output panel: tabs `Game window` / `Terminal`; Run picks the runner with `pickRunner`; game runs switch to Game window; errors and text programs switch to Terminal. Terminal keeps the last 2000 lines, has an input line when `input-request` arrives. ErrorCard shows `explain()`; with no match, shows the cleaned traceback and the "How to read a red error" three questions from `TROUBLESHOOTING.md` section 1. Hints show as yellow cards with this copy:
  - `no_tick`: "Your loop never waits. Is `clock.tick(60)` missing?"
  - `quick_exit`: "The window opened and closed at once. Is there a `while running:` loop, and does `running` start as `True`?"
  - `loop_in_function`: "Your game loop is inside a function. Move it to the bottom of the file, outside any def."
  - `input_in_game`: "`input()` only works in text programs, not in a game window."
  - "Go to line N" focuses the editor on that line; `errorLine` is set from `explain().line`.
- Touch controls show under the game when `matchMedia('(pointer: coarse)')` matches or always below 900 px; buttons use `pointerdown`/`pointerup`/`pointercancel`/`pointerleave` → `pressKey`.
- KeyBar (below 900 px, when `settings.keyBar`): `Tab ( ) : = [ ] "` inserting into the editor; `Tab` inserts 4 spaces.
- Game window: under the canvas, "Click the game, then use" plus key caps built from `controlsFor(source)`, and a Full screen button (`requestFullscreen` on the canvas wrapper; where that API is missing, as on iPhone Safari, a fixed full-viewport overlay with a close button).
- Python load failure: in place of the game window, "Python could not load. Check the internet and try again." with a Retry button that calls `getPyodide` again. The editor keeps working.
- Starter error card: "Show a bigger hint" shows the next `starterHints` line.
- Saving: debounce 500 ms on edit, and on Run. `settings.lastFileId` updated when a file opens. Banner when `storageAvailable()` is false: "Your work will not be saved in this window. Use Export before closing." Banner when `saveFile` rejects with `StorageFullError`: "Storage is full. Export your files, then delete old ones."
- Settings dialog: text size (s 13 px, m 15 px, l 18 px editor font), key bar on/off.

- [ ] **Step 1: Failing unit tests for `controlsFor`** — s05 answer → `[{key:'left',label:'←'},{key:'right',label:'→'}]`; s06 answer includes `{key:'space',label:'FIRE'}`; s13 answer includes `{key:'space',label:'JUMP'}` and `{key:'up',label:'↑'}` and `{key:'r',label:'R'}`.

- [ ] **Step 2: Failing e2e tests** (`tests/e2e/playground.spec.ts`)
```ts
test('open a starter from the URL', ...)    // /playground?file=s05_move_the_ship_starter.py -> My files has 'move_the_ship.py'; chip text '4 blanks left'
test('run a starter shows the blanks card', ...) // Run -> Terminal tab; card title 'You still have 4 blanks to fill'
test('run an answer file plays', ...)       // ?file=s05_move_the_ship.py; Run; data-frames > 60 within 5 s; Stop -> run-status 'Stopped'
test('python loads on first run, not on open', ...)   // count requests to /pyodide/**: none after opening /playground?file=s05_move_the_ship.py and waiting 3 s
test('first run waits for python, then runs', ...)    // route /pyodide/** with a 3 s delay; press Run: button disabled, text matches /Loading Python \d+%/; press Run again (no effect); then data-frames > 0 without another press
test('edits survive reload', ...)           // type a comment line; wait 600 ms; reload; text still there
test('text program with input', ...)        // ?file=s02_password_demo.py; Run; type 'ramzi' + Enter in terminal input; terminal shows 'Welcome to the system'
test('error card goes to line', ...)        // new file 'player = 1\nprint(plyer)'; Run; card mentions 'plyer'; click 'Go to line 2'; line 2 has class cm-gm-error-line
test('phone layout', ...)                   // project 'phone': tabs Code/Output visible; ?file=s06_pew_pew.py; Run; FIRE button visible; no horizontal scroll (scrollWidth <= innerWidth)
test('export then import', ...)             // Export downloads a .zip; clear storage; Import it; files back
```

- [ ] **Step 3: Run, expect FAIL**

- [ ] **Step 4: Implement** the components and `usePlayground` (state: files, current file id, settings, progress, runner status, events; actions: open, create, rename, duplicate, remove, reset, run, stop, sendInput, importZip, exportZip).

- [ ] **Step 5: Run, expect PASS** — `npm test && npx playwright test tests/e2e/playground.spec.ts`

- [ ] **Step 6: Commit** — `git commit -am "feat: Playground UI for computer, tablet and phone"`

### Task 12: Site pages

**Files:**
- Create: `src/components/Nav.astro`, `src/components/Footer.astro`, `src/components/CourseMap.tsx` (island: reads progress), `src/components/ContinueCard.tsx` (island), `src/components/MiniGame.astro`, `src/pages/index.astro` (replace placeholder), `src/pages/cheat-sheets.astro`, `src/components/CheatSheets.tsx` (island: tabs, search, Copy, Try it), `src/pages/glossary.astro`, `src/pages/help/errors.astro`, `src/components/ErrorPaste.tsx` (island), `src/pages/unsupported.astro`, `src/pages/404.astro` (plain-English "page not found" with links to Home and Playground; built as `404.html` for `.htaccess`), `src/scripts/support-check.ts`
- Test: `tests/e2e/pages.spec.ts`

**Interfaces:**
- Consumes: `CourseData` (`src/generated/course.json`), `getProgress`/`getSettings`/`listFiles` (Task 9), `parseTraceback`/`explain`/`cleanTraceback` (Tasks 6, 8), `ErrorCard` (Task 11).
- Produces: routes `/`, `/playground`, `/cheat-sheets`, `/glossary`, `/help/errors`, `/unsupported`.

Content follows the Home and Cheat sheets artboards on the design canvas and spec section 7, with these Phase 1 differences: nav items Course map (`/#map`), Playground, Cheat sheets, Help (`/help/errors`); no Arcade item and no arcade section; "Four moves" strip kept but "Watch it move" and "Break it on purpose" cards say "Coming soon" in `--muted`; session cards link to `/playground?session=N`; Continue card links to `/playground?file=...` for `settings.lastFileId`'s origin (or the file itself) and is hidden when there is no last file. Course map states: `done` from progress, `you are here` = lowest session not done, others `next`. `MiniGame.astro` is the CSS-only animated Space Defender from the canvas, using `/course/assets/` sprites. `support-check.ts` runs in `Base.astro` and redirects to `/unsupported` when `WebAssembly` or `crossOriginIsolated` is missing (except on `/unsupported`, `/cheat-sheets`, `/glossary`). Cheat sheet "Try it" opens `/playground?new=` + `compressToEncodedURIComponent(card.code)`. Each card has the anchor id `sheet-<sheet id>-<n>`, and an error rule's `cheat` value is that id (ErrorCard links to `/cheat-sheets#<cheat>`).

- [ ] **Step 1: Failing e2e tests**
```ts
test('home shows 14 sessions in 3 worlds', ...)  // 3 world headings, 14 session cards, card 5 title 'Move the Ship'
test('marking done updates the map', ...)        // set progress {'0': {done: true}} via page.evaluate on idb; reload; session 0 shows 'Done', session 1 shows 'You are here'
test('continue card appears after opening a file', ...)
test('cheat sheet search', ...)                  // /cheat-sheets; type 'get_pressed'; only cards containing it remain; 'Print the PDF' links to /pdf/Cheat_Sheet_3_Move_and_Shoot.pdf on tab 3
test('try it opens snippet', ...)                // click Try it on card 3 of sheet 3 -> playground editor contains 'pygame.key.get_pressed()'
test('glossary lists words', ...)                // 'program' row present
test('error paste page', ...)                    // paste NameError traceback for plyer -> card mentions 'plyer'
test('unsupported redirect', ...)                // addInitScript deleting window.WebAssembly; visit / -> /unsupported
```

- [ ] **Step 2: Run, expect FAIL** · **Step 3: Implement** · **Step 4: Run, expect PASS**

- [ ] **Step 5: Commit** — `git commit -am "feat: home, course map, cheat sheets, glossary and error help pages"`

### Task 13: Course smoke test, layout and accessibility checks, CI and deploy

**Files:**
- Create: `tests/e2e/course-smoke.spec.ts`, `tests/e2e/layout.spec.ts`, `tests/e2e/a11y.spec.ts`, `.github/workflows/ci.yml`

**Interfaces:**
- Consumes: `/test/runner` (`gmTest`), `listCourseFiles`.

- [ ] **Step 1: Write the course smoke test**

For every answer file from `listCourseFiles('course/game_makers/code')` with `pickRunner === 'game'`: `gmTest.run(name, source)`, during the run press `left` 30 frames, `right` 30 frames, tap `space` and `up` once each; wait until a frame event with `count >= 300`; `stop()`; expect no `error` event and last event `exit` `'stopped'`. For every starter: run; expect an `error` event whose `explain()` rule id is `starter`. For the terminal answer files: `s01_info_card.py` exits `'finished'` with stdout containing `Hello, world!`; `s02_password_demo.py` with input `ramzi` prints `Welcome to the system`; `s02_guess_the_number.py` reaches its first `input-request` with prompt `Your guess: `. Projects: chromium and webkit.

- [ ] **Step 2: Run it and fix what fails**

Run: `npx playwright test tests/e2e/course-smoke.spec.ts`
Expected: all pass on chromium and webkit. A failure here is a runtime bug: fix it in the owning task's files with a unit test that reproduces it.

- [ ] **Step 3: Layout and accessibility tests**

`layout.spec.ts`: `/`, `/playground?file=s05_move_the_ship.py`, `/cheat-sheets` at widths 390, 768, 1440: `document.documentElement.scrollWidth <= innerWidth`; Run button and file name visible; at 390 the Code/Output tabs are visible. `a11y.spec.ts`: `new AxeBuilder({ page }).analyze()` on every route has zero violations of impact `serious` or `critical`.
Run: `npx playwright test` — Expected: all pass.

- [ ] **Step 4: CI workflow (`.github/workflows/ci.yml`)**

On push and pull request: checkout with `submodules: recursive` and `token: ${{ secrets.COURSE_REPO_TOKEN }}` (the course repo is private); Node from `.nvmrc` (`24`); `npm ci`; cache `public/pyodide` keyed on the `pyodide` version; `npm test`; `npx playwright install --with-deps chromium webkit`; `npx playwright test`. Job `deploy`, on push to `main` only, `needs` the test job, `permissions: contents: write`: build again (or download the `dist` artifact from the test job), then publish `dist/` as one fresh commit on the `deploy` branch:

```bash
cd dist
git init -q -b deploy
git add -A
git -c user.name="${{ github.actor }}" -c user.email="${{ github.actor_id }}+${{ github.actor }}@users.noreply.github.com" commit -q -m "Build for deploy ${{ github.sha }}"
git push -f "https://x-access-token:${{ github.token }}@github.com/${{ github.repository }}.git" deploy
```

The commit author is the person who pushed to `main` (Ramzi), with GitHub's no-reply address; no bot or tool name appears. Check that `dist/.htaccess` exists before pushing (fail the job if not). Hostinger's auto-deploy webhook then pulls `deploy` into `public_html` within about a minute.

- [ ] **Step 5: Secrets and Hostinger Git deploy (the teacher does this; list exact steps in `README.md`)**

1. GitHub: fine-grained personal access token with read-only Contents access to `game-makers-course` only, saved as `COURSE_REPO_TOKEN` in `game-makers-web` Actions secrets.
2. Before switching the website: the Phase 0 device checks are finished and the findings are written. In hPanel, take a backup of `pygame-with-ramzi.com` (Files → Backups), then remove the spike's Git deployment (Advanced → Git) and empty `public_html`.
3. hPanel → Websites → `pygame-with-ramzi.com` → Advanced → Git: generate the SSH key and add it to `game-makers-web` on GitHub as a read-only deploy key; create the repository link with `git@github.com:rmz-24/game-makers-web.git`, branch `deploy`, directory empty (the document root); turn on Auto Deployment and add the webhook URL hPanel shows to the GitHub repo (Settings → Webhooks, push events). Alternative with the Hostinger connector: `hosting_deploy` with `domain: pygame-with-ramzi.com`, `git: { repository: "rmz-24/game-makers-web", branch: "deploy" }`, `type: "static"`, once GitHub is connected to Hostinger in hPanel.
4. Run the CI deploy job once (push to `main`), then use hPanel's Deploy button if the first pull did not start by itself.

- [ ] **Step 6: Push and verify the deploy**

Run: `git add -A && git commit -m "test: course smoke, layout and a11y checks; CI deploy" && git push`
Expected: the Actions run is green and the `deploy` branch has one new commit; within about a minute `https://pygame-with-ramzi.com` serves the new site; `curl -sI https://pygame-with-ramzi.com/playground/` shows the three cross-origin headers; `https://www.pygame-with-ramzi.com/` and `http://pygame-with-ramzi.com/` redirect (301) to `https://pygame-with-ramzi.com/`; a missing page shows `404.html`; in the browser console `crossOriginIsolated === true`; `/playground?file=s05_move_the_ship.py` runs.

- [ ] **Step 6b: PageSpeed and AI visibility check (the teacher runs PageSpeed in a normal browser)**

The Hostinger CDN can answer headless Chrome with a 403 "Checking your browser" page, so local Lighthouse against the live site is unreliable: run https://pagespeed.web.dev for `/` and `/playground` on mobile and desktop. Targets: home performance at least 90; every page 100 for accessibility, best practices and SEO; Playground LCP under 2.5 s and CLS under 0.1 before Run is pressed. Check that `/robots.txt`, `/llms.txt` and `/sitemap-index.xml` return 200 and that every page has a meta description and a canonical link. Fix anything below target and deploy again.

- [ ] **Step 7: Real-device check (with the teacher)**

On the iPad, the Android tablet, a phone and a school laptop: open the deployed site, run s05 with touch controls, s10, s13_coin_quest_levels and s02_password_demo; export and import a file. Record results in `docs/phase1-device-check.md` and commit (`docs: phase 1 device check`).
