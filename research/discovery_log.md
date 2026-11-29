# Discovery log — *The Denominator*

**Working title:** *The Denominator: An Audit of the Benchmarks We Judge Models By*
**Field:** Artificial intelligence. Inside the standing three-field list.
**Status:** discovery complete, 29 November 2026. Nothing written.

---

## 1. What the book is

The argument, in one sentence: **a benchmark's score is a statement about a
denominator that shrinks as the comparison set narrows, and nobody prints
the denominator.**

The spine is SWE-bench Verified. It is the most consequential evaluation
artefact in the industry, it is public, it is graded by a single official
harness on a fixed set of instances, and its entire leaderboard can be
recomputed from published per-instance verdicts. That makes it the only
AI artefact in the field that can be audited the way the Lean development
in *Nobody Has Checked* was audited: pin the version, read the primary
record, recompute the numbers, and report what survives.

The book's central number: **on SWE-bench Verified, not one adjacent pair
among the top thirty submissions is statistically separable.** The median
gap between adjacent ranks is one instance. Detecting a one-instance gap
at a 75% baseline with 80% power would require roughly **734,000
instances**.

## 2. The finding, and the arithmetic it rests on

Every number below is from a primary source read directly. The anchor is
Liu, Liu, Sun, Luo and Guo, *Coding Agents Have Converged* (arXiv:2609.17394,
15 September 2026), whose leaderboard snapshot is dated 30 July 2026 and
whose analysis manifest is frozen in the supplementary package.

### The effective size of a comparison

The paper defines the object the book is about. For a comparison set $S$
of systems, an instance is *degenerate* if every member of $S$ resolves it
or none does; it cannot distinguish anyone inside $S$, yet it contributes
$1/n$ to every score. The effective size is

$$n_{\mathrm{eff}}(S) = \left| \left\{ i : 0 < \mathrm{resolved}_S(i) < |S| \right\} \right|$$

| Comparison set | $n_{\mathrm{eff}}/n$ |
|---|---|
| All 134 Verified submissions | **0.94** |
| Top 50 | 0.64 |
| Top 20 | 0.42 |
| Top 10 | **0.33** |
| Top 5 | 0.21 |
| Top 2 | **0.07** |

So 285 instances are solved by all ten of the top ten, 51 by none, and
**164 remain**. At the top two, 36 instances remain. A reader of a model
card sees a single percentage; the percentage is computed over 500
instances, and 336 of them say nothing about the models being compared.

### The tests

- Exact paired McNemar on each adjacent pair of the top thirty:
  **0 of 29 separable** on Verified at $\alpha = 0.05$; the same on Lite.
  Widening to rank distances of two through five leaves the count at zero.
  The smallest adjacent p-value is **0.545**.
- Across all 435 pairs in the top thirty, 194 (44.6%) are separable
  uncorrected and 41 (9.4%) survive Holm over the whole family. The
  adjacency is what kills it.
- The median gap between adjacent ranks is **one instance**; the median
  discordance is 61 on Verified and 57 on Lite.
- Independent-sample arithmetic: detecting a 0.2 pp gap (one instance in
  500) at a 75% baseline with 80% power needs about **734,000 instances**
  per system.

### The counter-test, which makes it a diagnosis and not a blanket claim

The same test on the 2,294-instance Test split, where ability still
spans a wide range, separates **14 of 23** adjacent pairs at a median gap
of 42 instances. Irresolvability is a property of a converged comparison
set, not of the benchmark family.

### Solutions are nested, not complementary

| Band (resolved instances) | systems | median coverage | score-implied baseline | excess |
|---|---|---|---|---|
| frontier ($\ge 370$) | 16 | **0.935** | 0.774 | +0.161 |
| strong (300–369) | 38 | 0.913 | 0.708 | +0.205 |
| mid (200–299) | 48 | 0.828 | 0.530 | +0.298 |
| weak (100–199) | 23 | 0.712 | 0.370 | +0.342 |

Frontier systems solve overlapping sets far more than their scores
imply. Internal consistency (KR-20) is 0.994 across all 134 submissions
but 0.475 across the top ten, against conventional thresholds of roughly
0.90 for individual-level decisions and 0.70 for group-level research.

