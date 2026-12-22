# Template moderation check (1000 images)

Review page for the template-moderation test run (celebrity check skipped, NSFW and policy checks on).

- `index.html` - the review page (GitHub Pages). Cards show the image, verdict, explanation and the model's vote-by-vote reasoning, with filters for status, category and manual review.
- `moderation_log_detailed_1000.csv` - one row per image: verdict, category, severity, reason, review status, vote reasoning, manual override and final status.
- `overrides.json` - reviewers' Approve / Reject decisions (written by the page).

## Approve / Reject (shared)
1. Ask the repo owner to add you as a collaborator (write access).
2. Create a fine-grained GitHub token: Settings > Developer settings > Fine-grained tokens, only this repo, permission **Contents: Read and write**.
3. On the page click **Connect GitHub to save** and paste the token (kept only in your browser).
4. Click Approve / Reject / Undo on any card. It is saved to `overrides.json`; a GitHub Action then updates the CSV columns `manual_override`, `override_by`, `override_time`, `final_status` within about 30 seconds.

Without a token the page is view-only.

## Update with new results
Regenerate `index.html` and the CSV, copy them in, commit and push. Overrides stay in `overrides.json`.

Images load from the dev CDN (`mediad.erosuniverse.com`). Internal data.
