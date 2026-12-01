# Rebind — project instructions

Accessible PDF **remediation** for catastrophically bad library scans. Public repo:
`tfscharff/rebind` (MIT). Primary users are interlibrary-loan and accessibility staff at academic
libraries; a second use is very long documents (a 300-page course catalog).

## The thesis — do not lose this

**Rebind remediates the source PDF in place. It preserves the original page exactly and adds only
the accessibility it is missing.** (This reversed an original "reconstruct from scratch" thesis
Thomas rejected 2026-07-30: reconstruction reflowed a centered scanned title page into a
left-justified wall of text — it can never look like the original.)

Goal, in Thomas's words: *create a WCAG 2.1 AA accessible PDF from any uploaded PDF as quickly and
accurately as possible, looking as close to the original as possible, intervening only where
necessary.* No JSON is exposed to the user; the app fixes what it can and, for the one thing a
machine can't decide — figure descriptions — lets the user type them in-app, never a passive
homework list.

## Architecture (all live code)

Entry points: `cli.py` (`rebind convert`) and `app.py` (`rebind serve` / the frozen exe's local
browser app). Both drive **`remediate.remediate()`**, the whole pipeline:

- `extract.py` — pdfminer.six pulls born-digital text lines + image boxes per page.
- `ocr.py` — pages with no text layer are rasterized (pypdfium2) and recognized as they are
  (RapidOCR / onnxruntime, CPU, models bundled), each line with its confidence. A line the
  recogniser is unsure of is dropped by it, not replaced: there is no placeholder. Pages are not deskewed or
  denoised first (a `restoration` module that did was never wired in, and is gone).
- `profile.py` — document-global typographic profile (born-digital heading sizes).
- `layout.py` — recursive XY-cut for reading order; `detect_table_lines` flags grid regions.
- `layout_model.py` — PP-DocLayoutV3 (via rapid-layout, onnxruntime) boxes each page's regions;
  `hints_for` turns them into hints that override the geometric rules where the model boxed a line:
  paragraphs = text blocks, tables = table regions, table titles = captions, confident
  header/footer/folio = artifacts. Groups lines only, never supplies text. No model file → `None`
  → geometric rules exactly as before. Regions cached per (file, mtime, page).
- `formula_reader.py` — LaTeX-OCR (pix2tex ONNX, inference adapted from RapidLaTeXOCR with a
  greedy decoder) reads a `/Formula`'s picture into LaTeX; `speak` puts LaTeX into words. Only a
  *draft* in the editor (`alt_guess`), never written to the PDF unless the person accepts it.
- `music.py` — finds printed music by its staves (strip-by-strip line detection, chained across
  the page; deskews, tolerates warped/faded scans), groups staves into examples, and drafts a
  description of their layout and clefs (`alt_guess` only). Pure OpenCV geometry, no model. Key,
  time and bar counts were tried and dropped as unreliable on real scans.
- `pagecache.py` — `PageCache`/`file_key`: per-page results (OCR lines, layout regions, music,
  formula drafts, editor page pictures) remembered while the source file is unchanged, so the
  rebuild that follows every saved edit only pays for what the edit changed. New per-page work
  should cache through it.
- `weights.py` — registry of the model files not in git (layout + equation reader), with pinned
  SHA-256s; `ensure_weights` fetches missing ones into `models/` from a clone (never when frozen).
- `remediate.py` — runs the pipeline: keeps each page's pixels/vector untouched, lays an
  *invisible* (render mode 3) tagged text layer over it, and builds the PDF/UA structure tree. Each
  stage is its own module: `headings` (H1–H6), `figures` (pictures and the text that belongs to
  them; `find_figures`/`describe_figures`), `captions`, `plan` (paragraphs, lists, tables, the
  person's frames), `tables`, `edits` (the person's corrections, the editor's records), `overlay`
  (the invisible text layer, page rebuilds), `structure` (`StructTree`, the outline), `document`
  (scripts, legacy destinations, XMP), `geometry` (box helpers). The tests import helpers from the
  module that defines them.
- Superscripts/subscripts: `TextLine.scripts` (`extract.Script`, character range + baseline shift).
  Born-digital from each character's text matrix (`extract._scripts`, `_join_split_lines`); scans
  from glyph shapes (`ocr._inline_scripts`), plus `ocr._read_missed` (re-reads ink bands the text
  finder dropped) and `ocr._join_rows`. Drawn piece by piece (`overlay._pieces`), one MCID each,
  and tagged as `/Span` with `/A << /O /Layout /BaselineShift n >>` (`structure._page_structure`).
  Any code that rebuilds a line's text must move its scripts (`Script.moved`).
- `existing.py` — what an uploaded PDF already says. `existing_descriptions` reads `/Alt` on
  `/Figure` and `/Formula` from the source's tags and places them by the marked content they draw;
  `adopt_described_figures` matches them to the pictures found (a person's typed text beats them,
  and they beat a caption). `original_of` takes Rebind's own layer back off a file Rebind wrote, so
  re-uploading a result does not double every word; the copy lives in the temp dir under a name
  from the file's identity, so rebuilds keep their page caches. Rebind's output carries the
  person's corrections in `/Root /PieceInfo /Rebind` (`save_corrections`, read back by
  `saved_corrections` in `remediate` when no edits are passed and in the app at upload), and a page
  redrawn from a picture keeps its own drawing in its `/PieceInfo /Rebind` (`keep_original_drawing`),
  which `original_of` puts back.