### The leaderboard records neither factor it compares

Only **61 of 134** Verified submissions (46%) carry a usable model tag.
The tags are inconsistent by hand: `claude-sonnet-4` and
`claude-4-sonnet` are the same model; date suffixes come and go; some
entries give a URL instead of an identifier. Normalised by hand, the pool
yields 34 scaffolds, 30 models and 55 occupied cells.

Holding the model fixed, the within-model scaffold range has a median of
78 instances (15.6 pp). For claude-3-5-sonnet across nine scaffolds the
range is 168 to 317, or **29.8 pp** --- against a total spread of the top
thirty of **8.8 pp**. The median within-scaffold model range is 60
instances (12.0 pp). Five cells hold repeat submissions of the same
scaffold and model at different dates, with ranges of 13, 15, 27, 41 and
116 instances --- a replication floor of 27 instances that the median
within-model scaffold spread exceeds by **2.9$\times$**. The largest case
is three epam-ai-run $\times$ claude-3-5-sonnet submissions scoring 198,
277 and 314.

An additive fit $y = \mu + \alpha_{\mathrm{scaffold}} + \beta_{\mathrm{model}}$
on the connected core (20 cells, 10 scaffolds, 7 models) gives
$R^2 = 0.989$, with a fitted scaffold-effect range of 37.6 pp against
47.9 pp for models, a ratio of 0.78. The reading is not that scaffolds
matter more than models but that the two fitted ranges are of the same
order. Six of nine cell-mean interaction tests remain significant after
Holm correction. epam-ai-run leads sweagent by 95 instances at
claude-3-5-sonnet and 51 at claude-4-sonnet (interaction +44, Holm-adjusted
$p = 0.0035$); agentless versus epam-ai-run reverses sign between models
($-$75.5 instances, $-$15.1 pp, $p < 0.001$). **A fixed scaffold
correction cannot recover a model ranking from these submissions.**

### Descriptive tiers, not a ranking

Three tiers under uncorrected leader comparisons at $\alpha = 0.05$:

| Tier | resolved instances | systems |
|---|---|---|
| 1 | 382--396 (76.4--79.2%) | 8 |
| 2 | 362--378 (72.4--75.6%) | 12 |
| 3 | 352--359 (70.4--71.8%) | 10 |

After Holm correction, two or three groups arise depending on the rule.
Membership does not establish equivalence, and non-significance is not
transitive.

## 3. The benchmark's own story, from the maintainer's own post

This is the part nobody has put together: the maintainer of the benchmark
published a post in which they retire it, and the numbers in that post
are the numbers the book reports.

**13 August 2024.** OpenAI releases SWE-bench Verified. Ninety-three
software developers experienced in Python screen SWE-bench samples.
**1,699 random samples** are annotated. Each sample is **labelled three
times** by separate annotators, and the ensemble takes the highest
severity of the three. Two criteria are scored on an ordinal 0--3 scale
(2 and 3 are severe): whether the issue description is underspecified,
and whether the FAIL_TO_PASS tests filter out valid solutions.

> **38.3%** of samples flagged for underspecified problem statements.
> **61.1%** flagged for unit tests that may unfairly mark valid solutions
> as incorrect.
> **68.3%** of SWE-bench samples were filtered out.

Difficulty strata are kept in full where possible and the remainder
sampled at random, giving **500 samples**. The easy subset is 196 tasks
under fifteen minutes; the hard subset is 45 tasks over an hour. GPT-4o
scores 33.2%.

**23 February 2026.** OpenAI stops reporting SWE-bench Verified and
recommends that others do too. SOTA progress had slowed from **74.9% to
80.9%** in six months. Two findings:

> *Tests reject correct solutions.* OpenAI audits the **138** problems
> that o3 did not consistently solve over **64 independent runs**, each
> case independently reviewed by at least **six** experienced software
> engineers, with flagged cases re-verified by an additional team.
> **59.4%** of the 138 contained material issues in test design and/or
> problem description, rendering them extremely difficult or impossible
> even for the most capable model or human to solve. **35.5%** have
> strict test cases that enforce specific implementation details.

