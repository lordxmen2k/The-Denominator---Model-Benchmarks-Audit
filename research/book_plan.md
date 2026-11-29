# Book plan — *The Denominator*

**Title:** *The Denominator: An Audit of the Benchmarks We Judge Models By*
**Author:** Gerald Enrique Nelson Mc Kenzie
**Publisher:** Tico Internet LLC · 2026 First Edition · Apache License 2.0
**Field:** Artificial intelligence.
**Status:** research complete 29 November 2026; manuscript not started.

---

## 1. The claim

**A benchmark's score is a statement about a denominator that shrinks as
the comparison set narrows, and nobody prints the denominator.**

On SWE-bench Verified — 500 instances, 134 submissions, the most
consequential evaluation artefact in the industry — the leaderboard's
ordering of the top thirty is carried by **164 instances**; the ordering
of the top two by **36**; and **not one adjacent pair among the top
thirty is statistically separable**. The median gap between adjacent
ranks is one instance, and separating a one-instance gap at a 75%
baseline with 80% power would need roughly **734,000 instances**.

That is a statement about the instrument, not about the models. It is
also the same species of finding as the audit of the Lean development in
*Nobody Has Checked* and the overhead arithmetic in *The Quantum Ledger*:
a public artefact, read in the original, with the numbers recomputed.

## 2. Why it is not another AI book about AI

**The gap.** The practitioner shelf is crowded and getting more crowded:
*AI Engineering* (Huyen, 2025), *The LLM Engineer's Handbook* (Iusztin
and Labonne), *Practical LLM Evaluation for Production Systems* (O'Reilly,
June 2026), Hugging Face's free *The LLM Evaluation Guidebook*, Raschka's
*Build a Reasoning Model (From Scratch)* (June 2026), Lambert's
forthcoming *The RLHF Book*. Every one of them teaches **how to use
evaluations**. None of them asks **what an evaluation licenses you to
conclude**, and none of them reads the artefacts themselves.

