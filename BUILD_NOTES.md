# Build notes — *The Denominator: An Audit of the Benchmarks We Judge Models By*

**Author:** Gerald Enrique Nelson Mc Kenzie
**Publisher:** Tico Internet LLC
**Edition:** 2026 First Edition
**Licence:** Apache License 2.0
**DOI:** 10.5281/zenodo.23874214 *(house provisional number — see §7)*
**Repository:** `github.com/lordxmen2k/The-Denominator` *(not yet created — see §7)*
**Currency date of the facts:** 29 November 2026, 13:55 UTC

---

## 1. The deliverable

| | |
|---|---|
| Extent | **196 pages** of text, plus the full-bleed front and back covers (198 leaves) |
| Trim | 6 × 9 in (432 × 648 pt) |
| Words | **45,963** |
| Structure | 27 chapters in 5 parts, plus front and back matter |
| Figures | 9, all original, all computed from the ledger's numbers |
| Tables | 15 (4 `tabularx`, 11 `tabular`), all inside the measure |
| Glossary | 34 terms |
| Index | 24 headwords, 31 marks |
| Outline | 176 entries: 5 parts → 27 chapters → 135 sections, plus the front and back matter |
| Links | 341 clickable annotations (contents, list of figures, list of tables, index, cross-references) |
| Fonts | Outfit Regular/Bold, DejaVu Sans Mono Regular/Bold and FiraMath, all embedded and subset |
| Raster images | 2, both the cover plates; every figure is vector |

## 2. The cover

The style was drawn **at random** from the house pool of fourteen, with
the draw and the seed recorded in `research/cover_draw.json`.

* **First draw:** seed material `The Denominator: An Audit of the Benchmarks We Judge Models By | Tico Internet LLC | 2026-11-29`
* **Seed:** `7380806528226667`
* **Method:** `int.from_bytes(sha256(seed_material)[:8], 'big') % 2**55`, then `random.Random(seed).randrange` on a shrinking list, fourteen draws
* **Drawn:** **vaporwave**
* **Verdict:** clashed badly with the subject. Redrawn once, under the house rule.
* **Redraw:** seed material suffixed `| redraw 1, the first draw clashed`
* **Seed:** `24325852181630573`
* **Drawn:** **cyberpunk neon** — **accepted**

Both draws are recorded, the rejected one included. The cover is a
neon-on-black instrument panel: the front plate is the 500-instance
decomposition, 285 shared successes, 51 shared failures and 164 that
still discriminate, as 500 squares in a 25 × 20 grid; the back plate is
the effective-size ladder against the 734,000-instance budget.

Both plates are 1800 × 2700 px at 300 DPI, with the typography set in
LaTeX over the plate, so the cover text is vector and identical to the
book's own. The front cover carries the full identity block — title,
subtitle, author, imprint, edition, licence and DOI — and the back cover
carries the title, the subtitle, the blurb and the credits. Neither
carries a watermark, a logo, a badge or any service identifier; all four
corners of both plates were checked.

## 3. What the research changed

The anchor was read in full from the arXiv PDF rather than from its
abstract, and five things changed:

1. **The central quantity is a property of the pair**, not of the
   benchmark. $n_{\mathrm{eff}}(S) = |\{i : 0 < \mathrm{resolved}_S(i) <
   |S|\}|$ is computed against a named comparison set $S$, and the
   health of the instrument moves from 0.94 to 0.07 as $S$ narrows.
2. **The decomposition is the argument.** 285 instances solved by all of
   the top ten, 51 by none, 164 that discriminate; 36 at the top two.
3. **The nesting result is signed and directional.** The excess of
   observed nesting over the score-implied baseline is largest for the
   weakest band and smallest for the strongest, the opposite of what
   specialisation would produce.
4. **The separability result is a count, not a p-value.** Zero of 29
   adjacent pairs separate under the exact McNemar test; 41 of 435
   survive Holm over the whole family.
5. **The instance budget is arithmetic, not a metaphor.** The two-
   proportion formula at a 0.2-point gap, a 75 per cent baseline and
   80 per cent power gives about 734,000 instances, and the book's own
   curve reproduces it.

