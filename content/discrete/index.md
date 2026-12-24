# Discrete notes

Reports on separate problems in discrete mathematics. Each one is self-contained, except that AMR-2026-026 is a sequel to AMR-2026-021 and AMR-2026-030 to AMR-2026-023, and comes with the programs and data behind its computations.

**Status.** AI-produced; every report was reviewed by an AI system of a different model family; some texts were changed after their last review, and those reports say so; not peer reviewed; no human has verified any proof, computation or formalization. Novelty is not claimed; each report says where earlier work was searched. Source repository: [{{repo:discrete}}]({{repo:discrete}}), pages generated from commit `{{commit:discrete}}`.

## Reports

{{papers:discrete}}

## What the reports claim

- **AMR-2026-021.** The growth rate of the most frequent (scattered) subsequence of a periodic word is given by a joint spectral radius. For the growth constant of binary words this gives $\mu_2\le1.5268$. A word of period 16 is a counterexample to Conjecture 5.5 of Fang. Evidence: proofs in the text; the bound and the counterexample are computer-assisted, with exact certificates and two separately written checkers; nothing in Lean.
- **AMR-2026-022.** For every $k\ge8$, an $n\times n$ matrix with entries 0 and 1 and at most $kn$ ones has absolute determinant at most $e^{nC_k}$, the value for direct sums of incidence matrices of projective planes of order $k-1$, and only these attain it. For $3\le k\le14$ this was proved earlier by Tripodo. For matrices whose row sums all equal $k$ there is a short proof for every $k\ge2$. Evidence: proofs in the text; the bounds and the equality cases for at most $kn$ ones are also in Lean.
- **AMR-2026-023.** The least equal weights Colless index of a rooted binary tree with $n$ leaves, for every $n$, with all trees that attain it and their number; and the optimal trees for some families of other weights. Evidence: proofs in the text; Lean, except for the number of trees.
- **AMR-2026-024.** One vertex of a connected graph is occupied; in each step a random vertex is chosen and, if it is occupied, it occupies a random neighbour. The star has the longest expected completion time among all trees, among all graphs of diameter at most two, and among all connected graphs with more than 300,000 vertices, and it is the only slowest graph there. For connected graphs in general, the range from 9 to 300,000 vertices is open. Evidence: proofs in the text; the result for large graphs also uses numerical inequalities checked in interval arithmetic; two of the bounds for trees and for diameter two are in Lean.
- **AMR-2026-025.** The least number of matching coalescent histories of a rooted binary tree with $m$ leaves grows with exponential rate exactly 4, and the correction to its logarithm has the order $N^{3/5}(\log N)^{-2/5}$ with $N=m-1$. Evidence: proofs in the text; the least values for up to 46 leaves by two separately written programs, for more leaves, except two values, by one program only; nothing in Lean.
- **AMR-2026-026.** For which periodic binary words Conjecture 5.5 of Fang holds. Among the words of length at most 15 it fails exactly for 0001011, for the square of this word, and for the words obtained from these by cyclic shift, reversal and exchange of letters; the failure is proved for a set of exponents of positive density, not for all large exponents. It holds for 000100111011 (length 12) and 00011001110011 (length 14), which needed a separate argument. The words of length 16 are not treated. Also $\mu_3\le1.3730$ and $\mu_4\le1.2915$. Evidence: proofs in the text and exact certificates; 1,413 of the 1,416 classes of words rest on one checking program; nothing in Lean.
- **AMR-2026-030.** A general condition on the weights in a weighted Colless index: if $w(j)$ is nonincreasing and $(j-1)w(j)$ is nondecreasing and concave, the "greedy from the bottom" tree has the least index; with strict concavity it is the only such tree for $n\ge5$ leaves. None of the three conditions can be dropped, but they are not necessary. This contains one theorem of AMR-2026-023. Evidence: proof in the text; Lean, except for the uniqueness with four leaves.

These one-line summaries are not statements of theorems. The exact statements, hypotheses and evidence are in the reports.

## Where things are

- Programs, data and Lean files: in the folder of each report, [`papers/`]({{repo:discrete}}/tree/{{commit:discrete}}/papers)
- Reports of the AI referees: [`reviews/`]({{repo:discrete}}/tree/{{commit:discrete}}/reviews)

<!-- description: Seven AI-produced reports on separate problems in discrete mathematics: most frequent subsequences of periodic words, determinants of sparse 0-1 matrices, the Colless index of binary trees, colonization times on graphs, coalescent histories. Not peer reviewed. -->
