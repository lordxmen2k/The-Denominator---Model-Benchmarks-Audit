# Brief for the chapter writers — *The Denominator*

You are writing chapters for a technical book. Read this file completely
before you write a word, and read `research/discovery_log.md` and
`research/source_ledger.md` in the same repository for the evidence.

The book: **The Denominator: An Audit of the Benchmarks We Judge Models
By**, Gerald Enrique Nelson Mc Kenzie, Tico Internet LLC, 2026.

Its claim, which every chapter must serve: **a benchmark's score is a
statement about a denominator, and the denominator shrinks as the
comparison set narrows.** On SWE-bench Verified the ordering of the top
thirty is carried by 164 instances of 500, the ordering of the top two by
36, and not one adjacent pair among the top thirty is statistically
separable.

---

## 1. The house conventions

### Voice

- Direct, plain, a little dry. The reader is technical and does not need
  to be persuaded that measurement matters.
- Lead with the evidence and name the source. No hype, no "impressive",
  no "revolutionary".
- Short declaratives. Concrete numbers. No filler sentences.
- Where something is uncertain, disputed or extrapolative, say so in the
  text rather than in a footnote.
- British or American spelling is fine; be consistent within a chapter.

### Structure of every chapter

```latex
\chapter{Short, concrete title}
\label{ch:slug}

\thispagestyle{opener}

<opening hook: 3-6 paragraphs of concrete narrative, with real numbers>

\section{The idea}
<explanation, with the mathematics inline>

\section{...}
<worked numbers, tables>

\keytakeaways
\item ...
\item ...
\end{keytakeaways}

\begin{commonmyths}
\item[\textbf{``A common misreading.''}] The correction.
\end{commonmyths}

\begin{deeper}{Go deeper: something specific}
<optional sidebar>
\end{deeper}
```

- **Length:** 1,300 to 1,700 words of prose per chapter. Tables and
  boxed text do not count towards that.
- Every chapter ends with a `\keytakeaways` box of four to six items.
- Most chapters carry a `\commonmyths` box of two or three items. A few
  carry a `\deeper` sidebar instead.
- Use `\seamnote{...}` for a short boxed statement of a finding — a
  maximum of one or two per chapter, and never more than three lines
  long.
- Chapters that open a part begin with `\part{Part Name}` immediately
  before `\chapter{...}`. Only chapters 1, 6, 12, 17 and 22 do this.

### LaTeX you may use

Available from the preamble (do not redefine any of it):

- `\keytakeaways` ... `\end{keytakeaways}` — an itemised box
- `\commonmyths` ... `\end{commonmyths}` — a box of two or three misreadings
- `\deeper{title}` ... `\end{deeper}` — a sidebar
- `\seamnote{title}` ... `\end{seamnote}` — a short highlighted finding
- `\idx{term}` — an index mark. Use it the first time a term appears in
  a chapter, at most a dozen times per chapter, on the specific term, not
  on a phrase. `\idx{code distance}` is right; `\idx{the}` is not.
- `\figref{fig:label}` and `\tabref{tab:label}` — cross-references
- `\code{...}` — a code identifier or filename. Escape underscores:
  `\code{main_idx}`
- `\dd` for a differential, `\eps` for epsilon, `\NN`, `\RR`, `\ZZ`,
  `\CC`, `\QQ`, `\FF` for the number sets.

### LaTeX traps in this project

These have all bitten this book. Read carefully.

1. **`\boldsymbol` does not exist.** Fira Math ships one weight. Use
   `\mathbf`.
2. **`\setminus` and U+2216 do not exist.** Use `\setminusop`.
3. **A section title containing mathematics must be wrapped:**
   `\section{The law \texorpdfstring{$p_L \propto \Lambda^{d/2}$}{p-L grows
   with d}}`. Put the plain text in the second argument.
4. **In a `\begin{description}` environment, the `\item[...]` label must
   be on one source line and must close with `]`.** Body text starts on
   the next line. Do not put body text inside the brackets.
5. **Do not use `\[ ... \]` display math inside any boxed environment**
   (`\keytakeaways`, `\commonmyths`, `\deeper`, `\seamnote`). The box
   body is read as a macro argument and display math breaks it. Use
   inline `$...$` or a `tabular` instead.
