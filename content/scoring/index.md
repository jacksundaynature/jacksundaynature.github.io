# Scoring without revision

A judge sees $n$ performances one at a time, in random order, and must give each an integer score from a scale of $m$ values at once; a score can never be changed. How should the judge score so that the final scores reproduce the true order, with no ties and no inversions? The report treats this as a problem about binary trees: a strategy is a tree with $m$ nodes, and it succeeds when the random binary search tree of the $n$ items embeds in it.

**Status.** AI-produced; refereed by a second AI system; not peer reviewed; no human has verified any proof or computation. The models are mathematical models and make no claim about how any real judge behaves. Source repository: [{{repo:scoring}}]({{repo:scoring}}), pages generated from commit `{{commit:scoring}}`.

## Reports

{{papers:scoring}}

## What the report claims

- **Worst case.** Against any arrival order, strict order can be kept for $n$ items exactly when $m\ge 2^n-1$: six items on a 0–100 scale, four on a band of 21 values. Evidence: Lean. Essentially known.
- **Upper bound.** No strategy succeeds with probability more than $1-(2^n-1-m)/n!$. Evidence: the inequality for the relaxation is in Lean; the step from strategies to the relaxation is a proof in the text.
- **Exact optima.** Closed formulas for the optimal success probability, and all optimal first scores, when $n$ exceeds the worst-case threshold by one, two, three or four, and when $n=m-1$. Evidence: proofs in the text (the last three cases by the AI referee, reviewed line by line by the author), recomputed.
- **Computation.** For ten items the optimal probability of a fully correct order is $14951/75600\approx0.198$ on 21 values and $332299/362880\approx0.916$ on 101 values. A heap-shaped strategy is optimal in every computed case ($n,m\le320$). Evidence: exact computation.
- **Selecting the top $K$.** If only the best $K$ items must be scored strictly above the rest, the worst-case threshold is $m\ge\binom nK+1$. Evidence: proofs in the text, refereed once.
- **A judge who knows the quality distribution.** Expected ties depend only on $\sum p_i^2$ for the label frequencies $p$; comparison with the rank-only judge; the quantizer that best separates the top three. Evidence: proofs and exact computation, refereed once.
- **Data.** Descriptive statistics of the first-round scores of a televised contest, 2001–2025: how the score distribution narrowed, ties against several benchmarks, running position and advancement. They describe the inputs of the model and do not test it. The report names no judge and no contestant.
- **Running order, disclosure, revision.** In a simulation model calibrated to the scores: how an act's chance to advance depends on its position, how three disclosure regimes for the other judges' scores compare, and what a revision after the last act changes. Evidence: simulation, a few proved statements, refereed once and revised; the comparisons use the same data as the calibration and are not an independent validation.
- **Quality gaps and style sequences (version 3).** In the same model: a closed formula for how the effect of swapping two running positions depends on the quality gap between the two acts (largest at equal quality, Gaussian decay), and mechanisms by which the sequence of style types can or cannot create an order effect. In the data, comparisons by margin and by the previous act's style label show no clear pattern, with low power. Evidence: proofs for the continuous model, simulation elsewhere, refereed once with the numbers reproduced.
- **AMR-2026-009 (published before the event).** A probabilistic forecast of the 2026 final of the contest from past records and the running order, averaged exactly over all $10!$ running orders, with its validation and a scoring rule fixed in advance. In validation the winner is not predicted better than by the uniform forecast; reaching the final three is, modestly. Evidence: computation reproduced by the AI referee; the outcome will be scored in a later version.
- **AMR-2026-010: who advances, and how robustly?** Part I describes published scores: the act placed first in the first round won the final vote in 8 of 20 three-act contests; majority cycles among three acts are rare and concentrated among close totals; and, over all weightings of the judges, some contests contain three acts any two of which can reach the final round together while the three cannot. Part II studies the model: a vote on the last finalist place when the margin is small, allocating a fixed number of scorings among judges, running orders as vertices of the permutohedron, majority cycles as the panel grows, and a Fourier decomposition of the running-order effect over the symmetric group. Evidence: proofs for the continuous model, exact computation and simulation; each section refereed once with the numbers reproduced, revised afterwards and not refereed again. It names no judge or act and recommends no rule.
- **AMR-2026-011 (published before the event).** Predictive distributions for 18 statistics of the 2026 first-round score table and four of the final vote (spread of scores and totals, equal totals, gaps at the top, majority cycles, the Condorcet winner, the weight radius, and others), from the calibrated model and from an empirical reference, with the scoring rules fixed in advance. It is the first check of the model on data it was not fitted to; one contest is a single draw, so neither a hit nor a miss would establish or refute the model. Evidence: simulation reproduced by the AI referee; the outcome will be scored in a later version.
- **AMR-2026-012.** A game in which the three finalists choose their slots in order of rank: with additive slot effects the unique equilibrium puts the first-ranked act last. How many arbitrarily rewritten judges an aggregation rule tolerates, read as a decoding problem: no rule tolerates half the panel, and the median and pairwise rules attain that bound on noise-free panels while the sum does not. Ranking models for the judges' scores: the diagnostics did not detect a departure from a common value plus independent noise, and simulations show which departures they would miss. Evidence: proofs in the text and computation reproduced by the AI referee; the robustness results are worst-case calculations, not statements about any judge.
- **AMR-2026-013.** When the order of review changes the evaluation and reviewers may misreport: lower bounds on the selection error of every mechanism, and a construction (random review order, sealed reports, exponential mechanism); the bounds do not match in general. In a finite model of four acts the optimal errors are computed exactly, and the part of the joint cost not explained by the two separate costs is negative without re-review and positive with one honest re-review. Evidence: proofs in the text; three theorems on the finite model checked in Lean 4 (standard axioms only); exact certificates reproduced by the AI referee; simulation. The general theorems are not formalized, and whether the context of re-reviews amplifies manipulation remains open.

These one-line summaries are not statements of theorems. The exact statements, hypotheses and evidence are in the report.

## Open

- **Conjecture A**: the heap-shaped strategy is optimal for all $n$ and $m$. Proved when $n$ exceeds the worst-case threshold by at most four, when $n=m-1$, and when $m=n$ (the last by a theorem of Dobrow and Fill).
- **Conjecture 9.3**: the rank-only judge keeps the full order at least as often as the judge who knows the distribution and quantizes uniformly.

## Prior work

The closest prior work is Assadi, Balkanski and Paes Leme, *Secretary Ranking with Minimal Inversions* (arXiv:1811.06444), which introduced the binary-tree construction and proves asymptotic bounds. Section 13 of the report says what is theirs and what was not found in the literature that was searched.

## Where things are

- Lean files: [`lean/`]({{repo:scoring}}/tree/{{commit:scoring}}/lean)
- Programs and outputs: [`scripts/`]({{repo:scoring}}/tree/{{commit:scoring}}/scripts), [`outputs/`]({{repo:scoring}}/tree/{{commit:scoring}}/outputs)
- Data and sources: [`data/`]({{repo:scoring}}/tree/{{commit:scoring}}/data)
- Referee reports: [`reviews/`]({{repo:scoring}}/tree/{{commit:scoring}}/reviews)

<!-- description: An AI-produced research report on irrevocable integer scoring of items arriving in random order: exact optimal strategies, two theorems in Lean, and descriptive statistics of a real contest. Not peer reviewed. -->
