# The Denominator

**An Audit of the Benchmarks We Judge Models By**

Gerald Enrique Nelson Mc Kenzie — Tico Internet LLC
2026 First Edition · Apache License 2.0 · DOI 10.5281/zenodo.24664265

---

## What this book is

Every artificial-intelligence benchmark prints a number. Few print the
denominator that number is a fraction of, and the denominator is the part
that decides what the number licenses you to say.

In August 2024 OpenAI published **SWE-bench Verified** — five hundred real
GitHub issues, each with hidden tests, annotated by ninety-three
Python-experienced developers and filtered until the remaining tasks were
unambiguous. Eighteen months later the same organisation retired it,
saying it no longer measured frontier coding capabilities. A third post,
in July 2026, audited the successor and found around thirty per cent of
its tasks broken.

This book audits the instrument that survived longest and mattered most.
It pins the leaderboard snapshot of 30 July 2026, reads the primary
records — including OpenAI's own three posts, read at openai.com rather
than through coverage of them — and recomputes from the published
per-instance verdicts what the leaderboard can and cannot support.

## The argument

The score of a leaderboard row is a property of a **pair**: the system
and the set of systems it is compared against. Narrow the comparison set
and the benchmark's effective size collapses.

| Comparison set | Effective fraction of the 500 instances that still discriminate |
|---|---|
| All 134 Verified submissions | 0.94 |
| Top 50 | 0.64 |
| Top 20 | 0.42 |
| Top 10 | 0.33 |
| Top 5 | 0.21 |
| Top 2 | 0.07 |

The consequences follow from that one table:

* The ordering of the **top thirty** is carried by **164** of the 500
  instances. The ordering of the top two by **36**.
* Of the 29 adjacent pairs in the top thirty, **not one** can be
  separated from its neighbour by an exact McNemar test. The smallest
  p-value among them is 0.545.
* The median gap between adjacent ranks is **one instance**.
* Separating a one-instance gap at a 75 per cent baseline with 80 per
  cent power would need about **734,000 instances per system**.

This is a statement about the instrument, not about the models.
Non-rejection is not equivalence, and the book says so where the
distinction is at risk of being lost. **No model leaderboard is
reproduced as a ranking anywhere in it.**

## The five causes, separated

The book distinguishes five different reasons a leaderboard fails to
mean what it appears to mean, and keeps them apart:

1. instances that no longer discriminate;
2. tasks that are broken;
3. solutions that pass without solving;
4. models that have seen the answer;
5. scaffolds, which move between two submission dates.

The scaffold effect alone spans **29.8 percentage points** within a
single model — larger than the entire **8.8-point** spread of the top
thirty, and 2.9 times the replication floor for a single pair submitted
twice. A two-way additive fit reaches $R^2 = 0.989$ on twenty occupied
cells, and six of the nine model-by-scaffold interactions are significant
after a Holm correction, including one that **reverses sign** between
models: the correction that suits one model mis-ranks another.

## The parts

| Part | Chapters | Content |
|---|---|---|
| I | 1–5 | The artefact. What a benchmark is, how an issue becomes a task, the ninety-three annotators, what a score is a fraction of, and what the leaderboard does not record. |
| II | 6–11 | The denominator. Degenerate instances, the effective-size ladder, nesting against the score-implied null, the paired test, what the tests say, and how much benchmark it would take. |
| III | 12–16 | The scaffold. A leaderboard entry is a pair; the ranges in full; the additive fit; a scaffold as a moving target; and what follows for replication. |
| IV | 17–21 | The maintainer's confession. The benchmark's own creator audits its hard tail; the three OpenAI posts; what the audit found; and how it came to be recommended for retirement. |
| V | 22–27 | The instrument. What saturation does, the six failure modes, what a proxy is worth, what happens after retirement, and what the honest alternatives look like. |

## What is in the box

* 196 pages plus the full-bleed front and back covers, 6 × 9 in
* 45,963 words; 27 chapters in 5 parts
* 9 original figures, all computed from the ledger's numbers
* 15 tables; a 34-term glossary; an index of 24 headwords from 31 marks
* Full front and back matter, including a colophon
* The cover as two neon-on-black plates: the front is the 500-instance
  decomposition, the back the effective-size ladder against the
  734,000-instance budget

## The evidence

Every number is traced to a primary source that was read in the original.
The two load-bearing sources are:

* Liu, F., Liu, Y., Sun, R., Luo, L., Guo, S., *Coding Agents Have
  Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top
  Entries, and What to Measure Instead*, arXiv:2609.17394 (15 September
  2026) — read in full from the PDF, with the effective-size definition,
  the decomposition, the nesting statistics, the McNemar results and the
  instance budget taken from the paper itself.
* OpenAI's own three posts — *Introducing SWE-bench Verified* (13 August
  2024), *Why SWE-bench Verified no longer measures frontier coding
  capabilities* (23 February 2026) and *Separating signal from noise in
  coding evaluations* (8 July 2026) — read at openai.com, not from
  coverage of them.

Eleven further primaries are in the ledger, each read in full: the ABA
benchmark audit, the best-practices survey, the benchleaking paper, the
saturation study, the reliability-gap study, the perishable-scores
position, and four more.

The source ledger, the dated research log, the build notes and the
Zenodo metadata are all in the repository.

## Building it

```sh
./build.sh                # four XeLaTeX passes, makeindex, refresh the colophon
sh build/make_covers.sh   # the two cover plates and their documents
python3 build/insert_figures.py    # place the figure environments
python3 build/fix_item_labels.py   # repair the list labels
python3 build/mark_index.py        # lay down the index marks
python3 build/geometry_sweep.py    # the layout sweep over the rendered PDF
```

`build.sh` needs XeLaTeX, `makeindex`, Python 3 with matplotlib and
Pillow, and the fonts in `fonts/`. The identity block — title, subtitle,
author, imprint, edition, licence and DOI — lives in one file,
`source/identity.tex`, read by the book's preamble and by both cover
documents, so that the DOI is a single edit.

The last build was clean: no errors, no missing characters, no overfull
boxes, no warnings. Every page was rendered and looked at, and the
`pdftotext -bbox` sweep over the whole book finds no word outside the
text block, no overlapping pair of words, and no stray markup.

## DOI

`10.5281/zenodo.24664265` is the number printed on the cover, the
copyright page and the colophon. It is reserved, and **the record still
has to be published for it to resolve** — `doi.org` returned 404 when it
was checked on 29 November 2026. The submission data is in
`ZENODO_METADATA.md`. The number is held in `source/identity.tex`, so a
per-book swap is one edit.

The three companion titles carry `10.5281/zenodo.24635047` (*Nobody Has
Checked*), `10.5281/zenodo.24642653` (*Two Motions of One Electron*) and
`10.5281/zenodo.24659436` (*The Quantum Ledger*); the first of those is
already live.

## Repository

`github.com/lordxmen2k/The-Denominator---Model-Benchmarks-Audit`, branch
`main`. The work is committed in semantic commits and pushed.

---

This book is published under the Apache License, Version 2.0. The
complete licence text is available at
apache.org/licenses/LICENSE-2.0.