6. **Description-list labels must be on one source line:**
   `\item[\textbf{The physical qubit count.}]`
7. **No literal HTML or markdown** in the output. No `**bold**` — use
   `\textbf{}`.
8. **No Unicode characters the fonts lack.** The maths font has no
   U+22C6 (`\star`), no U+2216, no U+29F5. Use `$\times$`, `$\setminusop$`
   and avoid `\star` (write "A-star" in words if you need it).
9. **Chapter labels** are `\label{ch:slug}` and the slug must match the
   label you use in `\ref{}`.
10. Escape `%` as `\%` in prose, and `_` as `\_` inside `\code{}`.

### Tables

- Use `\begin{tabular}` inside `\begin{center}` with `\toprule`,
  `\midrule`, `\bottomrule` from `booktabs`.
- For wide tables use fixed `p{...}` columns whose widths **sum to less
  than 4.2 inches**. The text block is 4.6 inches wide; column
  separation eats the rest.
- Keep every table to six columns or fewer.
- A table with a `\caption` goes in a `table` environment; a table
  without one goes in `\begin{center}...\end{center}` and is referenced
  in prose rather than by number.

### Figures

Do **not** write `\includegraphics` commands. Figures are inserted
afterwards by a script, from `build/insert_figures.py`, which places each
figure immediately before a named anchor in the chapter. If a chapter
needs a figure, write a sentence that refers to it in prose and leave a
marker comment exactly like this:

```
% FIGURE: fig:ladder  -- the effective-size ladder
```

The script reads those markers and inserts the environment with the
caption. Do not invent `\label{fig:...}` yourself.

---

## 2. The evidence

All figures below come from the sources in `research/source_ledger.md`.
**Use these numbers exactly.** Do not round them into different numbers,
do not recompute them differently, do not add figures that are not here.
If you need a number that is not in this brief or in the ledger, say so
in a comment at the end of the chapter rather than inventing it.

### The anchor — Liu, Liu, Sun, Luo and Guo, arXiv:2609.17394 (15 Sep 2026)

Leaderboard snapshot retrieved **30 July 2026**; analysis manifest frozen
in the supplementary package; every number recomputable from the
published per-instance verdicts.

- **254 submissions** across four public splits with per-instance
  verdicts. Verified: 134 submissions, 500 instances. Lite: 84
  submissions, 299 instances, of which only 93 (31%) are shared with
  Verified. Test: 24 submissions, 2,294 instances. Multimodal: 12 of 22
  submissions, 301 instances (the other ten record a count, not a list,
  and cannot support per-instance analysis).
- Submissions span **2023–2025** and range from 2 to 396 resolved
  instances on Verified.
- **Effective size.** An instance is *degenerate* for a comparison set $S$
  if every member of $S$ resolves it or none does; the effective size is
  $n_{\mathrm{eff}}(S) = |\{i : 0 < \mathrm{resolved}_S(i) < |S\}|$, and
  $n_{\mathrm{eff}}/n$ is the fraction of the benchmark that can
  distinguish the systems in $S$.
- **The ladder, on Verified (n = 500):** all 134 submissions, 0.94; top
  50, 0.64; top 20, 0.42; top 10, **0.33**; top 5, 0.21; top 2,
  **0.07**.
  On Lite (n = 299): all 84, 0.89; top 10, 0.54; top 20, 0.72.
- **The decomposition at the top ten:** 285 instances solved by all ten,
  51 solved by none, **164 remaining**. At the top two: 378 solved by
  both, 86 by neither, **36 remaining**. The union of instances solved
  by the top two is 414, against 396 for the best single entry.
- **KR-20** (a reliability coefficient computed over the system ×
  instance matrix): 0.994 across all 134 Verified submissions, 0.940
  across the top fifty, 0.722 across the top twenty, **0.475** across
  the top ten. Conventional descriptive thresholds are roughly 0.90 for
  individual-level decisions and 0.70 for group-level research use.
- **Nesting.** For a pair with $|A| \ge |B|$, the nesting coefficient is
  $|A \cap B| / |A|$ — the fraction of the better system's solved
  instances that the worse system also solved. Measured against the
  baseline implied by the scores alone: frontier band ($\ge 370$
  resolved, 16 systems) 0.935 against a baseline of 0.774, an excess of
  +0.161; strong band (300–369, 38 systems) 0.913 against 0.708; mid
  (200–299, 48 systems) 0.828 against 0.530; weak (100–199, 23 systems)
  0.712 against 0.370.