- `glyphs.py` — fonts that misreport their own glyphs (a journal's plus sign labelled "þ", its
  Greek labelled as Latin letters). Every glyph a simple embedded font draws is rendered and
  compared with the character it claims, drawn in bundled DejaVu (`data/fonts/`); a font whose
  glyphs mostly do not look like their claims is lying (a lowercase claim drawn as its small
  capital is honest: `_small_cap_score`, for small-caps fonts). In a lying font a glyph keeps an honest
  claim, takes a character only on an unmistakable match (`IDENTIFIED`, `IDENTIFIED_MARGIN`), and
  is otherwise U+FFFD -- never a guess (arrows were not separable from their reverses). Applied in
  `extract._raw_line`; `repair_fonts` writes the same answers into the font's ToUnicode so the page
  stays vector. The checklist's "Unreadable symbols" lists the pages with U+FFFD in them.
- A picture's frame is its box (`remediate._framed_pictures`), not a claim on lines; `after` can name
  a picture, resolved to the element the picture is read after (`_read_after_pictures`).
- `turn.py` — `upright` reads every page that is sideways (`Page.turn`, most of its characters
  turned), has its own `/Rotate`, or whose shown box is not at the origin (JSTOR: media box from
  y=-8) from a temp copy with that page turned upright and moved to the origin; `restore_turns`
  gives the output page the `/Rotate` that shows it as it was. Everything downstream, the editor
  included, works in the upright frame. Existing descriptions' boxes are moved with `move_box`.
- `validate.py` — runs veraPDF and parses its report. `ui.py` — the inline browser app.

Per page: a born-digital page is kept **verbatim** (crisp vector). It is rebuilt from a 300-DPI
render only if it has tagged content (a BDC with an MCID: tagged content cannot nest inside an
`/Artifact`), glyphs with no real Unicode value (`(cid:N)` or private-use, failing 8.4.5.8/8.4.3
even in an artifact), or a font not embedded (8.4.5.5.1), since no wrapper hides those from veraPDF. Every case validates as **PDF/UA-2** (ISO 14289-2,
veraPDF `-f ua2`, 0 failures) — there is a compliance test. See ADR 0006 for the migration from
PDF/UA-1: the PDF 2.0 Standard Structure Namespace retains all the tag names below unchanged (no
HTML5 lowercase rename needed); only the root `Document` element needs an explicit `/NS`, plus a
PDF 2.0 header and updated XMP (`pdfuaid:part=2`).

**What the tag tree contains** (built by `headings`, `plan`, `tables`, `figures`, `structure`):
- Headings `/H1`–`/H6`, level-normalized (no skips — PDF/UA 7.4.2, in `_structure_roles`).
  Born-digital: from font size. **Scans/OCR: recovered geometrically** — `headings._ocr_heading_sizes`
  promotes a line only when it is markedly taller than the body median AND set apart by whitespace
  AND not filling the column (levels from doc-global size tiers). Conservative: a missed heading
  stays a paragraph; a body-only scan invents none.
- Paragraphs `/P`; lists `/L`→`/LI`→`/LBody` (with a bare-marker-merge for renderers that box the
  bullet separately).
- Tables: fully tagged `/Table`→`/TR`→`/TD` (`_tagged_table`) — a regular grid, top row as `/TH`
  header cells scoped to their column, empty cells filling gaps. A sparse row (subtotal / empty
  cell) is kept, not dropped (`MAX_INTERNAL_TABLE_GAP`).
- Figures `/Figure` with `/Alt`. Decorative artifacts by default (compliant); the app shows each
  with a thumbnail and the user's typed description promotes it (sent with every other
  correction, `POST /jobs/{id}/edits`).

## Invariants — reject changes that violate these

