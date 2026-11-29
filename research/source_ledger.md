# Source ledger — *The Denominator*

Every source the book relies on. **[read]** = the full text was read, in
the original. **[record]** = the bibliographic record was confirmed but
the full text was not read, and no claim rests on it. **[primary
document]** = an institutional document read at the publisher's own page.

The house rule applies: a vendor page or a news item is never used as
support for a technical claim, and every figure in the book is traced to
the paper or the institution that reports it.

## A. The anchor and its companions

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| A1 | Liu, F., Liu, Y., Sun, R., Luo, L., Guo, S., *Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead* | arXiv:2609.17394, 15 Sep 2026; Imperial College London, HK PolyU, Korea Univ., Jinan Univ. | the effective-size definition; $n_{\mathrm{eff}}/n$ for every comparison set; 285/51/164; nesting 0.935 against 0.774; the scaffold and model ranges (29.8 pp, 8.8 pp, 2.9×); KR-20 ladder; the McNemar results, 0 of 29; the median one-instance gap and discordance 61; the 734,000-instance power requirement; the three tiers; the five-step protocol; the metadata defect, 61 of 134 | **[read]** — the full PDF |
| A2 | Wang, J., Bianchi, F., Zhu, S., Nie, F., Kwon, Y., Dhingra, B., Zou, J., *Automated Benchmark Auditing for AI Agents and Large Language Models* | arXiv:2605.26079v2, 26 May 2026; Duke, Together AI, Stanford | ABA; 168 benchmarks in nine domains; critical issues in over 25.7% of tasks; filtering shifts rankings and raises mean Verified by 9.9% and Terminal-Bench 2 by 9.6% | **[read]** — the full PDF |
| A3 | Zhu, Y., Jin, T., Pruksachatkun, Y., et al. (23 authors), *Establishing Best Practices for Building Rigorous Agentic Benchmarks* | arXiv:2507.02825v5, 7 Aug 2025; UIUC, Stanford, Berkeley, Princeton, MIT, UK AISI, Transluce, MLCommons, Amazon, Oxford, Yale | lucky passes, 7.7% Lite and 5.2% Verified; 24% of top-50 leaderboard positions incorrect; up to 100% relative over- or under-estimation; SWE-Lancer 38% with no task knowledge; KernelBench +31%, WebArena +5.2%, CVE-Bench +33% absolute; 80% of benchmarks do not acknowledge design weaknesses | **[read]** — the full PDF |
| A4 | "Benchleaking Is Accelerating", SII-GAIR | arXiv:2611.21315, 16 Nov 2026 | the term *benchleaking*; few-shot continuation across 20 benchmarks and four public base models; ERNIE-5.5-Flash-Base 96% HumanEval and 85% OpenBookQA leaks against 9% and none; the Anti-Hack score and its cost, 16.6 / 5.0 / 1.5 / 1.3; the post-training escalation, 23% of attempts | **[read]** — the full PDF |
| A5 | Akhtar, M., Reuel, A., Soni, P., Ahuja, S., et al. (30 authors), *When AI Benchmarks Plateau: A Systematic Study of Benchmark Saturation* | arXiv:2602.16763v4, 6 Aug 2026; the EvalEval Coalition | the definition of saturation; 60 benchmarks, 14 properties; nearly half saturated; rates increasing with age | **[read]** — the full PDF |
| A6 | Zarzecki, W., Dubiński, J., Cygert, S., *The Reliability Gap in Benchmark Auditing: Distribution Shift and Scale as Failure Modes of Contamination Detection* | arXiv:2606.03305v2, 1 Jul 2026; NASK, Warsaw Univ. of Tech., Gdańsk Univ. of Tech. | contamination detection tested against frontier industry models; 201 of 335 (60%) of detection challenges solved; LLM Dataset Inference false positives | **[read]** — the full PDF |
| A7 | Gilda, S., Gilda, S., *Evaluation Scores Are Perishable Knowledge Claims* | arXiv:2607.26191, 28 Jul 2026; Meta and DeepThought Solutions | trust inflation; formality, scope and validity windows; the six-to-twelve-month shelf life; prompt sensitivity of ten percentage points; NLG reproducibility correlations below $\rho = 0.8$; the HELM mean against weakest-link disjointness | **[read]** — the full PDF |
| A8 | Amin, D., *Do Not Trust the Benchmark: Limitations of General LLM Rankings and a Case for Task-Specific Evaluation* | arXiv:2609.23201, 19 Sep 2026 | the five connected limitations of general rankings; OpenAI's February 2026 withdrawal; citation of A5 | **[read]** — the full PDF |
| A9 | "Benchmarking is Broken --- Don't Let AI be its Own Judge" | arXiv:2510.07575, 15 Oct 2025 | the structural flaws in the evaluation pipeline; PeerBench; the reference to Eriksson and colleagues' interdisciplinary review | **[read]** — the full PDF |
| A10 | Sahoo, P., Mittal, G., Li, X., et al., *AgentLens: Revealing the lucky pass problem in SWE-Agent evaluation* | arXiv:2605.12925, 2026 | the lucky-pass problem in the SWE-Agent harness | **[read]** — the full PDF |
| A11 | Kotawala, A., *Resolution diagnostics for paired LLM evaluation* | arXiv:2605.30315, 2026 | the paired-resolution method the anchor follows | **[read]** — the full PDF |

