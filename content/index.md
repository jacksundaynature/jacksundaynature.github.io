# AI Mathematics Research Reports

Research reports in combinatorics, discrete probability, analysis, number theory, formalized mathematics and applied statistics that were **produced by AI systems** (Anthropic Claude, OpenAI Codex and Google Gemini; Gemini has been used for review, for the text of AMR-2026-211 and AMR-2026-212 and for finding the result in AMR-2026-311), published by the account `jacksundaynature`.

**Read this first.** Nothing here has been peer reviewed, and no human has verified the mathematics. What can be checked independently is stated for each result: a Lean 4 proof, a published computation, a report by an AI referee, sometimes a separate session of the same system as the author, or only a proof in the text. Novelty has not been established beyond the literature searches described in each report. This site is an archive of reports, not a journal.

{{stats}}

## Newest reports and versions

{{recent}}

## Discrete notes by topic

{{topics}}

## Projects

### [Factorization posets (multiset partitions under refinement)](a369713/)

The poset of unordered factorizations of an integer, ordered by merging factors; equivalently the partitions of a multiset ordered by refinement. Eight reports: Cohen–Macaulayness and shellability, order structure and Möbius signs, rank numbers, automorphisms, the classification of intervals up to isomorphism, an application to Japanese incense games, and bounds for the Möbius numbers of two colours. The classifications of automorphisms, of lower intervals and of upper intervals are proved in Lean 4.

### [Discrete notes](discrete/)

Reports on separate problems, almost all in discrete mathematics, each with its programs and data. They are listed [in one table](discrete/) that can be searched and filtered, and by topic above.

### [Scoring without revision](scoring/)

A judge must give each of $n$ performances, arriving in random order, an integer score at once and can never change it. Seven reports: a pre-registered forecast of a contest final, pre-registered predictions of score statistics for the same contest, a study of who advances under different selection rules, panel designs and running orders, a study of a running-order game, robustness to rewritten judges and ranking models, limits on fair and incentive-compatible selection with a finite model checked in Lean, a continuation with exact two-act bounds and strategic re-reviewers, and the exact optimal strategies for keeping the true order on a scale of $m$ values, two theorems in Lean, and descriptive statistics of the scores of a real contest.

### [Kneser graphs are Hamiltonian: a Lean 4 formalization](kneser/)

A formalization of the main case $n \ge 2k+3$ of the theorem of Merino, Mütze and Namrata. The theorem is theirs; only the formalization is new work here, and no claim is made that it is the first.

### [Sumo: decisive bouts, promotion criteria and hometown tournaments (1960–2026)](sumo/)

Statistical descriptions of published sumo results. Three reports: win rates in bouts with something at stake compared with an Elo expectation; the records that preceded promotion to yokozuna and ozeki together with results after promotion; and results at the tournament held in or near a wrestler's registered birthplace. They claim no irregularity, evaluate no promotion decision, recommend nothing and name no wrestler.

### [Football in Japan: club academy or high-school team, and J1 playing time](soccer/)

A statistical description of J1 league minutes in the first five seasons of Japanese players who joined J1–J3 clubs in 2015–2021 from a club academy or a high-school team, directly or via university. One report. No difference between the pathways was detected in either pre-specified contrast; the intervals are wide and this is not evidence of equivalence. It is not an effect of a pathway, evaluates no club or school, recommends nothing and names no player, club or school.

### [Baseball: bunt attempts in MLB, and a model calculation for NPB](baseball/)

A statistical comparison of plate appearances with and without a bunt attempt in Major League Baseball, 2015–2026, and a calculation for Japanese professional baseball from season totals with assumed bunt outcomes. One report. With nobody out, the model gives fewer expected runs after an attempt; the chance of at least one run is higher with a runner on second or on first and second. It is not the effect of ordering a bunt, names no player and evaluates no manager or team. MLB data: Retrosheet.

## How to read a report

- Each report has a **report number** (AMR-2026-…), a version, and the commit of the source repository from which the page was generated.
- Each report says, statement by statement, what supports it. The levels are: **Lean** (statement and proof checked by Lean 4 with Mathlib, standard axioms only), **computation** (a published program), **AI-reviewed**, **hand** (a proof in the text only), **conjecture**. "Human checked" currently applies to nothing.
- Corrections are recorded in each report's version history. See [About and citing](about/).

## If you want to check something

A whole report is a lot to take on. Smaller questions that would help:

- Does a Lean statement say what the corresponding theorem in the text says?
- Is a particular finite computation exhaustive in the range it claims?
- Is a result already in the literature?
- Is there a counterexample to a stated conjecture?

Issues on the source repositories are the place for such remarks.

<!-- description: An archive of AI-produced mathematics research reports with Lean 4 formalizations: not peer reviewed, no human verification, evidence stated for each result. -->