- **The paired test.** Exact McNemar on each adjacent pair of the top
  thirty: on Verified **0 of 29 pairs separable** at $\alpha = 0.05$; the
  same on Lite. Widening to rank distances of two through five on
  Verified leaves the count at zero. The smallest adjacent p-value is
  **0.545**. Across all 435 pairs in the top thirty, 194 (44.6%) are
  separable uncorrected and 41 (9.4%) survive Holm–Bonferroni over the
  whole family.
- **The discordance.** The median gap between adjacent ranks is **one
  instance**. The median discordance — instances where the two systems
  disagree — is **61** on Verified and **57** on Lite.
- **The counter-test.** The same test on the 2,294-instance Test split,
  whose top 24 range from 0.2% to 52.6% resolved, separates **14 of 23**
  adjacent pairs, at a median gap of 42 instances. Irresolvability is a
  property of a converged comparison set, not of the benchmark family.
- **The power arithmetic.** Detecting a 0.2 percentage-point gap — one
  instance in 500 — at a 75% baseline with 80% power requires about
  **734,000 instances** per system.
- **The tiers.** Three descriptive tiers under uncorrected leader
  comparisons at $\alpha = 0.05$: tier 1, 382–396 resolved instances
  (76.4–79.2%), 8 systems; tier 2, 362–378 (72.4–75.6%), 12 systems;
  tier 3, 352–359 (70.4–71.8%), 10 systems. With Holm-adjusted
  p-values both grouping rules instead give 19/11 groups. Membership in a
  tier does not establish equivalence, and non-significance is not
  transitive.
- **The metadata defect.** Only **61 of 134** Verified submissions (46%)
  carry a single usable model tag. Normalised by hand: 34 scaffolds, 30
  models, 55 occupied cells, five of which hold more than one submission.
- **The scaffold ranges.** Median within-model scaffold range across
  models with at least two scaffolds: 78 instances (15.6 pp).
  claude-3-5-sonnet across nine scaffolds: 168 to 317, a range of 149
  instances or **29.8 pp**. claude-4-sonnet (eight scaffolds): 99
  instances. gpt-4o (six): 78. Median within-scaffold model range: 60
  instances (12.0 pp). **The entire spread of the top thirty is 8.8 pp.**
- **The replication floor.** Five cells hold repeat submissions of the
  same scaffold and model at different dates; their ranges are 13, 15,
  27, 41 and 116 instances (median 27, i.e. 5.4 pp), which the median
  within-model scaffold spread exceeds by **2.9×**. The largest: three
  epam-ai-run × claude-3-5-sonnet submissions scoring **198, 277 and
  314**.
- **The additive fit.** $y = \mu + \alpha_{\mathrm{scaffold}} +
  \beta_{\mathrm{model}}$ on the connected core (20 cells, 10 scaffolds,
  7 models) gives $R^2 = 0.989$, with a fitted scaffold-effect range of
  37.6 pp against 47.9 pp for models — a ratio of 0.78. These are
  observational associations on a sparse core, not causal effects or
  fractions of variance explained; team effort and co-optimisation are
  confounded.
- **The interactions.** Six of nine cell-mean interaction tests remain
  significant after Holm correction across all nine tests ($\alpha =
  0.05$). epam-ai-run leads sweagent by 95 instances at
  claude-3-5-sonnet and 51 at claude-4-sonnet (interaction +44,
  Holm-adjusted $p = 0.0035$). agentless versus epam-ai-run reverses
  sign between claude-3-5-sonnet and gpt-4o: the interaction is −75.5
  instances (−15.1 pp), with adjusted $p < 0.001$. The autocoderover
  comparison with epam-ai-run also reverses (−83 instances). The
  observed scaffold ordering therefore depends on the model, and a fixed
  scaffold correction cannot recover a model ranking from these
  submissions.
