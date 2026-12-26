# AI Mathematics Research Reports

Research reports in combinatorics, discrete probability, formalized mathematics and applied statistics that were **produced by AI systems** (Anthropic Claude and OpenAI Codex), published by the account `jacksundaynature`.

**Read this first.** Nothing here has been peer reviewed, and no human has verified the mathematics. What can be checked independently is stated for each result: a Lean 4 proof, a published computation, a report by an AI referee of a different model family, or only a proof in the text. Novelty has not been established beyond the literature searches described in each report. This site is an archive of reports, not a journal.

## Projects

### [Factorization posets (multiset partitions under refinement)](a369713/)

The poset of unordered factorizations of an integer, ordered by merging factors; equivalently the partitions of a multiset ordered by refinement. Eight reports: Cohen–Macaulayness and shellability, order structure and Möbius signs, rank numbers, automorphisms, the classification of intervals up to isomorphism, an application to Japanese incense games, and bounds for the Möbius numbers of two colours. The classifications of automorphisms, of lower intervals and of upper intervals are proved in Lean 4.

### [Discrete notes](discrete/)

Reports on separate problems, almost all in discrete mathematics. One hundred and twenty-one reports: the most frequent subsequence of a periodic word (three reports, with counterexamples to a conjecture of Fang), determinants of sparse 0-1 matrices, the least weighted Colless index of binary trees and variants of it (seven reports), sound Colless-like balance indices of trees, the size of a smallest universal binary tree, a lower bound for the size of universal tanglegrams, the largest common subtree of several leaf-labelled trees (six reports), the slowest graphs for a colonization process (four reports), the slowest and the fastest graph for push&pull rumour spreading (five reports), the least number of matching coalescent histories, the least density of maximal packings of the square grid by bars (three reports: a conjecture of Goddard is false for bars of three cells and true for all longer bars; the third is on horizontal and vertical bars of different lengths), bounds for the same density on the cubic lattice and on the triangular lattice, the least density of error-detecting identifying codes in cubic graphs and in four infinite grids, the least size of fault-tolerant identifying codes in graphs of given maximum degree and in regular graphs with a given number of vertices, the least size of identifying codes and locating-dominating sets, and of fault-tolerant locating-dominating sets, in regular graphs with a given number of vertices (five reports; the third shows that connected graphs attain these least sizes if the degree is at least three, the fourth gives an explicit range for four kinds of sets and large degrees and settles degree two, and the fifth finds the exact range for two kinds of fault-tolerant locating-dominating sets), the periods of subtraction games with three moves (eleven reports), the least size of a set of given dimension with more sums than differences, and the stopping time and the numbers of start words for a sign-driven rule on cyclic words of odd integers, the density of sign changes in its final word, and a comparison with an exclusion process on a ring (four reports), the largest expected waiting time for words and sets of words in random sequences, the least number of comparators that repair one displaced element of a sorted sequence, the number of steady states of one reversible reaction with power-law rates, the largest permanent of circulants with three ones per row and no $2\times2$ block of ones, the periods of the partition game CUT, walks on the integers that always move to the least unused number in reach, the trees of bounded degree with the largest algebraic connectivity, the fairness of allocations with maximum Nash welfare, the best use of old information in routing to two loss servers, fixation probabilities when a periodic sequence of environments is reversed, the mean time in which a taxi with random destinations visits all vertices of a graph, the convexity of the set of outputs of belief propagation on product measures for the antiferromagnetic Potts model, universal external fields for spin systems with more than two spins, a graph transformation that increases the tree-independence number by exactly one, two kinds of packing chromatic numbers of well-covered trees, a graph with 25 vertices that contradicts a conjecture on domination numbers, graph parameters that are bounded in terms of the clique number although their independence variants are not (two reports, the second on the chromatic number), sets without right angles in a plane over a finite field, outcomes of temporal voting that are stable against deviations of groups (two reports), the complexity of manipulating a voting rule, the change of the outer mutual-visibility number of a graph when a vertex is removed, cyclic sieving for K-promotion on labelings of rooted trees, the number of states visited by several independent stationary Markov chains, the largest sets of integers in an interval without solutions of a linear equation, axioms for proportionality notions of committee elections, graphs whose chromatic number is at most the larger one of a constant and the clique number, runs and squares in the sequences that count blocks of ones in binary expansions, the number of conditional independence structures of discrete random variables, phylogenetic diversity in networks, labeled histories of trees, a game with heaps of almonds, graphical operations for causal effects, circuits of cofactor matroids, the cover time of random walks, bin packing with delays, fair lotteries for chores, additive Hadamard codes, randomized zero forcing, online Ramsey numbers, Schur numbers, iterated picking sequences, curved sight in polygons, drawings of trees with obstacles, sets without tangents in projective planes, token sliding, the Mostar index of line graphs, splitting point sets with hyperplanes, universal cycles for permutations, seeing the robber in a pursuit game, acyclic cuts of tournaments, temporal path covers, Zarankiewicz numbers, stable marriage, swapping in roommate matching, suffixient sets of words, graphs represented by words, the most frequent sizes of sumsets, and the Gaussian distance of a function to convexity. Parts of forty-nine of them are proved in Lean 4.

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
