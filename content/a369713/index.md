# Factorization posets

For a positive integer $N$, take the unordered factorizations of $N$ into factors larger than one, ordered by merging factors. Writing $N=\prod_i p_i^{\lambda_i}$, this is the poset $V_\lambda$ of partitions of the multiset with multiplicities $\lambda$, ordered by refinement. For $\lambda=(1^n)$ it is the partition lattice, and for $\lambda=(n)$ it is the refinement order on the partitions of the integer $n$. The project started from the Möbius numbers of these posets (OEIS A369713).

**Status.** AI-produced; not peer reviewed; no human has verified any proof, computation or formalization. Source repository: [{{repo:a369713}}]({{repo:a369713}}), pages generated from commit `{{commit:a369713}}`.

## Reports

{{papers:a369713}}

## What the reports claim

- **AMR-2026-001.** A classification of the shapes $\lambda$ for which $V_\lambda$ is Cohen–Macaulay or shellable. Evidence: proofs in the text and computer-assisted finite cases; only order-theoretic facts are in Lean.
- **AMR-2026-002.** Classifications of latticehood and of the splitting of the characteristic polynomial, the intervals of ranks two and three, and Möbius sign alternation in stated ranges. Evidence: proofs in the text and large computations.
- **AMR-2026-003.** Log-concavity of the rank numbers when at least one prime occurs once, reduced to a condition on a kernel that is certified for stated ranges; a description of the known failures.
- **AMR-2026-004.** Every automorphism of $V_\lambda$ comes from a permutation of primes with equal exponents, except for $\lambda\in\{(2,1),(3,1),(4),(5)\}$; and $V_\lambda$ determines $\lambda$ except $V_{(2)}\cong V_{(1,1)}$. Evidence: Lean.
- **AMR-2026-005.** When two lower intervals $[\hat0,x]$, $[\hat0,y]$ are isomorphic (a normal form and a gluing criterion), and when two upper intervals $[x,\hat1]$, $[y,\hat1]$ are isomorphic. Evidence: Lean for the main theorems; the table in Section 1.3 of the report lists every statement.
- **AMR-2026-006.** General intervals $[x,y]$: a sufficient condition for isomorphism, rigidity results for "sum-free" intervals, one merged group against several, and a conjectured criterion. Evidence: Lean for all theorems except Theorem 4.1 (proof in the text and a finite computation); the conjecture is false as stated (Example 9.20 of version 12); a replacement (Conjecture 9.39) is proved in every rank in version 25 (Theorem 9.84); since version 26 its proof no longer uses the computer-assisted rank-four classification, and it extends beyond sum-free pairs to pairs with "property L" (refereed by AI only, not in Lean).
- **AMR-2026-008.** An application: the Japanese incense games (kumikō) as words on a multiset. Answer counts, the reading of an answer as a factorization, the probabilities of the 52 Genji-kō diagrams, and the most probable diagram. Most of the tools are standard and credited. Evidence: proofs in the text, one AI referee, computations; nothing in Lean.

These one-line summaries are not statements of theorems. The exact statements, hypotheses and evidence are in the reports.

## Open

- **Conjecture 7.1 of AMR-2026-006**: the proposed criterion for two sum-free intervals to be isomorphic. The "if" direction is proved. **The "only if" direction is false as stated** (Example 9.20, version 12, 2026-12-18). The corrected statement, Conjecture 9.22 of that report, is proved for intervals of rank at most three (Theorem 9.27, version 14) and, with computer assistance, of rank four (Theorem 9.30, version 15), but **is false in rank five** (Theorem 9.33, version 16, 2026-12-19). The proposed replacement, Conjecture 9.39 (version 17): isomorphic sum-free intervals have isomorphic diagrams $D\to[W,y]$, was proved step by step in rank at most seven (computer-assisted; versions 20, 22, 23) and **is now proved in every rank** (Theorem 9.84, version 25, 2026-12-23). The proof corrects the "marks" of the diagram one at a time by explicit automorphisms; since version 26 (2026-12-24) it no longer uses the computer-assisted classification in rank four; it still uses results of AMR-2026-005 (whose main theorem is in Lean, while some finite steps there are computer-assisted), was refereed by AI systems only, and is not itself in Lean. Version 26 also extends it to pairs with "property L" (an element of the interval determines its content), and shows that without this property the diagram is not determined (a 4-element example). Which local moves between presentations suffice is still open (version 26 adds moves (N\*) and (R); a single move (N\*) connects the eighteen unconnected classes of rank six and the twenty earlier examples of rank seven; version 27 adds a move (R+), which gives isomorphisms that no move (R) gives; version 28 shows that a move (R) expanding groups of the two simplest shapes on one side only is a single older move (B′); version 29 gives conditions for the same conclusion when both sides are expanded; version 30 gives a criterion that decides whether a given isomorphism is a single move (B′) or a move (R), and a search of all 482 compared pairs of rank seven finds none that only moves (R) outside (N\*) and (B′) connect; version 31 extends the one-sided result to a third shape with units and gives a pair of presentations, of 515,623 families each, that one move (R) joins but no chain of the moves (i)–(iv), (B′), (N\*), (R+) through reduced sum-free presentations joins, so (R) cannot be left out; version 32 gives a pair with isomorphic diagrams that no chain of all these moves, (R) and (R+) included, joins, so the list of moves proposed so far does not suffice, and a new move (L) that joins it; whether (L) suffices is open): A new move between presentations that preserves the diagram is given in version 22, together with an interval of rank six whose presentations this and the earlier moves do not connect.
- The Möbius numbers themselves (the sign and size questions behind OEIS A369713) are open in general; partial results, data and negative results are in the [repository README]({{repo:a369713}}#readme).

## Where things are

- Lean files: [`lean/`]({{repo:a369713}}/tree/{{commit:a369713}}/lean)
- Programs: [`scripts/`]({{repo:a369713}}/tree/{{commit:a369713}}/scripts)
- Reports of the AI referees: [`reviews/`]({{repo:a369713}}/tree/{{commit:a369713}}/reviews)
- Negative results and counterexamples: [`negative_results.md`]({{repo:a369713}}/blob/{{commit:a369713}}/negative_results.md), [`counterexamples.md`]({{repo:a369713}}/blob/{{commit:a369713}}/counterexamples.md)

<!-- description: Six AI-produced reports on the poset of factorizations of an integer (multiset partitions under refinement): Cohen-Macaulayness, Moebius signs, rank numbers, automorphisms, classification of intervals. Not peer reviewed. -->