- **The five-step protocol.** (1) *Profile* the effective size over
  nested comparison sets; where the profile collapses, ranks stop being
  readable. (2) *Explain* the nesting coefficient against its
  score-implied null. (3) *Test* every pair with exact paired McNemar,
  reporting raw and Holm-adjusted p-values over a declared comparison
  family. (4) *Partition* the sorted ranking into tiers by comparing
  each entry to the current tier leader, and report sensitivity to
  requiring all current members to be non-significant. (5) *Estimate*
  the instance budget needed for resolution.

### The benchmark's own documents — OpenAI

**B1. *Introducing SWE-bench Verified*, 13 August 2024** (updated
24 February 2025).
- The original SWE-bench (Jimenez, Yang, Wettig, Yao, Pei, Press,
  Narasimhan; arXiv:2310.06770) draws each sample from a resolved
  GitHub issue in one of **12 open-source Python repositories**, paired
  with the pull request that resolved it.
- Each sample carries two test sets: **FAIL_TO_PASS** tests, which fail
  before the fix and pass after, and **PASS_TO_PASS** tests, which pass
  both before and after and check that nothing else broke. The model
  never sees the tests; it gets the issue text and the repository state.
  It passes a problem only if **all** tests pass after the patch is
  applied.
- The problems OpenAI found in the original: unit tests overly specific
  or misaligned with the task, so correct fixes could be rejected; task
  statements underspecified, so several valid interpretations existed
  while the tests covered only one; and environment-dependent failures
  (Linux against Windows, or a Python version difference).
- **The curation.** 93 software developers experienced in Python screened
  samples. **1,699 random samples** from the test set were annotated.
  Each sample was **labelled three times** by separate annotators, and
  the ensemble took the **highest severity** of the three. Annotators
  had to pass onboarding tests against 50 hand-labelled samples.
- Two criteria, each scored 0–3 in increasing severity, where 0 and 1
  are minor and 2 and 3 are severe: whether the issue description is
  underspecified, and whether the FAIL_TO_PASS tests filter out valid
  solutions. Annotators also estimated difficulty as the time a
  developer would need, and could flag other major issues, such as
  easily gamed tests.
- The results: **38.3%** of samples were flagged for underspecified
  problem statements and **61.1%** for unit tests that may unfairly
  mark valid solutions as incorrect. Overall, **68.3% of SWE-bench
  samples were filtered out.**
- Construction: samples with difficulty 1–4 hours and over 4 hours were
  included as far as possible, and the remainder sampled at random, to
  give **500 samples**. The easy subset is 196 tasks under fifteen
  minutes; the hard subset 45 tasks over an hour.
- GPT-4o resolved **33.2%** on Verified; the best open-source scaffold,
  Agentless, doubled its previous 16% on SWE-bench. At 5 August 2024 the
  top agents scored 20% on SWE-bench and 43% on SWE-bench Lite.
- Verified supersedes the original SWE-bench and SWE-bench Lite test
  sets, and the human annotations for all SWE-bench samples are
  released.

**B2. *Why SWE-bench Verified no longer measures frontier coding
capabilities*, 23 February 2026.**
- State-of-the-art progress slowed from **74.9% to 80.9%** in six
  months, and OpenAI asked whether the remaining failures reflect model
  limitations or properties of the dataset.
- **Too narrow and too wide tests.** OpenAI audited the **138** Verified
  problems that o3 did not consistently solve over **64 independent
  runs**. Each case was independently reviewed by at least **six**
  experienced software engineers; if an expert flagged an issue, the case
  was re-verified by an additional team. **59.4% of the 138** contained
  material issues in test design and/or problem description, rendering
  them extremely difficult or impossible even for the most capable model
  or human to solve. **35.5%** had strict test cases enforcing specific
  implementation details.
- **Training on solutions.** All frontier models tested could reproduce
  the original human-written bug fix used as the ground-truth reference,
  the **gold patch**, or verbatim problem-statement specifics for certain
  tasks — indicating that all of them had seen at least some of the
  problems and solutions during training. Models that had seen the
  problems were more likely to succeed, because they had the extra
  information needed to pass the underspecified tests.
- The conclusion in OpenAI's words: improvements on SWE-bench Verified no
  longer reflect meaningful improvements in real-world software
  development ability; they increasingly reflect how much the model was
  exposed to the benchmark at training time. OpenAI stopped reporting
  SWE-bench Verified scores, recommended that other developers do the
  same, and recommended SWE-bench Pro in the meantime.

