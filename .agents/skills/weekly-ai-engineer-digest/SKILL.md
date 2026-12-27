---
name: weekly-ai-engineer-digest
description: Weekly Antigravity automation runbook (every Sunday 09:00 SGT) to retrieve the last 7 days of @aiDotEngineer YouTube videos, summarize transcripts via the Gemini API plugin and predefined GEMINI_API_KEY secret, write /<YYYY-MM-DD>/<video>.md, compile GitHub Pages into docs/, and push to main.
---

# Weekly AI Engineer YouTube Digest (Antigravity Scheduled Job)

Follow this runbook on every weekly Sunday 09:00 AM (`Asia/Singapore`) scheduled automation run, or whenever invoked manually.

## Prerequisites & Security

- Use the predefined `$GEMINI_API_KEY` secret from the environment (configured in Antigravity Project Settings → Environment / Credentials for `generativelanguage.googleapis.com` with **Custom header `x-goog-api-key`**).
- **Never** print, echo, commit, or log the value of `$GEMINI_API_KEY`.
- Ensure the `gemini-api` plugin skills (`gemini-api-dev` / `gemini-api-cli`) are honored when making or updating Gemini API calls (`gemini-helium` default model via the Interactions API).

## Step-by-Step Procedure

1. **Sync repository & install package**
   ```bash
   git pull --rebase origin main
   pip install -q -e ".[dev]"
   ```

2. **Verify `$GEMINI_API_KEY` is exported (without printing it)**
   ```bash
   python3 -c "import os, sys; sys.exit(0 if os.environ.get('GEMINI_API_KEY') else 1)"
   ```
   If missing, stop and report that `GEMINI_API_KEY` is not set in Antigravity Project Settings → Environment.

3. **Retrieve last 7 days of `@aiDotEngineer` videos, summarize transcripts via Gemini API, and build GitHub Pages in `docs/`**
   ```bash
   ai-engineer-summarizer run \
     --channel "https://www.youtube.com/@aiDotEngineer" \
     --days 7 \
     --discovery-mode hybrid \
     --model gemini-helium \
     --site-dir docs
   ```
   This single command:
   - Retrieves all `@aiDotEngineer` videos published in the last 7 days (YouTube Atom RSS + Gemini `google_search` hybrid discovery).
   - Reviews each video's transcript using the Gemini Interactions API (`gemini-helium`) and writes structured learning notes to `/<YYYY-MM-DD>/<video-slug>.md` (skipping already-archived `video_id`s).
   - Regenerates the root `INDEX.md` weekly overview table.
   - Compiles the full GitHub Pages site directly into `docs/` (`docs/index.html`, `docs/<date>/<slug>/index.html`, `docs/feed.xml`, `docs/summaries.json`, `docs/.nojekyll`).

   > If a Gemini API call returns `API_KEY_INVALID`, remind the user to set the `GEMINI_API_KEY` Antigravity Network Secret auth type to **Custom header: `x-goog-api-key`** (instead of `Bearer`) for host `generativelanguage.googleapis.com`.

4. **Verify build & tests**
   ```bash
   pytest -q
   ```

5. **Commit and push to `main` (publishes GitHub Pages automatically from `main:/docs`)**
   ```bash
   git status --short
   ```
   If there are new or updated `/<YYYY-MM-DD>/*.md`, `INDEX.md`, or `docs/` files:
   ```bash
   RUN_DATE=$(date -u +"%Y-%m-%d")
   git add -A
   git commit -m "chore(summaries): weekly @aiDotEngineer digest (${RUN_DATE})"
   git push origin main
   ```

6. **Report concise run summary**
   Report:
   - Videos discovered in the last 7 days
   - New `/<date>/<video>.md` files written (with titles and links)
   - Whether `docs/` was rebuilt and pushed to `main` for `https://eitri-edd.github.io/ai-engineer/`