The provenance came from OpenAI's own three posts, read at openai.com
rather than through coverage of them. That changed the shape of Part IV:
the benchmark's creator auditing its own hard tail is the centrepiece,
not a controversy the book is reporting second-hand.

## 4. The claim, and its limits

**A benchmark's score is a statement about a denominator that shrinks as
the comparison set narrows, and nobody prints the denominator.**

The limits are stated in the text and are not cosmetic:

* **Non-rejection is not equivalence.** The book never says the leading
  models are equal. It says the instrument cannot separate them.
* **Non-significance is not transitive.** If $A$ and $B$ cannot be
  separated, and $B$ and $C$ cannot be separated, nothing follows about
  $A$ and $C$.
* **The finding is about the instrument.** No model's score is reported
  except as an instance in the audit, and no leaderboard is reproduced
  as a ranking.
* **The artefact is pinned.** The snapshot is dated 30 July 2026, the
  analysis manifest is frozen, and every figure computed from it says so
  in its caption.

## 5. Defects found and fixed during the build

Not shipped. Each was found by the build's own verification and fixed at
the root; the full list is in `research/discovery_log.md` §9.

* **Nine mythbox items** in ch12, ch13 and ch16 carried a hand-written
  optional argument to `\item`. Inside a tcolorbox that argument is read
  as a macro argument: the items lost their bullets and their labels
  overhung the left trim by as much as 43 pt, on three pages.
* **The enumeration label in ch03** overhung the left margin by 2.8 pt,
  because the monospace label is 13.25 pt wide and enumitem had computed
  a label width of 10.45 pt.
* **The funnel figure's** five x-axis labels were prose-length and
  collided. The axis now carries the stage names only; the rates are in
  the paragraph immediately above the figure.
* **The nesting figure's** legend sat on top of the amber excess
  annotations, and, when moved above the axes, on top of the figure
  title. It now sits inside the axes, and the annotations carry a
  background.
* **The back cover carried the wrong title** — "THE QUANTUM LEDGER" —
  carried over from the sibling project. It now reads "THE DENOMINATOR".
* **The identity block was stated three times**, in the preamble and in
  each cover, so that the DOI had to be changed in three places. It is
  now in `source/identity.tex`, read by all three.
* **`fig_ranges` was orphaned** — generated but never placed, because the
  placement script had run against a draft of ch13 that did not yet
  carry the anchor. Now placed; the List of Figures carries all nine.
* **Markdown bold written by hand** printed literally in five chapters
  and in the back matter.
* **The build script was the sibling project's**: it wrote the output as
  `The-Quantum-Ledger.pdf` and ran a leftover diagram generator from
  that project. Both corrected, and four orphaned sibling figures were
  removed from this repository.
* **A colophon claim that could not be traced.** The Errata paragraph
  asserted four specific data corrections. The research ledger did not
  support them, so the paragraph was rewritten to state only what is
  verifiable — the provenance of the figures and where the corrections
  are listed.

## 6. Verification

| Check | Result |
|---|---|
| `grep -c '^!' main.log` | **0** |
| `grep -c 'Missing character' main.log` | **0** |
| `grep -c 'Overfull' main.log` | **0** |
| `grep -cE 'Warning' main.log` | **0** |
| Every page rendered and looked at | 198 of 198 |
| `pdftotext -bbox` sweep — text outside the text block | **0** |
| `pdftotext -bbox` sweep — overlapping pairs of words | **0** |
| Stray markup in the extracted text (markdown, HTML, `\item`, `\textbf`, `\begin`, `\n`) | **0** |
| Brace balance in the extracted text | **0** |
| Bookmarks | 176 entries, correctly nested, matching the contents |
| Links | 341 clickable annotations |
| Fonts | 6 faces, all embedded and subset |
| Images | 2 rasters, both 300 DPI cover plates |

The sweep is `build/geometry_sweep.py`, committed with the book. It
compares every pair of words on every page, not only those sharing a
baseline, so two labels set a point apart vertically are caught too.
Three classes of thing are excluded by design: the folios, which sit in
the footer; the cover typography, which is outside the text block; and
the raised opener titles, which sit up to 10.5 pt above the nominal top
margin.

## 7. Claims flagged as uncertain, and items for the owner