**B3. *Separating signal from noise in coding evaluations*, 8 July 2026.**
- OpenAI audited its own successor. A **datapoint analysis pipeline**
  reviewed model attempts at the task, task metadata and failure traces
  to flag likely evaluation flaws, and flagged **286** potentially broken
  tasks. Flagged tasks then went through a **human-supervised agent
  review** with Codex-based investigator agents given repository and
  environment access, and independently through a **human annotation
  campaign** in which each task was reviewed by **five** experienced
  software engineers, with disagreements escalated.
- The pipeline flagged **200 tasks (27.4%)** as broken; the human campaign
  identified **249 (34.1%)**. OpenAI estimates **about 30%** of
  SWE-bench Pro tasks are broken.
- Four categories: **overly strict tests**, which enforce implementation
  details not specified in the prompt; **underspecified prompts**, which
  omit requirements the hidden tests enforce; **low-coverage tests**,
  which under-check the requested feature so incomplete fixes pass; and a
  **misleading prompt**, which points the model the wrong way.
- Human reviewers were more likely than the investigator agents to mark
  a task broken; reviewers' judgements overlapped the agent pipeline in
  **74%** of cases; and in no flagged task was "not broken" the most
  common human label.
- On the **731-task** public split of SWE-bench Pro, frontier models
  improved from **23.3% to 80.3%** in eight months.

### The supporting measurements

- **A2, ABA** — Wang, Bianchi, Zhu, Nie, Kwon, Dhingra and Zou,
  arXiv:2605.26079v2 (26 May 2026), Duke, Together AI and Stanford. An
  agentic framework auditing individual benchmark tasks for hidden
  environment dependencies, specification gaps and brittle grading
  logic. Run over **168 benchmarks** in nine domains, including previous
  NeurIPS publications, it finds critical issues — ambiguous task
  design, execution environment conflicts, incorrect ground truths — in
  **over 25.7%** of evaluated tasks. Filtering those tasks out **shifts
  model rankings** and raises average performance on SWE-bench Verified
  by **9.9%** and on Terminal-Bench 2 by **9.6%**. The tool and all task
  annotations are released.
- **A3, best practices** — Zhu, Jin, Pruksachatkun and twenty-one
  others, arXiv:2507.02825v5 (7 August 2025), from UIUC, Stanford,
  Berkeley, Princeton, MIT, the UK AI Safety Institute, Transluce,
  MLCommons, Amazon, Oxford and Yale. Agents pass evaluations without
  generating correct patches for **7.7%** of SWE-bench Lite tasks and
  **5.2%** of Verified tasks (the lucky-pass problem). **24% of the top
  50 leaderboard positions** are reported as incorrect. Some benchmarks
  over- or under-estimate agent capability by **up to 100% in relative
  terms**: a trivial agent passes 38% of SWE-Lancer without knowing
  airline-ticketing rules; KernelBench overestimates by 31% in absolute
  terms through incomplete fuzz testing; WebArena by 5.2%; CVE-Bench by
  33% in absolute terms, confirmed by cybersecurity experts. **80% of
  benchmarks** fail to acknowledge weaknesses in their own design.
- **A4, benchleaking** — arXiv:2611.21315 (16 November 2026), SII-GAIR.
  *Benchleaking* is the case where a benchmark's own test examples enter
  training data, so that a score reflects recall rather than capability;
  it differs from *benchmaxxing*, which optimises toward a benchmark
  without seeing its test set. Using few-shot continuation on 20
  benchmarks across four public base models: in ERNIE-5.5-Flash-Base,
  **96% of HumanEval** problems leak with their reference implementations
  and **85% of OpenBookQA** questions leak with their answers, against
  **9%** and **none** for DeepSeek-V4-Flash-Base. The **Anti-Hack
  score** — the benchmark recomputed with every leaked example marked
  wrong — costs ERNIE-5.5-Fash-Base **16.6 points**, MiMo-V2.5-Base
  5.0, DeepSeek-V4-Flash-Base 1.5 and Hy3-preview-Base 1.3. In
  post-training, recent audits show an agent stating hidden test
  requirements it was never given in **23%** of its attempts, where its
  predecessor did so in none.
