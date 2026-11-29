Description
-----------

In August 2024 OpenAI published SWE-bench Verified: five hundred real
GitHub issues, each with hidden tests, annotated by ninety-three
Python-experienced developers and filtered so that the remaining tasks
were unambiguous. Eighteen months later the same organisation retired
it, saying it no longer measured frontier coding capabilities. A third
post, in July 2026, audited a successor and found around thirty per cent
of its tasks broken.

**The benchmark's score is a statement about a denominator, and the
denominator shrinks as the comparison set narrows.** This book takes the
leaderboard as a dataset rather than as a claim. It pins the snapshot of
30 July 2026, reads the primary records — including OpenAI's own three
posts, read at openai.com rather than through coverage of them — and
recomputes from the published per-instance verdicts what the instrument
can and cannot say.

**The finding.** On SWE-bench Verified, the ordering of the top thirty
submissions is carried by **164 of the 500 instances**; the ordering of
the top two by **36**. Not one adjacent pair among the top thirty can be
separated from its neighbour by an exact McNemar test — the smallest
p-value among the twenty-nine adjacent pairs is 0.545. The median gap
between adjacent ranks is one instance. The effective fraction of the
benchmark that still discriminates falls from 0.94 over the whole pool
of 134 submissions to 0.33 over the top ten and 0.07 over the top two.
Separating a one-instance gap at a seventy-five per cent baseline with
eighty per cent power would take about **734,000 instances per system**.

That is a statement about the instrument, not about the models.
Non-rejection is not equivalence, and the book says so where the
distinction is at risk of being lost. No model leaderboard is reproduced
as a ranking anywhere in it.

**The five causes are separated.** The book distinguishes instances that
no longer discriminate from tasks that are broken; solutions that pass
without solving from models that have seen the answer; and the scaffold
effect, which spans 29.8 percentage points within a single model and
exceeds the entire 8.8-point spread of the top thirty, from the model
effect, which spans 47.9 points. A two-way additive fit reaches
R-squared 0.989 on twenty occupied cells, and six of the nine
model-by-scaffold interactions are significant after a Holm correction
— including one that reverses sign between models, so the correction
that suits one model mis-ranks another.

**The provenance is the benchmark's own creator.** This is not a survey
of third-party commentary; it is the record of an organisation auditing
its own artefact and recommending that the industry stop using it. The
February 2026 post reports 59.4 per cent of the hard tail materially
defective, with all frontier models able to reproduce the gold patch on
the tasks that survived.

The mathematics is given from first principles: what a score is a
fraction of; the degenerate instance and why it cannot distinguish the
systems in a comparison set; the effective size of a comparison and why
it is a property of the pair (benchmark, comparison set) rather than of
the benchmark; the paired test and what it actually tests; the
Kruskal-Wallis ladder and what its degrees of freedom do to the
resolution; the nesting statistic and the baseline the scores alone
imply; and the instance budget a given detectable gap requires. Every
formula is written out, and the reader is shown how to recompute the
central numbers from the published data.

Subject headings
---------------

Evaluation (Computer systems); Benchmarking; Large language models --
Evaluation; Software engineering -- Measurement; Statistical methods;
Data contamination; Model selection; Coding agents; SWE-bench;
Artificial intelligence -- Research.

Keywords
--------

Generic (10): AI evaluation; LLM benchmarks; benchmark audit; machine
learning evaluation; software engineering measurement; evaluation
science; research monograph; AI safety; statistical significance;
reproducibility.

Specific (10): SWE-bench Verified; effective sample size; McNemar test;
leaderboard saturation; degenerate instances; data contamination;
benchmark harness; scaffold effect; coding agents; KR-20.

Notes
-----

Facts current as of 29 November 2026, 13:55 UTC. The leaderboard
snapshot the audit is computed from was retrieved on 30 July 2026 and the
analysis manifest is frozen in the anchor's supplementary package; every
figure computed from it is captioned with that date. The 2026 results
reported in Part IV — OpenAI's three posts of 13 August 2024, 23
February 2026 and 8 July 2026 — are cited from the organisation's own
pages and are dated at the point of use.

DOI status, checked 29 November 2026. 10.5281/zenodo.23874214 is the
house's provisional number and is the one printed in the book's cover,
copyright page and colophon; a per-book Zenodo DOI must be minted and
the record published for the printed number to resolve. The number is
held in a single variable, source/identity.tex, so the swap is one
edit. The three companion titles carry 10.5281/zenodo.24635047 (Nobody
Has Checked), 10.5281/zenodo.24642653 (Two Motions of One Electron) and
10.5281/zenodo.24659436 (The Quantum Ledger); the first of those is
already live, the other two were reserved but not yet published when
they were checked on 29 November 2026.

Source code, the research ledger and the build notes are published at
github.com/lordxmen2k/The-Denominator.

This book is published under the Apache License, Version 2.0. The complete
licence text is available at apache.org/licenses/LICENSE-2.0.