1. **Never fabricate.** Every text node traces to recognizer output with a confidence score. Below
   threshold it is left out, never replaced with a plausible guess. (A placeholder marking where
   it was is the stated intent but is not implemented.) Structural inference (heading/list/table) is conservative for the same
   reason — when in doubt, a paragraph.
2. **Everything has provenance.** Every node knows its source page and bounding box.
3. **Deterministic — scoped to the document model.** PDF bytes are NOT reproducible (ADR 0003).
   Never write byte-comparison tests against PDFs.
4. **No API key, no GPU, no network at runtime.** Libraries that need this tool cannot obtain API
   keys and do not know what one is. A hard product constraint, not a preference.
5. **No arbitrary limits** on structure elements, pages, or document size.
6. **Every dependency must be bundle-able on Windows.** A library needing a user-performed
   system-wide native install is disqualified regardless of merit.

## Environment

- **Python 3.12 via uv** — the machine's system Python is 3.14, which lacks wheels for parts of the
  CV/ML stack. Always `uv run ...`, never bare `python` or `pytest`.
- **veraPDF 1.30.2** at `C:\veraPDF\verapdf.bat` (needs Java; Java 23 is installed).
- **Inno Setup 6** at `%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe` (per-user, no admin; not on
  `PATH` — invoke by full path).
- **WeasyPrint is a dev/test-only dependency** (it renders the synthetic born-digital PDFs the test
  fixtures need). It is NOT a runtime dependency and is excluded from the frozen bundle — Rebind
  never renders HTML. Do not reintroduce it into `remediate`/`app`/`cli`.

## Commands

```bash
uv run pytest              # default suite (~4 min); the layout model is off except in tests marked layout_model
uv run pytest -m packaging # opt-in: rebuilds the frozen bundle and OCRs through the .exe (~1 min)
uv run ruff check .
```

Build the bundle and the installer, in one step:
```bash
uv run python scripts/build_installer.py   # -> packaging/dist/rebind/, packaging/Output/rebind-setup.exe
```
Thomas installs and tests builds himself; **don't run the installer.**
Never run PyInstaller and ISCC by hand: PyInstaller writes to `dist` under the folder it is run
from, ISCC reads `packaging/dist`, and 1.13.0 was nearly shipped from a 1.7.0 bundle that way. The
script names one folder to both and refuses a bundle its own run did not write.
If Windows keeps a handle on `packaging/dist/rebind` (search indexer/Defender, minutes at a time),
don't wait: pass `--alt` to build in `packaging/dist_alt` instead.

## Workflow

- **Always edit the local clone, commit, and push.** Never write to GitHub through `gh api`
  contents — it leaves the working copy behind and Thomas will not remember to pull.
- Commit and push after every change. Concise, imperative messages. Version with SemVer 2.0.0 and a
  `vX.Y.Z` tag per release (single source of truth is `rebind.__version__`; `CHANGELOG.md` gets an
  entry per release).
- `samples/` is gitignored and must stay that way — copyrighted third-party scans in a public repo.
  Same for `*.pdf` and `.superpowers/`.
- User docs: `README.md`, `docs/how-it-works.md`, `docs/editor.md`. Decisions: `docs/decisions/`.
  `docs/history/` is the original design notes, kept as a record, not current.

## Gotchas (still live)