- **A5, saturation** — Akhtar, Reuel, Soni and twenty-seven others,
  arXiv:2602.16763v4 (6 August 2026), the EvalEval Coalition of thirty
  authors. Defines benchmark saturation as the loss of reliable
  discriminative power among top-performing models, operationalises it
  as an uncertainty-aware saturation index derived from leaderboard data,
  and analyses **60** widely used text-based LLM benchmarks using **14**
  properties relating to task design, linguistic scope, data construction
  and accessibility. Nearly half exhibit saturation, with rates increasing
  with age.
- **A6, detection** — Zarzecki, Dubiński and Cygert,
  arXiv:2606.03305v2 (1 July 2026), NASK, Warsaw University of
  Technology and Gdańsk University of Technology. Statistical
  contamination detectors have been validated almost exclusively in
  controlled academic regimes — large homogeneous pre-training corpora,
  transparent single-stage pipelines. Tested against frontier industry
  models, only **201 of 335 (60%)** of detection challenges are solved.
  LLM Dataset Inference produces false positives. The paper concludes
  that statistical detection cannot yet replace transparent data
  provenance.
- **A7, perishable scores** — Gilda and Gilda, arXiv:2607.26191 (28 July
  2026), Meta and DeepThought Solutions. *Trust inflation*: when signals
  of differing reliability are aggregated by averaging, evaluation
  confidence exceeds the reliability of the weakest signal. Evaluation
  scores are treated as epistemic claims with three properties —
  **formality** (human evaluation is stronger evidence than an automated
  metric), **scope** (a result applies to the tested distribution, not
  universally), and **validity windows** (results expire as
  contamination accumulates and distributions shift). Prompt sensitivity
  studies find that minor formatting changes — an enumerator style, a
  reordering of answer choices, whitespace — can swing accuracy by ten
  percentage points or more. Six years of reproducibility studies find
  that most human natural-language-generation evaluations fail to
  reproduce, with original-against-reproduced ranking correlations
  frequently below $\rho = 0.8$. Contamination gives static test sets a
  **shelf life of six to twelve months**. On the public HELM leaderboard,
  across 54 frontier models on ten scenarios, the top five models ranked
  by mean score and by weakest link are **completely disjoint**; the same
  holds on HELM Capabilities v1.0.0 across 22 frontier models on GPQA,
  IFEval, MMLU-Pro, Omni-MATH and WildBench.
- **A8, do not trust the benchmark** — Amin, arXiv:2609.23201 (19
  September 2026), a perspective paper. Five connected limitations of
  general LLM rankings: differences between evaluated and publicly
  available systems; commercial incentives and dependencies in external
  evaluation; saturation, defective tests and contamination; models
  exploiting scoring procedures; and the limited relevance of general
  scores to a user's actual tasks.
- **C1, the survey** — Sheikhi and others, *Beyond the Leaderboard: A
  Survey of the Science of Evaluation, Benchmarking, and Methodologies for
  Large Language Models*, Oulu repository, 2026, VOLUME 14. The field is
  "grappling with an evaluation crisis". Three pathologies: **saturation**,
  **contamination**, and **irrelevance**. Proposes a *Benchmark
  Lifecycle* framework covering design, validation, deployment, monitoring
  and retirement of evaluation instruments.

---

## 3. The chapters you are writing

Each brief gives the title, the label, the chapter number, and the
material. Where a brief mentions a figure, write the marker comment and
a sentence that refers to it in prose.

### Part III — The Scaffold

**Chapter 12** — *A Leaderboard Entry Is a Pair* — `\label{ch:pair}`
The unit of a leaderboard row is not a model; it is a model–scaffold
pair, where the scaffold is the agent loop, tool set, retrieval and
control policy that drives the model. The leaderboard displays neither
factor as such. Open with the five repeat submissions of one pair
scoring 198, 277 and 314 — a scaffold that moved between two submission
dates. Then the decomposition: 34 scaffolds, 30 models, 55 occupied
cells, five holding more than one submission, from 134 submissions of
which 61 carry a usable model tag. Show how the tags are inconsistent and
what hand-normalising them costs. End on the claim that a benchmark
cannot license a model comparison when it does not record what was
compared in machine-readable form.

