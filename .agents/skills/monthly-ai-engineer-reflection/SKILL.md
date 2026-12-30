---
name: monthly-ai-engineer-reflection
description: Monthly Antigravity automation runbook (1st of each month at 09:30 SGT) to classify and synthesize all @aiDotEngineer talks from the previous calendar month into reflections/<YYYY-MM>.md, compile the PowerPoint-style slide deck into docs/reflections/, verify tests and UI, and push to main.
---

# Monthly AI Engineer Reflection Slide Deck (Antigravity Scheduled Job)

Follow this runbook on the **1st of every month at 09:30 AM (`Asia/Singapore`)** (`CRON_TZ=Asia/Singapore 30 9 1 * *`), or whenever invoked manually to synthesize a calendar month's talks into a PowerPoint-style reflection deck.

## Prerequisites & Security

- Use the predefined `$GEMINI_API_KEY` secret from the environment (configured in Antigravity Project Settings → Environment / Credentials for `generativelanguage.googleapis.com` with **Custom header `x-goog-api-key`**).
- **Never** print, echo, commit, or log the value of `$GEMINI_API_KEY`.
- Follow the `gemini-api` plugin conventions (`google-genai >= 3.8.0` Interactions API, default model `gemini-helium`).
- Follow [`design.md`](../../../design.md) for any visual or template refinements to the slide deck.

## Classification Taxonomy & Quality Rubric

When classifying all archived talks from `/<YYYY-MM>-*/*.md` for the target month:

1. **100% Talk Coverage (Non-Negotiable):**
   - Every single talk published during `<YYYY-MM>` MUST appear in **exactly one** primary theme group (zero duplicates, zero dropped `video_id`s).
   - Every talk card MUST retain its canonical `video_id`, `published_date`, and `page_path` (`<YYYY-MM-DD>/<slug>/index.html`) so readers can jump straight from any slide into the full learning notes.

2. **Standard Category Taxonomy (Aim for 4–6 Balanced Groups of 3–7 Talks):**
   - **`products` — Products & Launches**: New products, open-source frameworks, APIs, databases, or major platform launches unveiled or hands-on demoed on stage.
   - **`agentic-coding` — Agentic Coding & Verification**: Coding agent reliability, harness engineering, migrations, static analysis, CI/CD verification, evals, and software factories.
   - **`agent-management` — Agent Management & Orchestration**: Multi-agent orchestration, swarms, workstreams, multiplayer coordination, human-in-the-loop delegation, and autonomy tiers.
   - **`agent-infrastructure` — Agent Infrastructure & Inference**: Model serving, inference routing, KV caching, durable serverless runtimes, sandboxes, and copy-on-write state/memory.
   - **`trust-and-search` — Trust, Security & Agent Search**: Machine trust, security policies, prompt-injection defenses, agentic retrieval/search, and personal agent stacks.
   - *Adaptive rule*: If a future month features a major emerging cluster (e.g., **Multimodal & Voice**, **Post-Training & RL**, or **Evals & Benchmarks** with ≥3 talks), add or rename a cluster while keeping total clusters between **4 and 6** for clean presentation pacing.

3. **PowerPoint Slide Density & Writing Standards:**
   - **Cover headline**: 4–8 words, crisp editorial thesis (no cliché hype, no filler).
   - **Macro shifts**: 3–4 overarching trends spanning multiple categories, 1–2 sentences each.
   - **Group synthesis**: 1-line executive tagline + 3 cross-talk takeaways + 2–3 quantitative metrics/benchmarks grounded in the talks + 4–6 concise `spotlight_items`.
   - **Talk-by-talk learning**: 1–2 concrete sentences per talk citing real tools, architectures, or numbers, plus a 2–4 word `highlight_tag` badge.
   - **Engineering playbook**: 4–6 imperative, immediately actionable engineering practices for the upcoming month.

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

3. **Determine target month (`YYYY-MM`) and verify archived talk coverage**
   By default, `ai-engineer-summarizer reflect` targets the **previous calendar month (UTC)**. Check available talks first:
   ```bash
   TARGET_MONTH=$(python3 -c "from ai_engineer_summarizer.cli import _previous_calendar_month; print(_previous_calendar_month())")
   echo "Target month: ${TARGET_MONTH}"
   ai-engineer-summarizer reflect --month "${TARGET_MONTH}" --dry-run
   ```
   *(If summarizing a specific month manually, set `TARGET_MONTH=2026-12` etc. If zero talks exist for that month, stop cleanly and report no talks were published.)*

4. **Generate `reflections/<YYYY-MM>.md`, update `INDEX.md`, and compile GitHub Pages in `docs/`**
   ```bash
   ai-engineer-summarizer reflect \
     --month "${TARGET_MONTH}" \
     --model gemini-helium \
     --site-dir docs
   ```
   This command:
   - Loads every archived summary in `<YYYY-MM>-*/*.md`.
   - Calls the Gemini Interactions API (`gemini-helium`) with strict Pydantic schema enforcement (`MonthlyReflectionSchema`) and deterministic 100% `video_id` coverage verification.
   - Writes canonical YAML-frontmatter Markdown to `reflections/<YYYY-MM>.md`.
   - Updates `INDEX.md` with the new Monthly Reflection link.
   - Compiles the full GitHub Pages site directly into `docs/`:
     - `docs/reflections/<YYYY-MM>/index.html` (permanent widescreen slide deck)
     - `docs/reflections/index.html` (latest monthly reflection deck with month switcher)
     - `docs/reflections/<YYYY-MM>.md` (raw Markdown copy)
     - `docs/index.html` (updated Monthly Reflection Spotlight Banner & top navigation link)
     - `docs/summaries.json` (updated `reflections` catalog)

5. **Audit coverage & quality of `reflections/<YYYY-MM>.md`**
   Run a quick sanity check ensuring every talk in the month is classified exactly once and links resolve:
   ```bash
   python3 -c "
   from pathlib import Path
   from ai_engineer_summarizer.storage import load_all_reflections, load_summaries_for_month
   month = '${TARGET_MONTH}'
   docs = load_summaries_for_month(Path('.'), month)
   refls = [r for r in load_all_reflections(Path('.'), docs=docs) if r.month_key == month]
   assert refls, f'Missing reflection for {month}'
   ids = [t['video_id'] for g in refls[0].groups for t in g['talks']]
   assert len(ids) == len(set(ids)), 'Duplicate video_id in reflection!'
   assert set(ids) == {d.video_id for d in docs}, 'Talk coverage mismatch!'
   print(f'Verified {month}: {len(ids)}/{len(docs)} talks across {len(refls[0].groups)} groups.')
   "
   ```
   If any wording, category label, or metric needs sharpening, refine `reflections/<YYYY-MM>.md` directly and re-run:
   ```bash
   ai-engineer-summarizer build-site --output-dir docs
   ```

6. **Run test suite**
   ```bash
   pytest -q
   ```

7. **Commit and push to `main`**
   ```bash
   git status --short
   git add -A
   git commit -m "feat(reflections): add ${TARGET_MONTH} monthly reflection slide deck"
   git push origin main
   ```

8. **Report concise run summary**
   Report:
   - Target month (`<YYYY-MM>`) and total talks classified
   - Theme clusters and talk counts per cluster
   - Slide count generated (`docs/reflections/<YYYY-MM>/index.html`)
   - Verification results (`pytest -q`, coverage check) and push status for `https://eitri-edd.github.io/ai-engineer/reflections/`
