# When a bout decides something (sumo, 1960–2026)

In a sumo tournament a wrestler in the top two divisions fights fifteen bouts; eight wins usually protect the rank and seven do not. The report compares the actual win rate in bouts with something at stake with the win rate expected from an Elo rating, for the 400 tournaments from January 1960 to November 2026, and repeats earlier counts from the literature on the same data.

**Status.** AI-produced; the computations were repeated by a second implementation and the draft was reviewed once by an AI system of a different model family, which recomputed the main counts; the revised text was not reviewed again; not peer reviewed; no human has verified any computation. Novelty is not claimed beyond the literature search described in the report. The report is a statistical description of published results. It does not claim that any wrestler, bout or organisation was involved in any irregularity; the data cannot distinguish arranged outcomes from extra effort, reduced effort by the opponent, or scheduling; no wrestler is named and nothing is recommended. Source repository: [{{repo:sumo}}]({{repo:sumo}}), pages generated from commit `{{commit:sumo}}`.

## Reports

{{papers:sumo}}

## What the report states

- **Seven wins and seven losses on the last day.** Against an opponent not at 7–7, such a wrestler won 68.6% of 2,983 bouts against 49.6% expected: +19.0 points (interval +17.2 to +20.8). Four baselines agree within 0.2 points. Evidence: computation, reproduced by a second implementation and by the AI reviewer.
- **Over time.** About +30 points in 1975–79 and 1985–89, +8.7 in 2000–04, and between +9 and +16 in each five-year bin from 2005–09 to 2020–24. A model did not detect a difference between 2000–2011 and 2011–2026; this does not establish equality. Evidence: computation; the five-year series was computed once and its point estimates were reproduced by the reviewer.
- **The next meeting.** Before 2011, the winner of such a bout against an opponent with eight wins did worse than expected at the next qualifying meeting of the pair (−11.8 points, 820 links); from 2011 the estimate is +0.7 (157 links, interval −7.5 to +8.5). The design does not identify a mechanism.
- **One day earlier.** +12.2 points for the wrestler at seven wins, +7.9 for the wrestler at seven losses; the difference is supported over all years and not established from 2011.
- **An ozeki under demotion threat.** +8.4 points in bouts entered with exactly seven wins, −8.9 after the eighth win.
- **Losing salaried status.** The stake of falling out of the second division has a positive coefficient in every specification and period fitted. For two other rank boundaries the estimates do not separate from the bias of the method, and the report does not claim them.
- **Earlier counts.** Counts of a 1979 and a 1988 Japanese study are reproduced to within a few bouts. The fractions published by a 2026 study for 7–7 against 8–6 are reproduced by selecting bouts by the pair of final records alone, which also admits bouts of another kind; which bouts that study included cannot be determined.
- **Limits.** No correction for multiple comparisons; the source lacks three tournament-days; intervals are pointwise; several items of the review were addressed only in part, as listed in the responses in the repository.

These one-line summaries are not the full statements. The definitions, qualifications and evidence are in the report.

<!-- description: An AI-produced statistical report on win rates in sumo bouts with something at stake, 1960–2026: not peer reviewed, no human verification, no claim of irregularity. -->