**Flagged in the text as uncertain, disputed or extrapolative:**

* Every instance budget beyond the published 734,000 figure, which is a
  calculation from the standard two-proportion formula and is stated as
  one.
* The interaction effects, which are observational associations on a
  sparse core with team effort and co-optimisation confounded. The
  book says they are not causal.
* The additive fit's $R^2 = 0.989$, which is the fit of a two-way model
  on twenty occupied cells and not a fraction of variance explained in
  any stronger sense.
* The contamination rates, which are the leak rates a third party
  measured, not the model's own account of its training data.

**Excluded, deliberately:**

* **The SWE-Bench Illusion paper** (Liang, Garg and Zilouchian
  Moghaddam, ICSE-SEIP 2026, DOI 10.1145/3786583.3786882). Recorded
  from the anchor's reference list and **not read**; cited as a pointer
  and no claim rests on it.
* **METR's time-horizon work.** A different subject, not researched to
  the house standard.
* **Any model leaderboard as a ranking**, and any vendor figure.
* **The benchmark's own difficulty stratification and the original
  SWE-bench task counts**, which are not used because they could not be
  traced to a primary source this house accepts.

**For the owner:**

1. **The DOI must be replaced.** The number in this build,
   `10.5281/zenodo.23874214`, is the house's provisional one. It is
   shared with other titles in progress and must not be published as
   this book's DOI. It lives in `source/identity.tex`, so the swap is
   one edit and one rebuild. A per-book Zenodo DOI must then be minted
   and the record published, or the cover, the copyright page and the
   colophon will all resolve to nothing.
2. **The repository must be created.** `github.com/lordxmen2k/The-Denominator`
   does not exist yet; the work is committed locally but cannot be
   pushed until the repository is created. The remote is already
   configured to that URL.
3. **The title and subtitle are still the proposal.** *The Denominator:
   An Audit of the Benchmarks We Judge Models By* was proposed in
   `research/book_plan.md` §7 and has not been confirmed by the owner,
   against *Nobody Has Checked*, *Two Motions of One Electron* and
   *The Quantum Ledger*.
4. **The ISBN is a placeholder** — `978-1-0000-0000-0` — and is to be
   assigned on publication.
5. **The two companion DOIs still do not resolve.**
   `10.5281/zenodo.24642653` and `10.5281/zenodo.24659436` were
   reserved but unpublished when checked on 29 November 2026, against a
   known-good control. `10.5281/zenodo.24635047` is live.

## 8. Files

| Path | What it is |
|---|---|
| `source/main.tex` | the master file |
| `source/identity.tex` | the standing identity — title, subtitle, author, imprint, edition, licence, DOI |
| `source/preamble.tex` | palette, type scale, page furniture, list settings |
| `source/frontmatter.tex` | half-title to "How to Use This Book" |
| `source/backmatter.tex` | what's next, glossary, references, further reading, index, acknowledgments, colophon |
| `source/chapters/ch01–ch27.tex` | the manuscript |
| `source/cover_front.tex`, `source/cover_back.tex` | the cover documents |
| `build/make_cover_art.py` | the two cover plates |
| `build/make_figures.py` | the nine computed figures |
| `build/insert_figures.py` | places the figure environments in the chapters |
| `build/fix_item_labels.py` | repairs the list labels |
| `build/geometry_sweep.py` | the layout sweep over the rendered PDF |
| `build/mark_index.py` | lays down the index marks |
| `research/discovery_log.md` | the dated research log, and the corrections made in preparation |
| `research/source_ledger.md` | every source, marked read or record |
| `research/book_plan.md` | the plan the manuscript was written against |
| `research/writer_brief.md` | the contract the parallel writers worked to |
| `research/cover_draw.json` | the cover draw and the redraw |
| `output/The-Denominator.pdf` | the book |
| `figures/cover_front.pdf`, `figures/cover_back.pdf` | the cover documents as PDFs |
| `figures/cover_front.png`, `figures/cover_back.png` | the covers at 300 DPI |

## 9. Repository

`https://github.com/lordxmen2k/The-Denominator`, branch `main`. The work
is committed in semantic commits. Every commit is either research, a
chapter, a figure or a build fix, and each is revertible on its own.
