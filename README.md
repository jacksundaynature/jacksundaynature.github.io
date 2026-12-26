# jacksundaynature.github.io

Source of <https://jacksundaynature.github.io/>: an archive of AI-produced mathematics research reports (not peer reviewed; no human verification).

- `sources.json`: the source repositories and the commits the pages are generated from, and the report numbers.
- `build.py`: fetches those commits, converts the Markdown reports with pandoc, renders `content/`, and checks the ledger of Lean declarations. `python3 build.py OUT`.
- `content/`: the hand-written pages.

To publish a new version of a report, change the commit in `sources.json`.

## Adding a report

1. In `sources.json`: one entry with `dir`, `number`, `formal`; for Discrete notes also `topic`, `kind` and, for a sequel, `follows` (the lists of topics and kinds are at the top of `build.py`). Change the commit of the project.
2. For Discrete notes: one paragraph `- **AMR-....** ...` in `content/discrete/claims.md`.
3. One entry in `feed.json`.

The lists, counts, topic pages and links between reports are generated.
