# Kneser graphs are Hamiltonian: a Lean 4 formalization

A Lean 4 / Mathlib formalization of the main case of the theorem of A. Merino, T. Mütze and Namrata (*Kneser graphs are Hamiltonian*, STOC 2023, arXiv:2212.03918): for $k\ge1$ and $n\ge 2k+3$ the Kneser graph $K(n,k)$ has a Hamilton cycle.

```lean
theorem MMN.Final.kneser_hamiltonian :
    ∀ n k : ℕ, 1 ≤ k → 2 * k + 3 ≤ n → (KneserFactor.kneser n k).IsHamiltonian
```

**Status.**

- The mathematics is that of Merino, Mütze and Namrata. This project only formalizes it. No novelty is claimed, and it was not checked whether other formalizations exist.
- The Lean text was written by AI systems. No human has read the proofs. What is checked is the final statement, by the Lean kernel, with the standard axioms only.
- To trust the result, read the statement above and the definition of `KneserFactor.kneser`.

Source repository: [{{repo:kneser}}]({{repo:kneser}}) (this page describes commit `{{commit:kneser}}`). Its README gives the files, the build instructions and the details.

<!-- description: A Lean 4 / Mathlib formalization, written by AI systems, of the theorem of Merino, Muetze and Namrata that Kneser graphs K(n,k) with n >= 2k+3 are Hamiltonian. -->