**The method.** Every existing treatment takes the leaderboard as given.
This book takes the leaderboard as the object of study: pin the snapshot
(30 July 2026), read the primary records (OpenAI's own three posts), and
recompute from the published per-instance verdicts.

**The audience.** ML engineers and evaluation leads who must decide what
a score licenses; researchers who want to know whether the field's
instruments still measure; procurement and policy people who are making
decisions on numbers that will not survive the year.

## 3. The findings the book rests on

1. **The effective size of a comparison.** An instance on which every
   member of a comparison set agrees, or on which they all fail, cannot
   distinguish them but contributes $1/n$ to every score. Over all 134
   Verified submissions the effective fraction is 0.94 and the benchmark
   looks healthy. Over the top ten it is 0.33. Over the top two, 0.07.
   The health of the instrument is a property of the pair (benchmark,
   comparison set), not of the benchmark.
2. **The maintainer retired the benchmark and published why.** OpenAI
   built SWE-bench Verified in August 2024 by filtering out 68.3% of
   1,699 annotated samples; in February 2026 it stopped reporting the
   benchmark and recommended that others do too, because 59.4% of the 138
   problems o3 failed were materially defective, and because every
   frontier model could reproduce the gold patch. In July 2026 it found
   about 30% of the successor's tasks broken too.
3. **The leaderboard compares a pair, and records neither half.** Only
   46% of submissions carry a usable model tag. Holding the model fixed,
   the within-model scaffold range reaches 29.8 pp against a total
   top-thirty spread of 8.8 pp, and the ordering of scaffolds reverses
   with the model, so no fixed scaffold correction recovers a ranking.
4. **The failures are not all one thing.** Defective tasks, lucky passes,
   training-set exposure, a floor set by a convergent comparison set and
   a scaffold that moved between two submission dates are five distinct
   causes with five different fixes, and the popular account conflates
   them.

## 4. The architecture

Five parts, twenty-seven chapters. Each chapter has an opening hook, the
explanation, worked numbers, a *Key Takeaways* box, and either a
*Common Myths* or a *Go Deeper* sidebar.

### Part I — The Artefact (1–5)
1. The number that was never a number. What a leaderboard cell means.
2. How a GitHub issue becomes a task: FAIL_TO_PASS, PASS_TO_PASS, the
   gold patch, the harness.
3. August 2024: 93 developers, 1,699 samples, 500 kept. The curation
   story in full, including the 68.3% that were discarded.
4. The score as a fraction: what 396 of 500 means and what it does not.
5. What the artefact does not record. The metadata defect, from the
   ground up.

### Part II — The Denominator (6–11)
6. Degenerate instances: the definition, and why it is not a curiosity.
7. The ladder: 0.94, 0.64, 0.42, 0.33, 0.21, 0.07.
8. Nested, not complementary: the coverage coefficient and its
   score-implied null.
9. The paired test: McNemar, and why an unpaired comparison is the wrong
   instrument here.
10. What the tests say: 0 of 29, and the counter-test on the
    2,294-instance split that separates 14 of 23.
11. How much benchmark would it take? The 734,000-instance arithmetic,
    and the tiers that replace a ranking.

### Part III — The Scaffold (12–16)
12. A leaderboard entry is a pair: the model and the agent loop.
13. The ranges: 29.8 pp from the scaffold, 8.8 pp from the whole
    leaderboard, and the replication floor.
14. When the scaffold moves: three submissions of the same pair, 198 /
    277 / 314.
15. The interaction: epam-ai-run leads sweagent by 95 instances on one
    model and loses on another.
16. The arithmetic of a correction: why no fixed scaffold adjustment
    recovers a model ranking.

### Part IV — The Maintainer's Confession (17–21)
17. February 2026: 138 problems, 64 runs, six engineers, 59.4%.
18. The four kinds of broken task, and what each one does to a score.
19. The gold patch: what contamination means when the answer is public.
20. July 2026: the successor has the same problem, and the method that
    found it.
21. Lucky passes: agents that pass without solving, and the arithmetic
    of a benchmark that cannot see the difference.

### Part V — The Instrument (22–27)
22. Saturation: sixty benchmarks, fourteen properties, half of them done.
23. The detection problem: can you even tell whether a benchmark leaked?
24. Perishable scores: shelf life, trust inflation, and two rankings of
    the same 22 models that share no models at all.
25. The state of the field's own accounting: what the 2026 survey says.
26. What to do instead: live benchmarks, task-set design, resolution
    diagnostics, reporting protocols.
27. What remains open: the honest list.

## 5. The figures

Ten figures, all original, all computed from the sources in the ledger:
the effective-size ladder; the 500-instance decomposition; the coverage
coefficient against its null; the adjacent-pair p-value distribution; the
one-instance gap against the discordance; the scaffold and model ranges
against the leaderboard spread; the interaction reversals; the curation
funnel from 1,699 to 500; the saturation and perishable-score clocks; the
resolution budget.

## 6. The sources the book stands on

Fifteen primary sources, all read in the original except four marked
[record] in the ledger, on which no claim rests. The anchor is Liu et
al. (arXiv:2609.17394). The provenance is OpenAI's own three posts.
The supporting measurements are the ABA audit, the best-practices
survey, the benchleaking paper, the saturation study, the reliability-gap
study and the perishable-scores position paper.

## 7. What is needed from the owner

1. **The DOI.** The book will carry one in the preamble, the copyright
   page, the colophon and both covers.
2. **The repository.** To be set as the remote, or to follow the house
   naming.
3. **The title**, judged against *Nobody Has Checked*, *Two Motions of
   One Electron* and *The Quantum Ledger*.
4. **Confirmation of the subtitle**, which currently reads "An Audit of the
   Benchmarks We Judge Models By".

## 8. Risks

- **Breadth.** Five parts is a lot. The spine is the denominator, and
  every chapter must be reachable from it; Part IV and Part V are the
  ones at risk of becoming a survey, and they will be held to the
  denominator thread.
- **A moving artefact.** The leaderboard snapshot is dated. The book
  must say so on the copyright page, in the prefatory note and in the
  caption of every figure computed from it.
- **Over-claiming.** The finding is about the comparison set. The book
  must never say that the top models are equal, because non-rejection is
  not equivalence and the anchor says so twice.
