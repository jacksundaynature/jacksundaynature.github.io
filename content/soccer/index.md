# Football in Japan: club academy or high-school team, and J1 playing time (entry cohorts 2015–2021)

Japanese boys who become professional footballers usually spend the under-18 years either in the youth team of a professional club (academy) or in a high-school football club, and then sign for a club directly or after four years at university. The report describes how the players who joined J1–J3 clubs by each of these four pathways in 2015–2021 fared afterwards, measured by J1 league minutes in the first five seasons.

**Status.** AI-produced; the computations were repeated by a second implementation; the paper was reviewed seven times by an AI system of a different model family acting as referee, which recomputed the estimates with its own programs (verdicts: major revision, major revision, minor revision, minor revision, minor revision, accept, accept); the same system was asked six times to attack the published files for disclosure of small groups (five times "fix first", the last time "safe to publish"); the last small edits were not seen by it; not peer reviewed; no human has verified any computation. The comparison is descriptive. It is not an effect of a pathway on a player: entering an academy, going to university and being signed are all selections. The report evaluates no club, school, coach or player, recommends nothing and names no player, club or school. Only aggregates and scripts are published, with no retrieved data and no player-level table. Source repository: [{{repo:soccer}}]({{repo:soccer}}), pages generated from commit `{{commit:soccer}}`.

## Reports

{{papers:soccer}}

## What the report states (AMR-2026-018)

- **Population.** Japanese players who joined a J1, J2 or J3 club in 2015–2021, whose pathway could be determined from a Japanese Wikipedia article and who could be linked to the J.League Data Site: 1,032 under the rules fixed in advance (288 academy-direct, 147 high-school-direct, 194 academy-then-university, 403 high-school-then-university). Evidence: computation, reproduced by a second implementation and by the AI referee.
- **Two contrasts fixed in advance.** Academy-direct against high-school-direct (A), and academy-then-university against high-school-then-university (B), stratified by entry year and goalkeeper/outfield.
- **At least one J1 minute in five seasons.** 44.4% against 46.9% in A and 30.4% against 33.3% in B. The stratified differences (academy minus high school) are −5.0 percentage points (95% interval −15.0 to +4.2) and −4.0 points (−12.1 to +4.1).
- **Rank comparison.** The probability that an academy player had more J1 minutes than a high-school player of the same stratum (ties counted half) is 0.469 (0.414 to 0.520) in A and 0.480 (0.438 to 0.521) in B. Neither permutation test rejects equality of the distributions (p = 0.260 and 0.332). No difference was detected.
- **A corrected population, defined after the results were seen.** The fixed rules exclude players who signed while still at school and registered players who never appeared. With both kept, the estimates are −1.6 points (−11.1 to +8.4) in A and −4.1 points (−11.7 to +4.2) in B, again without a detected difference.
- **What non-detection means here.** The design could have detected, with 80% power, only rank probabilities beyond about 0.58 or 0.43 in A and 0.56 or 0.44 in B. The intervals include differences of ten points in either direction. This is not evidence that the pathways are equivalent.
- **Limits.** Players without a Wikipedia article are outside the population, and illustrative assignments of them move contrast A across a range wider than the interval. The classification of pathways was audited on samples and has known error. The disclosure checks protect positive counts below three and do not prove anonymity against every reconstruction.

These one-line summaries are not the full statements. The definitions, qualifications and evidence are in the report.

<!-- description: An AI-produced statistical report on J1 playing time of Japanese footballers by development pathway (club academy or high-school team, direct or via university), entry cohorts 2015–2021: not peer reviewed, no human verification, no player, club or school named. -->
