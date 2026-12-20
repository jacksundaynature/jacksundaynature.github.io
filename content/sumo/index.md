# Sumo: decisive bouts, promotion criteria and hometown tournaments (1960–2026)

In a sumo tournament a wrestler in the top two divisions fights fifteen bouts; eight wins usually protect the rank and seven do not. The report compares the actual win rate in bouts with something at stake with the win rate expected from an Elo rating, for the 400 tournaments from January 1960 to November 2026, and repeats earlier counts from the literature on the same data.

**Status.** AI-produced; the computations were repeated by a second implementation and the draft was reviewed once by an AI system of a different model family, which recomputed the main counts; the revised text was not reviewed again; not peer reviewed; no human has verified any computation. Novelty is not claimed beyond the literature search described in the report. The reports are statistical descriptions of published results. The first does not claim that any wrestler, bout or organisation was involved in any irregularity; the data cannot distinguish arranged outcomes from extra effort, reduced effort by the opponent, or scheduling; no wrestler is named and nothing is recommended. Source repository: [{{repo:sumo}}]({{repo:sumo}}), pages generated from commit `{{commit:sumo}}`.

## Reports

{{papers:sumo}}

## What the first report states (AMR-2026-015)

- **Seven wins and seven losses on the last day.** Against an opponent not at 7–7, such a wrestler won 68.6% of 2,983 bouts against 49.6% expected: +19.0 points (interval +17.2 to +20.8). Four baselines agree within 0.2 points. Evidence: computation, reproduced by a second implementation and by the AI reviewer.
- **Over time.** About +30 points in 1975–79 and 1985–89, +8.7 in 2000–04, and between +9 and +16 in each five-year bin from 2005–09 to 2020–24. A model did not detect a difference between 2000–2011 and 2011–2026; this does not establish equality. Evidence: computation; the five-year series was computed once and its point estimates were reproduced by the reviewer.
- **The next meeting.** Before 2011, the winner of such a bout against an opponent with eight wins did worse than expected at the next qualifying meeting of the pair (−11.8 points, 820 links); from 2011 the estimate is +0.7 (157 links, interval −7.5 to +8.5). The design does not identify a mechanism.
- **One day earlier.** +12.2 points for the wrestler at seven wins, +7.9 for the wrestler at seven losses; the difference is supported over all years and not established from 2011.
- **An ozeki under demotion threat.** +8.4 points in bouts entered with exactly seven wins, −8.9 after the eighth win.
- **Losing salaried status.** The stake of falling out of the second division has a positive coefficient in every specification and period fitted. For two other rank boundaries the estimates do not separate from the bias of the method, and the report does not claim them.
- **Earlier counts.** Counts of a 1979 and a 1988 Japanese study are reproduced to within a few bouts. The fractions published by a 2026 study for 7–7 against 8–6 are reproduced by selecting bouts by the pair of final records alone, which also admits bouts of another kind; which bouts that study included cannot be determined.
- **Limits.** No correction for multiple comparisons; the source lacks three tournament-days; intervals are pointwise; several items of the review were addressed only in part, as listed in the responses in the repository.

## What the second report states (AMR-2026-016)

The second report describes promotion to the two highest ranks. It does not evaluate any promotion or non-promotion decision or any body that makes them; it is not anonymous, because rare cells of its tables can be matched to public records.

- **Yokozuna: the records before promotion.** Among ozeki in two consecutive tournaments (1,235 candidate-tournaments, 29 promotions), all 12 with two consecutive championships were promoted; none of 55 with a championship after a tournament outside the top places was. Evidence: computation, reproduced by a second implementation and by the AI reviewer.
- **Over time.** For strong records short of two consecutive championships, the observed promotion fraction was 10 of 20 for decisions up to January 1988 and 4 of 27 afterwards. The later fraction is lower under each period boundary and model examined; whether a test falls below 0.05 depends on the boundary, the unit of analysis and the penalty, and the change cannot be dated precisely.
- **After promotion.** New yokozuna won 2.8 fewer bouts per tournament in the six tournaments after promotion than in the two before; candidates with similar records who were not promoted at that point showed a numerically similar decline. Only differences of about 2.2 wins per tournament could have been detected, and the non-promoted group is not a valid counterfactual (many were promoted soon after).
- **Promotion record and later results.** Tenure and championships as yokozuna were only weakly related to the promotion record (rank correlations −0.03 to +0.22). This is non-detection with low power, not evidence of no relation.
- **Ozeki.** 48 of 63 candidates with at least 33 wins over three tournaments were promoted, and 19 with fewer; promotion with 31 or fewer wins occurs in the sample only up to 1985. The three-tournament total had a rank correlation of +0.07 with results in the next six tournaments.
- **Same record, different decisions (version 2).** Grouping yokozuna candidates by type and two-tournament total, 6 of 126 groups contain both promoted and non-promoted candidates (8 of the 29 promotions); for ozeki candidates grouped by total and san'yaku status, 8 of 50 groups (40 of the 67 promotions). The report gives reference distributions for these counts; they do not identify why decisions differed.
- **Later results by promotion record (version 2).** Among promoted yokozuna and new ozeki grouped by promotion record, no difference in later results remains after adjustment for a selected family of 51 tests. This is non-detection with small groups, not evidence that the groups are equivalent.
- **Age (version 2).** Mean age at promotion was 26.1 years for yokozuna and 25.2 for ozeki. Promoted and non-promoted candidates with similar records had similar mean ages, and the age coefficients of the promotion regressions are close to zero. Among the promoted, age at promotion was related to later results (rank correlation −0.69 with tenure among retired yokozuna; −0.42 with later promotion to yokozuna among new ozeki), part of which follows from the smaller spread of age at the end of tenure. None of this shows whether age was taken into account in any decision.
- **Earlier work.** One academic study and several analyses by fans count some of the same quantities; the report re-tabulates them under its own definitions.

## What the third report states (AMR-2026-017)

The third report asks whether wrestlers win more often than an Elo rating expects at the tournament held in or near their registered birthplace.

- **Primary contrast.** For the same wrestler, the mean Elo residual at the home regional tournament minus that at the other regional tournaments is +0.07 percentage points when home is defined by region (176 wrestlers; SE 0.54) and +0.54 when defined by prefecture (54 wrestlers; SE 1.07). Neither rejects zero at the nominal two-sided 5% level. Evidence: computation, reproduced by a second implementation and by the AI reviewer.
- **Dependence on the comparison.** A calendar-matched version, added after the first review, gives +0.96 (region; SE 0.57; p = 0.094) and +1.50 (prefecture; SE 1.11). The values depend on how the comparison is matched in time and on which wrestlers are retained.
- **What is not claimed.** The intervals describe residual contrasts of the selected wrestlers. They are not bounds on a causal home advantage, and non-detection is not evidence of no effect.
- **Earlier work.** In the sources searched, no earlier multi-wrestler comparison of home and away tournaments against an opponent-adjusted expectation was located.

These one-line summaries are not the full statements. The definitions, qualifications and evidence are in the report.

<!-- description: An AI-produced statistical report on win rates in sumo bouts with something at stake, 1960–2026: not peer reviewed, no human verification, no claim of irregularity. -->