> *Training on solutions.* All frontier models tested were able to
> reproduce the original human-written bug fix used as the ground-truth
> reference, the *gold patch*, or verbatim problem-statement specifics
> for certain tasks. Models that have seen the problems are more likely
> to succeed, because they have additional information needed to pass
> the underspecified tests.

> Improvements on SWE-bench Verified no longer reflect meaningful
> improvements in models' real-world software development abilities.
> Instead, they increasingly reflect how much the model was exposed to
> the benchmark at training time.

**8 July 2026.** OpenAI audits its own successor, SWE-bench Pro, and
finds it is no better. A datapoint-analysis pipeline flags 200 tasks
(27.4%) as broken; a human annotation campaign finds 249 (34.1%); the
initial filter flagged 286. **About 30% of SWE-bench Pro tasks are
broken.** Four categories: overly strict tests, underspecified prompts,
low-coverage tests, misleading prompts. Reviewers judged 74% of the
agent pipeline's flagged tasks the same way, and human reviewers were
more likely than the investigator agents to mark a task broken. On the
731-task public split, frontier models improved from **23.3% to 80.3%**
in eight months.

## 4. The supporting measurements

- **Task quality.** Wang, Bianchi, Zhu et al., *Automated Benchmark
  Auditing for AI Agents and Large Language Models* (arXiv:2605.26079v2,
  26 May 2026) run an agentic audit over **168 benchmarks** in nine
  domains and find critical issues in **over 25.7%** of evaluated tasks.
  Filtering those tasks **shifts model rankings** and raises average
  performance on SWE-bench Verified by **9.9%** and Terminal-Bench 2 by
  9.6%. Tool and annotations released.
- **Lucky passes.** Zhu, Jin, Pruksachatkun et al. (arXiv:2507.02825v5)
  find agents passing evaluations without generating correct patches for
  **7.7%** of SWE-bench Lite tasks and **5.2%** of Verified tasks. They
  report **24%** of the top 50 leaderboard positions as incorrect, and
  that some benchmarks over- or under-estimate agent capability by up to
  **100% in relative terms**. Eighty per cent of benchmarks fail to
  acknowledge weaknesses in their own design.
- **Contamination.** arXiv:2611.21315 (16 November 2026) introduces
  *benchleaking* --- a benchmark's own test examples entering training
  data --- and shows it has reached pre-training base models. With
  few-shot continuation on 20 benchmarks across four public base models:
  **96%** of HumanEval problems leak with their reference implementations
  in ERNIE-5.5-Flash-Base and **85%** of OpenBookQA questions with their
  answers, against **9%** and **none** for DeepSeek-V4-Flash-Base. Their
  Anti-Hack score --- the benchmark recomputed with every leaked example
  marked wrong --- costs ERNIE-5.5-Flash-Base **16.6 points**, MiMo-V2.5
  5.0, DeepSeek-V4-Flash-Base 1.5, Hy3-preview-Base 1.3.
- **Saturation.** Akhtar, Reuel, Soni et al. (arXiv:2602.16763v4, the
  EvalEval Coalition, thirty authors) analyse **60** LLM benchmarks on
  **14** properties and find **nearly half** saturated, with rates
  increasing with age.
- **Detection.** Zarzecki, Dubiński and Cygert (arXiv:2606.03305v2) test
  contamination detectors against frontier industry models and find only
  **201 of 335** (60%) of detection challenges solved.
- **Perishability.** Gilda and Gilda (arXiv:2607.26191, 28 July 2026)
  name *trust inflation*: averaging signals whose reliabilities differ
  produces confidence exceeding the weakest signal. On HELM, the mean
  ranking and the weakest-link ranking of 22 frontier models are
  **completely disjoint**. Contamination gives static test sets a shelf
  life of six to twelve months.

## 5. What is excluded, and why

- **No leaderboard.** The book does not rank models, and no model's
  score is reported except as an instance in the audit.
- **No vendor comparison.** The platform figures are inputs to the
  audit, not a survey.