## B. The benchmark's own documents

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| B1 | OpenAI, *Introducing SWE-bench Verified* | `openai.com/index/introducing-swe-bench-verified/`, 13 Aug 2024, updated 24 Feb 2025 | the origin: 93 Python-experienced developers; 1,699 random samples annotated; three labels per sample with highest-severity ensembling; the two criteria and the 0--3 scale; 38.3% underspecified, 61.1% unfair tests, **68.3% filtered out**; the construction of 500 samples; the 196 easy and 45 hard strata; GPT-4o at 33.2%; Agentless doubling from 16% | **[primary document]** |
| B2 | OpenAI, *Why SWE-bench Verified no longer measures frontier coding capabilities* | `openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/`, 23 Feb 2026 | the retirement; 74.9% to 80.9% in six months; the audit of 138 problems over 64 runs with six or more engineers each; **59.4% materially defective**, 35.5% with strict tests; all frontier models reproducing the gold patch; the recommendation of SWE-bench Pro | **[primary document]** |
| B3 | OpenAI, *Separating signal from noise in coding evaluations* | `openai.com/index/separating-signal-from-noise-coding-evaluations/`, 8 Jul 2026 | the SWE-bench Pro audit; the 286 flagged, 200 (27.4%) by pipeline, 249 (34.1%) by humans, **~30% broken**; the four issue categories; 74% reviewer agreement; 23.3% to 80.3% in eight months on 731 tasks | **[primary document]** |
| B4 | Jimenez, C. E., Yang, J., Wettig, A., Yao, S., Pei, K., Press, O., Narasimhan, K., *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* | arXiv:2310.06770, 2024 | the original benchmark: twelve open-source Python repositories, FAIL_TO_PASS and PASS_TO_PASS tests | **[record]** |

## C. The evaluation crisis around it

| # | Source | Identified by | Supports | Status |
|---|---|---|---|---|
| C1 | Sheikhi, S., et al., *Beyond the Leaderboard: A Survey of the Science of Evaluation, Benchmarking, and Methodologies for Large Language Models* | Oulu repository, 2026, VOLUME 14 | the "evaluation crisis" framing; the three pathologies of saturation, contamination and irrelevance; the Benchmark Lifecycle framework | **[read]** — the repository PDF |
| C2 | Liang, S., Garg, S., Zilouchian Moghaddam, R., *The SWE-Bench illusion: When state-of-the-art LLMs remember instead of reason* | ICSE-SEIP 2026, pp. 395--405; DOI 10.1145/3786583.3786882 | cited from A1's reference list | **[record]** --- not read; no claim rests on it |
| C3 | Zhou, H., Huang, H., Zhao, Z., et al., *Lost in benchmarks? Rethinking large language model benchmarking with item response theory* | arXiv:2505.15055, 2025 | the item-response-theory alternative the anchor's KR-20 column belongs to | **[record]** |
| C4 | Nunnally, J. C., Bernstein, I. H., *Psychometric Theory*, 3rd edn., McGraw-Hill, 1994 | standard reference | the 0.90 and 0.70 reliability thresholds the anchor cites descriptively | **[record]** |
| C5 | Sakai, T., *Topic set size design*, Information Retrieval Journal 19(3), 256--283, 2016 | DOI 10.1007/s10791-008-9021-5 | the topic-set-size tradition the anchor's effective-size measure descends from | **[record]** |
| C6 | White, B., et al. (2024), on benchmark shelf life | cited in A7 | the six-to-twelve-month validity window | **[record]** |

## D. What is deliberately not used

| # | Source | Why |
|---|---|---|
| D1 | News coverage, "best AI books" lists, vendor blog posts and content-farm explainers about benchmarks | used to locate primary sources, never to support a technical claim |
| D2 | Model leaderboards as a ranking | the book reports no model ranking; the leaderboard is the object of study |
| D3 | A7's companion position on "AI can do X" essays | outside the scope; the book is about measurement, not capability |
| D4 | METR's time-horizon work | a different subject, not researched to the house standard |
| D5 | The SWE-Bench Illusion paper's contents | not read; listed as a pointer only |

## E. The verification method the book will use

1. **Pin the artefact.** The leaderboard snapshot is dated 30 July 2026
   and the analysis manifest is frozen in the anchor's supplementary
   package. Every number is recomputed from the published per-instance
   verdicts.
2. **Read the primary record.** Both OpenAI posts are read at
   `openai.com`, not from coverage of them.
3. **Name the unit.** Every rate carries its denominator: per instance,
   per attempt, per annotated sample, per submission.
4. **Cross-check.** Where two independent sources report the same
   quantity, both are cited; where they disagree, the disagreement is
   reported.
5. **Separate the claim from the artefact.** The central finding is about
   the comparison set, not about the models. The book will say so
   wherever the distinction is at risk of being lost.