- **The models are not in git** (layout 130 MB, equation reader 179 MB; GitHub's limit is 100 MB).
  `weights.ensure_weights` downloads them into `models/` with SHA-256 checks on first use from a
  clone -- called by the `rebind` CLI, the PyInstaller spec and the model-marked tests; never in
  the frozen app. Tests run with both models off (`REBIND_LAYOUT_MODEL`/`REBIND_FORMULA_READER`)
  unless marked `layout_model` / `formula_reader`.
- **The RapidLaTeXOCR package is not a dependency on purpose**: it pins numpy<2 (rapid-layout
  needs >=2), samples tokens randomly (breaks determinism) and pulls in LGPL chardet. Its ~150
  lines of inference are adapted in `formula_reader.py` instead.
- **The layout model calls real big headings "text" at ~0.6 on sparse synthetic pages** — which
  is why a heading is demoted only when it sits in a multi-line text block, and furniture needs
  score ≥ 0.7.

- **`sys.stdout` is `None` in the `console=False` frozen build** on every real launch (double-click,
  Start menu) — no inherited handle. Anything touching `sys.stdout` at import/config time crashes
  before the server starts; uvicorn's formatters do via `use_colors=None`, so `app.main` pins
  `use_colors=False`. **Never launch the frozen exe in a test with `stdout=subprocess.PIPE`** — a
  pipe is a valid handle, so the bug hides. Use `DETACHED_PROCESS` and read `rebind.log`.
- **Lazy imports inside `app.py` routes must be absolute** (`from rebind.ui import ...`), never
  relative — `app.py` is PyInstaller's `__main__`, so a relative import raises "attempted relative
  import with no known parent package" only in the frozen build (unfrozen tests pass).
- **veraPDF exits non-zero for legitimately non-compliant documents.** Never treat returncode alone
  as failure — check `jobEndStatus`. `rebind.validate` raises only for genuine tool failures.
- **PDF/UA table scope goes on `/TH` as `/A << /O /Table /Scope /Column >>`.** Rebind builds the
  struct tree itself, so it uses `/Scope` directly (unlike a WeasyPrint-rendered table, which would
  use `/Headers`+`/ID`).
- **cv2 (OpenCV) is a hard dependency of RapidOCR**, and of the picture search and music finder — it cannot be removed.
  The bundle drops only OpenCV's FFmpeg videoio DLL (video decode is never used).
- **App icon:** Pillow's ICO writer ignores `append_images` — save from the 256px master with
  `sizes=[...]` (`packaging/make_icon.py`) or you get a 16px-only icon. Installer is unsigned by
  decision, so SmartScreen warns on first run (accepted).
- **The PDF/UA-2 SSN namespace URI is `http://iso.org/pdf2/ssn`** (with the "2") — a plausible
  wrong value (`http://iso.org/pdf/ssn`, no "2") produces an error message that ambiguously echoes
  back whatever you set, easy to misread as confirmation. Get this wrong and every structure
  element silently fails clause 8.2.5.2. See ADR 0006.
- **The invisible overlay font is `overlay.OverlayFont`**: Type0, Identity-H, two bytes per
  character, a ToUnicode map written once the document is drawn (`finish`), and no font program
  (rendering mode 3 is exempt from embedding). It replaced Helvetica/WinAnsi, which turned every
  Greek letter, arrow and minus sign into `?`. C0 control characters become spaces and ligatures are
  spelled out (`_overlay_text`): a control character maps to nothing a checker accepts.
- **A source PDF's own internal navigation (outline, Link annotations with a GoTo/Dest) fails
  PDF/UA-2 clause 8.8** unless it uses structure destinations, which nothing before PDF 2.0 could
  produce. `document._strip_legacy_destinations` drops it rather than ship a false PDF/UA-2
  claim; the outline is rebuilt from Rebind's own headings (`structure._build_outline`), internal
  links are not (see ADR 0006).
- **A source PDF's own XMP can carry a stray, non-namespaced element** (seen in real Elsevier
  output — a DRM/fingerprint artifact) that breaks veraPDF's metadata parser badly enough to hide
  Rebind's own `dc:title`/`pdfuaid:*` too. `_set_metadata` strips any top-level XMP key without a
  namespace before adding its own.
- **Third-party notices are generated** (`scripts/license_inventory.py`): every license file each
  bundled wheel ships, plus `EXTRA_BUNDLED` for packages PyInstaller picks up that are not in the
  dependency closure (list `packaging/dist/rebind/_internal` after a build to find new ones). A
  loose `packaging/licenses/LICENSE-*.txt` must be named in the notice; a test fails otherwise.
- **CI** (`.github/workflows/ci.yml`) runs ruff and the suite on `windows-latest` with veraPDF
  (installed from `.github/verapdf/auto-install.xml`), MSYS2 Pango for WeasyPrint, and DejaVu
  copied into `C:\Windows\Fonts` -- the fixtures are set in DejaVu Serif and line-specific tests
  fail in a substitute font (`scripts/fixture_fonts.py` shows which font is in use).
- **The idle watchdog exits through `create_app(leave=...)`**, `os._exit` by default. A test of
  it passes its own `leave`; patching `os._exit` let the thread outlive the test and end pytest.
- **`ocr.render_page_to_image` keeps the document open only inside `rendering_kept_open()`**
  (`remediate` enters it), per thread. Windows will not delete or replace an open file: call
  `close_rendered()` before unlinking or rewriting a file that has been rendered from.
- **README screenshots** are made by `scripts/screenshots.py` (headless Chrome over the DevTools
  protocol) from `scripts/demo_document.py`'s made-up report, never from a real sample.
- **New samples come with an accessibility-checker report** (Adobe Acrobat's or similar) in
  `samples/reports/`, per the workflow Thomas set — treat the report's failing rules as a checklist
  and re-validate with `-f ua2` after remediating. This is what surfaced the four bugs above.

## Skills

Follow the maintainer's global workflow: brainstorming before creative work,
writing-plans for multi-step tasks, TDD, systematic-debugging before proposing fixes, and
verification-before-completion before claiming anything works.
