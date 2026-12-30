# AI Engineer Weekly YouTube Summarizer

Weekly **Google Antigravity** scheduled job (every **Sunday at 9:00 AM SGT**, `CRON_TZ=Asia/Singapore 0 9 * * 0`) that uses the **`gemini-api` plugin** and your predefined `$GEMINI_API_KEY` secret to retrieve all videos published in the last 7 days on [AI Engineer (@aiDotEngineer)](https://www.youtube.com/@aiDotEngineer), review each transcript, write structured learning notes to `/<YYYY-MM-DD>/<video-slug>.md`, compile `INDEX.md`, and build GitHub Pages directly into `docs/`.

GitHub Pages serves directly from **`main` → `/docs`** at **[https://eitri-edd.github.io/ai-engineer/](https://eitri-edd.github.io/ai-engineer/)** — no GitHub Actions CI pipelines required.

## How It Works

1. **Antigravity Scheduled Job (Every Sunday 09:00 SGT)**
   - Triggered by an Antigravity **Automation** (`CRON_TZ=Asia/Singapore 0 9 * * 0`) running the repository skill [`.agents/skills/weekly-ai-engineer-digest/SKILL.md`](.agents/skills/weekly-ai-engineer-digest/SKILL.md).
2. **Last-7-Days Video Discovery**
   - Uses `hybrid` discovery by default: reads the authoritative YouTube Atom RSS feed for `@aiDotEngineer` (`UCLKPca3kwwd-B59HNr-_lvA`) and supplements or falls back via Gemini `google_search` grounding when RSS is unavailable or hits YouTube's 15-item cap during conference drops.
3. **Gemini API Transcript Review & Summarization**
   - Uses the official `google-genai >= 3.8.0` Interactions API (`gemini-helium` by default) authenticated with the predefined Antigravity `$GEMINI_API_KEY` secret and Pydantic structured JSON output (`VideoSummary`).
   - 3-tier resilient pipeline per video:
     1. Native Gemini YouTube URL with `content_layers: ["transcript"]`.
     2. Native Gemini YouTube URL video understanding fallback.
     3. Local caption fetch (`youtube-transcript-api`) + Gemini text synthesis fallback.
4. **Markdown Archive & GitHub Pages (`docs/`)**
   - Saves each talk to `/<YYYY-MM-DD>/<video-slug>.md` with YAML frontmatter, TL;DR, numbered engineering learning points, concepts/tools, timestamped highlights, and actionable takeaways (deduplicated by `video_id`).
   - Compiles [`INDEX.md`](INDEX.md) and builds the full static GitHub Pages site directly into [`docs/`](docs/) (`docs/index.html`, `docs/<date>/<slug>/index.html`, `docs/feed.xml`, `docs/summaries.json`, `docs/.nojekyll`), then commits and pushes to `main`.

## Antigravity Setup (One-Time)

### 1. Configure the Predefined `GEMINI_API_KEY` Secret
In **Antigravity Project Settings → Environment / Credentials** (or `/credentials` in `agy --remote-agent`):
- **Env var:** `GEMINI_API_KEY`
- **Allowed host:** `generativelanguage.googleapis.com`
- **Auth type:** **Custom header** → Header name: **`x-goog-api-key`** *(Important: `generativelanguage.googleapis.com` rejects API keys sent via `Authorization: Bearer` with HTTP 401; use custom header `x-goog-api-key`.)*

### 2. Enable the `gemini-api` Plugin
Ensure the **`gemini-api`** plugin (and **`github`** plugin for pushing commits) are connected to this Antigravity project.

### 3. Schedule the Weekly Sunday 9:00 AM Job
- **Cloud Automation (Recommended — Antigravity Web / Remote Agents, runs even when your computer is off):**
  Open this project in Antigravity Web and run:
  ```text
  /automation Every Sunday at 9:00 AM Asia/Singapore (CRON_TZ=Asia/Singapore 0 9 * * 0), run the weekly-ai-engineer-digest skill (.agents/skills/weekly-ai-engineer-digest/SKILL.md) to retrieve all @aiDotEngineer YouTube videos from the last 7 days, summarize their transcripts via the Gemini API using $GEMINI_API_KEY into /<YYYY-MM-DD>/<video>.md, compile INDEX.md and the GitHub Pages site in docs/, run pytest, and commit and push to main.
  ```
  Then open the **Automations** tab, review permissions, toggle the automation **On**, and optionally click **Run Now** to verify.
- **Local Automation (Antigravity App):**
  Copy [`.agents/automations/weekly-ai-engineer-digest/sidecar.json`](.agents/automations/weekly-ai-engineer-digest/sidecar.json) to `~/.gemini/config/sidecars/weekly-ai-engineer-digest/sidecar.json` (add `workspace_uris` pointing to your local clone), then enable it in the **Automations** tab.

## Local / Manual Commands

```bash
pip install -e ".[dev]"

# Preview videos published on @aiDotEngineer in the last 7 days (no Gemini API call)
ai-engineer-summarizer run --days 7 --discovery-mode rss --dry-run

# Retrieve, summarize via Gemini API ($GEMINI_API_KEY), and build GitHub Pages into docs/
ai-engineer-summarizer run --days 7

# Synthesize a monthly PowerPoint-style reflection slide deck (reflections/<YYYY-MM>.md) and rebuild docs/
ai-engineer-summarizer reflect --month 2026-12 --site-dir docs

# Rebuild docs/ GitHub Pages site from existing /<date>/<video>.md and reflections/*.md files
ai-engineer-summarizer build-site --output-dir docs

# Run tests
pytest
```

## Monthly Reflection Automation

At the start of every month (recommended schedule: **1st of each month at 09:30 AM SGT**, `CRON_TZ=Asia/Singapore 30 9 1 * *`), Antigravity runs [`.agents/skills/monthly-ai-engineer-reflection/SKILL.md`](.agents/skills/monthly-ai-engineer-reflection/SKILL.md) (sidecar template: [`.agents/automations/monthly-ai-engineer-reflection/sidecar.json`](.agents/automations/monthly-ai-engineer-reflection/sidecar.json)) to classify 100% of the previous month's talks into themes (Products & Launches, Agentic Coding, Agent Management, Infrastructure & Inference, Trust & Search), write `reflections/<YYYY-MM>.md`, and compile the interactive slide deck into `docs/reflections/`. See [`reflections/README.md`](reflections/README.md) for the YAML schema and slide density guide.

## Repository Layout

```text
.
├── AGENTS.md                                                  # Workspace rules for Antigravity runs
├── .agents/
│   ├── skills/weekly-ai-engineer-digest/SKILL.md              # Weekly digest runbook skill
│   ├── skills/monthly-ai-engineer-reflection/SKILL.md         # Monthly reflection slide deck runbook skill
│   ├── automations/weekly-ai-engineer-digest/sidecar.json     # Sunday 09:00 SGT automation template
│   └── automations/monthly-ai-engineer-reflection/sidecar.json # Monthly 1st 09:30 SGT automation template
├── <YYYY-MM-DD>/
│   └── <video-slug>.md                                        # Generated per-talk learning notes
├── reflections/
│   ├── README.md                                              # Monthly reflection schema & automation guide
│   └── <YYYY-MM>.md                                           # Canonical monthly reflection slide deck source
├── INDEX.md                                                   # Compiled Markdown overview table
├── docs/                                                      # Built GitHub Pages site (served from main:/docs)
├── pyproject.toml
├── src/ai_engineer_summarizer/
│   ├── cli.py                                                 # CLI (`run`, `reflect`, `build-site`)
│   ├── models.py                                              # Pydantic schemas & dataclasses
│   ├── youtube.py                                             # Channel resolution, Atom RSS, transcript helper
│   ├── summarizer.py                                          # Gemini Interactions API discovery, talk & monthly reflection synthesis
│   ├── storage.py                                             # /<date>/<video>.md & reflections/<YYYY-MM>.md persistence, INDEX.md
│   └── site_builder.py                                        # GitHub Pages static site & slide deck generator + Atom feed
└── tests/
```