- **No prediction.** The book does not forecast which model will win.
- **The SWE-Bench Illusion paper** (Liang, Garg and Zilouchian Moghaddam,
  ICSE-SEIP 2026, DOI 10.1145/3786583.3786882) is recorded from the
  anchor's reference list and **not read**; it is cited as a pointer and
  no claim rests on it.
- **METR's time-horizon work** is not used. It is a different subject and
  was not researched to the house standard.

## 6. What has to be true for the book to be right

1. The anchor's numbers must be re-derived from the published leaderboard
   snapshot, or at minimum checked line by line against the paper.
2. OpenAI's three posts must be quoted from the posts, not from coverage.
3. Every supporting number must come from the paper that reports it.
4. The claim that the leaderboard does not license its ordering must be
   stated as what it is: a statement about the *comparison set*, not a
   statement that the models are equal.

## 7. Standing decisions for the owner

- **The title.** Proposed: *The Denominator: An Audit of the Benchmarks We
  Judge Models By*. The house's three titles are *Nobody Has Checked*,
  *Two Motions of One Electron* and *The Quantum Ledger*, so the proposed
  one has to be judged against those, not in isolation.
- **The DOI.** To be supplied, or to be reserved and recorded.
- **The repository.** To be supplied, or to follow the house naming.

## 8. The shape of the argument

The denominators shrink at every step, and that is the book's structure
rather than its metaphor:

1,699 sampled $\rightarrow$ 500 curated $\rightarrow$ 164 informative at
the top ten $\rightarrow$ 36 at the top two $\rightarrow$ **0 of 29
adjacent pairs separable** $\rightarrow$ and the honest fix is
**734,000 instances**.

A benchmark that was built by filtering to remove ambiguity has, within
eighteen months, become an instrument in which the differences between
the leaders are carried by a set of instances smaller than the original
annotation sample.

## 9. Corrections made in preparation

Every entry below was found by the build's own verification and fixed at
the root. None of them changes a number, a quotation or a claim; they
are the defects listed in the build notes.

1. **The mythbox item labels.** In ch12, ch13 and ch16 the optional
   argument of `\item` was written by hand inside a tcolorbox, where it
   is read as a macro argument. Nine items were affected. The labels
   lost their bullets and overhung the left trim by as much as 43 pt.
   All nine now use the house idiom, `\item \textbf{...}`.
2. **The enumeration label in ch03.** The label is set in a monospace
   face at 11 pt, which is 13.25 pt wide, but enumitem computed a
   label width of 10.45 pt. The label overhung the left margin by
   2.8 pt. The list's `leftmargin`, `labelwidth` and `labelsep` are now
   set explicitly.
3. **The funnel figure.** The five x-axis labels were prose-length and
   collided with one another. The axis now carries the stage names only;
   the rates — 31.7 per cent kept, o3 failing on 64 runs, 59.4 per cent
   materially defective — are set in the paragraph immediately above the
   figure, where they can be read at full size. The counts on the bars
   are unchanged.
4. **The nesting figure.** The legend was drawn over the amber excess
   annotations, and, when moved above the axes, over the figure title.
   It now sits inside the axes in the clear band above the tallest bar,
   and the excess annotations carry a background so they read over the
   bars.
5. **The back cover carried the wrong title.** It read "THE QUANTUM
   LEDGER", carried over from the sibling project. It now reads "THE
   DENOMINATOR".
6. **The identity block was stated three times** — in the preamble and in
   each cover document — so that the DOI had to be changed in three
   places. It is now in `source/identity.tex`, read by all three, and
   the DOI is a single edit.
7. **One figure was orphaned.** `fig_ranges` was generated but never
   placed in the manuscript, because the placement script had run
   against a draft of ch13 that did not yet carry the anchor. It is now
   placed, and the List of Figures carries all nine.
8. **Markdown bold written by hand printed literally** in five chapters
   and in the back matter. It was converted to `\textbf{}`.
9. **The build script was the sibling project's.** It wrote the output
   as `The-Quantum-Ledger.pdf` and ran a leftover diagram generator
   from that project. Both were corrected, and four orphaned figures
   from the sibling project were removed from this repository.

The final sweep over the rendered PDF finds no word outside the text
block, no overlapping pair of words, and no stray markup.