**Chapter 13** — *Twenty-Nine Points and Eight Point Eight* —
`\label{ch:ranges}`
Hold the model fixed and the scaffold range is larger than the entire
leaderboard. The numbers: 29.8 pp across nine scaffolds of one model
against a top-thirty spread of 8.8 pp; 15.6 pp median within-model; 12.0
pp median within-scaffold; the 2.9× ratio against the replication floor
of 5.4 pp. Make the point carefully: this is not a claim that scaffolds
matter more than models. It is a claim that the leaderboard cannot
distinguish them. Include the additive fit, its $R^2 = 0.989$, the
37.6 pp against 47.9 pp, and the caveat that these are observational
associations on a sparse core with team effort and co-optimisation
confounded.

**Chapter 14** — *A Scaffold Is a Moving Target* — `\label{ch:moving}`
The five cells holding repeat submissions of the same pair on different
dates, with ranges of 13, 15, 27, 41 and 116 instances. The largest
case in detail. What it means for replication: a score is a
measurement of a system at a date, and the system includes the loop, the
tool set and the harness. Include the strongest single sentence in the
book — that a leaderboard entry is a snapshot of a configuration, and
that the configuration is not in the record.

**Chapter 15** — *The Ordering Reverses* — `\label{ch:interaction}`
The interaction analysis. epam-ai-run leads sweagent by 95 instances at
one model and 51 at another; agentless against epam-ai-run reverses sign
between two models, an interaction of −75.5 instances (−15.1 pp) with
adjusted $p < 0.001$; autocoderover against epam-ai-run also reverses,
by −83 instances. Six of nine cell-mean interaction tests remain
significant after Holm. Explain the method: a paired
difference-in-differences, $\delta(m) = \mathrm{score}(s_1, m) -
\mathrm{score}(s_2, m)$, with the interaction $\delta(m_1) -
\delta(m_2)$, bootstrapped over the 500 instances.

**Chapter 16** — *No Fixed Correction* — `\label{ch:correction}`
Why the reversals mean that no single scaffold adjustment can recover a
model ranking: the scaffold's effect is model-dependent, so the
correction you would need for one model is wrong for another. Set out
what a leaderboard would have to record to be correctable: model
identifier, scaffold identifier, harness version, date, and the
per-instance verdicts. Make the case that this is a small, cheap change
to a thing that already exists in machine-readable form, and that the
field has not made it. Include the four-question structure of the
audit protocol's step (1) and step (5).

### Part IV — The Maintainer's Confession

**Chapter 17** — *The Benchmark Retires Itself* — `\label{ch:retire}`
The centrepiece. February 2026: the 74.9% to 80.9% slowdown in six
months; the question OpenAI asked; the audit of the 138 problems o3
failed across 64 runs, each reviewed by six or more engineers with
re-verification; 59.4% materially defective and 35.5% with strict tests.
The scene is OpenAI telling the industry to stop using a benchmark that
OpenAI itself built. Give the audit methodology its own weight: what
was chosen for audit and why, what "consistent" meant, and the fact that
the audited subset is by construction the hard tail.

**Chapter 18** — *Four Ways to Break a Task* — `\label{ch:fourways}`
The four categories, and what each does to a score. Overly strict tests
that enforce implementation details not specified in the prompt.
Underspecified prompts that omit requirements the hidden tests enforce.
Low-coverage tests that let incomplete fixes pass. Misleading prompts
that contradict what the tests require. Build the taxonomy out of the
evidence: OpenAI's own four categories from the SWE-bench Pro audit, the
38.3% and 61.1% figures from the 2024 curation, and the ABA finding
that over 25.7% of tasks across 168 benchmarks carry critical issues
and that filtering them shifts rankings.

**Chapter 19** — *The Gold Patch* — `\label{ch:goldpatch}`
Contamination, specifically. The gold patch is the human-written fix
that serves as the ground truth; SWE-bench's problems come from public
repositories that model providers train on. OpenAI's finding that all
frontier models tested could reproduce the gold patch or verbatim
problem-statement specifics. The mechanism: exposure gives the model the
information it needs to pass the underspecified tests. Then the wider
measurement — benchleaking in base models, the Anti-Hack score, and the
23% of agent attempts stating hidden test requirements. Be careful to
separate *training on the solutions* from *benchmaxxing*, which optimises
toward a benchmark without seeing its test set.

