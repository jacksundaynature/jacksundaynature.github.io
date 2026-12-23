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
- **AMR-2026-006.** General intervals $[x,y]$: a sufficient condition for isomorphism, rigidity results for "sum-free" intervals, one merged group against several, and a conjectured criterion. Evidence: Lean for all theorems except Theorem 4.1 (proof in the text and a finite computation); the conjecture is false as stated (Example 9.20 of version 12); a corrected statement is open.
- **AMR-2026-008.** An application: the Japanese incense games (kumikō) as words on a multiset. Answer counts, the reading of an answer as a factorization, the probabilities of the 52 Genji-kō diagrams, and the most probable diagram. Most of the tools are standard and credited. Evidence: proofs in the text, one AI referee, computations; nothing in Lean.

These one-line summaries are not statements of theorems. The exact statements, hypotheses and evidence are in the reports.

## Open

- **Conjecture 7.1 of AMR-2026-006**: the proposed criterion for two sum-free intervals to be isomorphic. The "if" direction is proved. **The "only if" direction is false as stated** (Example 9.20, version 12, 2026-12-18). The corrected statement, Conjecture 9.22 of that report, is proved for intervals of rank at most three (Theorem 9.27, version 14) and, with computer assistance, of rank four (Theorem 9.30, version 15), but **is false in rank five** (Theorem 9.33, version 16, 2026-12-19). What is open now is the proposed replacement, Conjecture 9.39 (version 17): isomorphic sum-free intervals have isomorphic diagrams $D\to[W,y]$. It is true in rank at most seven (computer-assisted; rank five in version 20, rank six in version 22, rank seven in version 23, 2026-12-23) and, in every rank, when no group has one of five special shapes or when there is no lower interval of one special type of rank three; in general it is open, and equivalent to a statement about "marks" (version 21, 2026-12-22); in every rank it is reduced to one open statement about a single element of that special type (version 24, 2026-12-23). A new move between presentations that preserves the diagram is given in version 22, together with an interval of rank six whose presentations this and the earlier moves do not connect.
- The Möbius numbers themselves (the sign and size questions behind OEIS A369713) are open in general; partial results, data and negative results are in the [repository README]({{repo:a369713}}#readme).

## Where things are

- Lean files: [`lean/`]({{repo:a369713}}/tree/{{commit:a369713}}/lean)
- Programs: [`scripts/`]({{repo:a369713}}/tree/{{commit:a369713}}/scripts)
- Reports of the AI referees: [`reviews/`]({{repo:a369713}}/tree/{{commit:a369713}}/reviews)
- Negative results and counterexamples: [`negative_results.md`]({{repo:a369713}}/blob/{{commit:a369713}}/negative_results.md), [`counterexamples.md`]({{repo:a369713}}/blob/{{commit:a369713}}/counterexamples.md)

<!-- description: Six AI-produced reports on the poset of factorizations of an integer (multiset partitions under refinement): Cohen-Macaulayness, Moebius signs, rank numbers, automorphisms, classification of intervals. Not peer reviewed. -->
