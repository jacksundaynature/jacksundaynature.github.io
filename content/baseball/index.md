# Baseball: bunt attempts in MLB 2015–2026, and a model calculation for NPB

When is a bunt attempt followed by more, or by fewer, runs than swinging away? The report uses the play-by-play records of eleven Major League seasons and counts failed attempts as well as successful sacrifices. For Japanese professional baseball (NPB) no open play-by-play data were found, so that part is a calculation from season totals with assumed bunt outcomes.

**Status.** AI-produced; earlier drafts reviewed by an AI system of a different model family, which rebuilt the main MLB results from the raw files with its own programs (verdicts: needs fix, needs fix; the second for one mislabelled quantity); the NPB part was rebuilt from other inputs afterwards. A third review checked it, reproduced its numbers and asked for corrections to the text, which were made; the corrected text has not been reviewed again. The report is not peer reviewed; no human has verified any computation. The comparison is between plate appearances with and without an observed bunt offer. It is not the effect of ordering a bunt. The report names no player, evaluates no manager, team or league, and claims no novelty. Source repository: [{{repo:baseball}}]({{repo:baseball}}), pages generated from commit `{{commit:baseball}}`.

> The information used here was obtained free of charge from and is copyrighted by Retrosheet. Interested parties may contact Retrosheet at "[www.retrosheet.org](https://www.retrosheet.org)".

That notice applies to the MLB data. The NPB inputs are team totals computed from Japanese Wikipedia articles, by their contributors, under CC BY-SA 4.0. The official site npb.jp is not used, because it forbids secondary use of its information. Details are in the [notices of the repository]({{repo:baseball}}/blob/main/THIRD_PARTY_NOTICES.md).

## Reports

{{papers:baseball}}

A [short summary in Japanese]({{repo:baseball}}/blob/main/docs/SUMMARY_ja.md) is in the repository.

## What the report states (AMR-2026-080)

- **Expected runs, MLB.** In the model, with nobody out, an attempt goes with fewer expected runs than swinging away by an average batter: −0.051 with a runner on first (95% interval −0.065 to −0.038), −0.076 with a runner on second (−0.097 to −0.054), −0.063 with first and second (−0.087 to −0.035). The direct comparison of actual results agrees for a runner on first, is less precise for a runner on second, and finds no difference for first and second (+0.010, standard error 0.042).
- **Chance of at least one run, MLB.** Higher after an attempt with a runner on second (+1.4 points, +0.6 to +2.4) and with first and second (+1.7, +0.8 to +2.5). With a runner on first the model gives +0.7 points, which is not robust: first-pitch bunts against everything else give −1.4 (standard error 0.9).
- **Chance of winning, MLB.** From the model only. Higher after an attempt mainly for the home team tied in the last inning (+0.3 to +0.8 points with nobody out). The direct comparison is too imprecise to confirm it.
- **A certain sacrifice is not the same as an attempt.** If the runner always advanced and the batter was always out, an average batter with a runner on first and nobody out would lose 0.22 runs and 1.5 points of the chance of scoring. About a quarter of real attempts there end without an additional out, half of them by a walk, a hit batter or a swing rather than a bunt in play.
- **NPB, model only.** For 2021–2023 (11 of 18 Pacific and all 18 Central team-seasons) with a runner on first and nobody out, two illustrative scenarios give about −0.16 and −0.07 runs, and −1.5 and +1.5 points in the chance of at least one run. Later seasons are not covered well enough. The sign of the second depends on how often the defence is assumed to get no out. The scenarios are not bounds.
- **Limits.** One control failed: fewer runs had been scored *before* plate appearances with an attempt than the adjustment explains. The two groups therefore still differ, and the direction of any bias is unknown. The written design said to stop in that case; the analysis was continued with weaker claims, and this is disclosed. Signs, fielders' positions and pulled-back bunts are not recorded.

These one-line summaries are not the full statements. The definitions, qualifications and evidence are in the report.

<!-- description: An AI-produced statistical report on bunt attempts in Major League Baseball 2015–2026 from Retrosheet play-by-play, with a model calculation for Japanese professional baseball: not peer reviewed, no human verification, no player named. -->
