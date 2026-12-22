# Template moderation check (500 images)

Visual review page for the template-moderation test run on 500 live template images (celebrity check skipped, NSFW and policy checks on).

- `index.html` - the review page (open it directly or host it with GitHub Pages). Cards show the image, verdict, explanation and the model's vote-by-vote reasoning, with filters for status, category and manual review.
- `moderation_log_detailed_500.csv` - one row per image: verdict, category, severity, rejection reason, review status, vote reasoning, final status.

## Manual overrides
Approve / Reject buttons on each card are saved in **your browser only** (there is no server here). Use **Export overrides + final status CSV** to download them, and send that file to whoever merges them.

## Update
1. Regenerate `index.html` and the CSV (`scripts/build_logs_500.py`, `scripts/sync_ui.py`, `scripts/make_repo_folder.py` in the test folder).
2. Commit and push; GitHub Pages refreshes in about a minute.

Images load from the dev CDN (`mediad.erosuniverse.com`). Internal data: keep this repo private.
