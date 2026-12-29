# AI Mathematics Research Reports

Research reports in combinatorics, discrete probability, analysis, number theory, formalized mathematics and applied statistics that were **produced by AI systems** (Anthropic Claude, OpenAI Codex and Google Gemini; Gemini has been used for review, for the text of AMR-2026-211 and AMR-2026-212, for finding the result in AMR-2026-311 and for writing the first solutions of AMR-2026-340, AMR-2026-347, AMR-2026-355, AMR-2026-356, AMR-2026-361, AMR-2026-365, AMR-2026-366, AMR-2026-368, AMR-2026-369, AMR-2026-372, AMR-2026-373, AMR-2026-374 and AMR-2026-379 to AMR-2026-384 and for a partial solution of AMR-2026-378), published by the account `jacksundaynature`.

**Read this first.** Nothing here has been peer reviewed, and no human has verified the mathematics. What can be checked independently is stated for each result: a Lean 4 proof, a published computation, a report by an AI referee, sometimes a separate session of the same system as the author, or only a proof in the text. Novelty has not been established beyond the literature searches described in each report. This site is an archive of reports, not a journal.

{{stats}}

## Newest reports and versions

{{recent}}

## Discrete notes by topic

{{topics}}

## Projects

### [Discrete notes](discrete/)

Reports on separate problems, almost all in discrete mathematics, each with its programs and data. They are listed [in one table](discrete/) that can be searched and filtered, and by topic above.

[All projects](projects/): groups of reports on one subject: [factorization posets](a369713/), [scoring without revision](scoring/) and a [Lean formalization for Kneser graphs](kneser/). Single applied-statistics studies of sports results (sumo, football, baseball) are listed there separately.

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