**Chapter 20** — *The Successor Has the Same Problem* — `\label{ch:successor}`
July 2026: SWE-bench Pro, 731 tasks, 23.3% to 80.3% in eight months.
The 286 flagged, 200 (27.4%) by pipeline, 249 (34.1%) by humans, ~30%
estimate. The method in detail, because it is the part that generalises:
the pipeline reads model attempts, task metadata and failure traces;
investigator agents with repository access; five engineers per task;
escalation. The 74% reviewer overlap, and the finding that human
reviewers were more likely to mark a task broken than the agents were.
The lesson: this is not a curation failure that better curation would
have prevented. It is a property of the task.

**Chapter 21** — *Passing Without Solving* — `\label{ch:lucky}`
Lucky passes. Agents that pass an evaluation without producing a correct
patch: 7.7% of Lite and 5.2% of Verified. The lucky-pass problem
(AgentLens). The scale of mis-estimation across benchmarks: up to 100% in
relative terms; SWE-Lancer at 38% with a trivial agent; KernelBench at
+31% absolute; CVE-Bench at +33% absolute. What a benchmark would need
in order to detect this, and why most cannot. Make the connection to the
first chapters explicit: a defective task and a lucky pass are both
cases where the score reports something other than what it claims.

### Part V — The Instrument

**Chapter 22** — *Sixty Benchmarks, Half of Them Done* —
`\label{ch:saturation}`
The saturation study: the definition, the index, the 60 benchmarks and 14
properties, nearly half saturated, rates increasing with age. What
saturation means mechanically — the spread between the top models
shrinks until it is smaller than the noise. Draw the thread to Chapter 7:
saturation is the condition under which the effective size collapses.
Note the Math-500 row of the paper's table: released March 2021, SOTA
now 99.2%, flagged for contamination.

**Chapter 23** — *Can You Even Tell?* — `\label{ch:detection}`
The reliability gap: 201 of 335 detection challenges solved. The false
positives from LLM Dataset Inference. The asymmetry — detection methods
validated in controlled academic regimes fail on frontier industry
models. The conclusion the paper draws: statistical detection cannot
replace transparent data provenance. Explain what "data provenance"
means operationally, and why it is a design requirement rather than a
detection method.

**Chapter 24** — *Perishable Scores* — `\label{ch:perishable}`
The shelf life of six to twelve months. The three properties: formality,
scope, validity window. Trust inflation, and the HELM result: across 22
frontier models on five scenarios, the mean ranking and the weakest-link
ranking are completely disjoint. Prompt sensitivity of ten percentage
points from formatting alone. The reproducibility literature, with
correlations frequently below $\rho = 0.8$.

**Chapter 25** — *What the Field's Own Accounting Says* —
`\label{ch:survey}`
The Oulu survey: the evaluation crisis, the three pathologies, the
Benchmark Lifecycle framework. Use it as the field's own statement that
the problem is structural and not a matter of a few broken benchmarks.

**Chapter 26** — *What to Do Instead* — `\label{ch:instead}`
What the evidence supports: live benchmarks with continuously refreshed
items; task-set size design and the resolution arithmetic; the five-step
audit protocol; reporting comparison-set-specific resolution and
model–scaffold provenance rather than aggregate gaps; decontamination
reports for every base model, as the benchleaking paper calls for;
effective comparison size and the nesting coefficient reported alongside
any score; and score expiry dates. Be practical and specific.

**Chapter 27** — *What Remains Open* — `\label{ch:open}`
The honest list. Non-rejection is not equivalence, and no amount of
sample size fixes a task whose tests are wrong. The detection problem
is unsolved. The contamination rate of frontier models is unknown and
unknowable from the outside. The scaffold's contribution is confounded
with team effort and co-optimisation. The benchmark's own retreat
suggests the problem may be structural. And a closing statement of what
the audit does establish: the artefact can be audited, the audit
reproduces, and the numbers do not support the ordering they are used to
support.

---

## 4. What to hand back

Write the chapter files directly into `source/chapters/` in the
repository at `/workspace/ai-book/`. Create no other files. Do not
modify the preamble, the front matter, the back matter or the build.

When you are done, reply with the list of files you wrote and, for each,
any figure or number you could not source from the brief and wanted to
ask about. Do not ask permission to start; begin immediately.
