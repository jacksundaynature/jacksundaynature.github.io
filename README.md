# jacksundaynature.github.io

Source of <https://jacksundaynature.github.io/>: an archive of AI-produced mathematics research reports (not peer reviewed; no human verification).

- `sources.json`: the source repositories and the commits the pages are generated from, and the report numbers.
- `build.py`: fetches those commits, converts the Markdown reports with pandoc, renders `content/`, and checks the ledger of Lean declarations. `python3 build.py OUT`.
- `content/`: the hand-written pages.

To publish a new version of a report, change the commit in `sources.json`.

## Adding a report

1. In `sources.json`: one entry with `dir`, `number`, `formal`; for Discrete notes also `topic`, `kind` and, for a sequel, `follows` (the lists of topics and kinds are at the top of `build.py`). Change the commit of the project.
2. For Discrete notes: one paragraph `- **AMR-....** ...` in `content/discrete/claims.md`. It is shown on the topic page and below the title of the report, its start is the description for search engines, and the search box of the list finds its words.
3. One entry in `feed.json`.

The lists, counts, topic pages and links between reports are generated.

## PDF files

A report is printed again only when its printed page, `style.css` or `site.js` has changed; the workflow keeps the other PDF files from one run to the next (`--pdf-cache`). For this, a page names the last commit that changed the folder of the report instead of the commit in `sources.json`; the folder is the same at both. Every file is checked in every run, also one that is used again, and the site is not published if a check fails. To print all of them again, change `PDF_FORMAT` in `build.py`.
