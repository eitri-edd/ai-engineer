# AI Engineer Weekly YouTube Summarizer

Automated weekly pipeline that retrieves all videos published in the last 7 days on [AI Engineer (@aiDotEngineer)](https://www.youtube.com/@aiDotEngineer), reviews each video's transcript with the **Gemini Interactions API** (`google-genai`), saves structured learning notes to `/<YYYY-MM-DD>/<video-slug>.md`, updates `INDEX.md`, and publishes an interactive overview site on **GitHub Pages**.

## How It Works

1. **Weekly Discovery (Last 7 Days)**
   - Runs every Sunday at **08:00 UTC** via [`.github/workflows/weekly-summarize.yml`](.github/workflows/weekly-summarize.yml) (or on demand via **Actions → Run workflow**).
   - Uses `hybrid` discovery by default: fetches the authoritative YouTube Atom RSS feed for `@aiDotEngineer` (`UCLKPca3kwwd-B59HNr-_lvA`) and supplements or falls back via Gemini `google_search` grounding when RSS is unavailable or hits YouTube's 15-item cap during conference drops. You can also choose `--discovery-mode gemini` or `--discovery-mode rss`.
2. **Transcript Review & Learning Points (Gemini API)**
   - Uses the official `google-genai` SDK (`>= 3.8.0`) Interactions API with `gemini-helium` by default (configurable via `--model` / `GEMINI_MODEL`) and Pydantic structured JSON output.
   - Uses a resilient 3-tier review pipeline per video:
     1. Native Gemini YouTube URL with transcript-layer processing (`content_layers: ["transcript"]`).
     2. Native Gemini YouTube URL video understanding fallback (`{"type": "video", "uri": url}`).
     3. Local caption fetch (`youtube-transcript-api`) + Gemini text synthesis fallback.
3. **Repository Storage (`/<date>/<video>.md`)**
   - Writes each talk to `<YYYY-MM-DD>/<video-slug>.md` with YAML frontmatter, TL;DR, numbered engineering learning points, technical stack/tools, timestamped highlights, and actionable takeaways.
   - Deduplicates by `video_id` so re-runs never duplicate existing summaries unless `--force` is passed.
   - Compiles a root [`INDEX.md`](INDEX.md) table grouped by week.
4. **GitHub Pages Publishing**
   - Compiles all `/<date>/<video>.md` files into a static site (`_site/`) with weekly sections, instant search, topic tag filters, light/dark mode toggle, per-talk reading pages with table of contents, `summaries.json`, and an Atom RSS feed (`feed.xml`).
   - Deployed automatically via GitHub Actions (`actions/deploy-pages`) in both [`weekly-summarize.yml`](.github/workflows/weekly-summarize.yml) and [`deploy-pages.yml`](.github/workflows/deploy-pages.yml).

## One-Time Setup

1. Add your Gemini API key as a repository secret named **`GEMINI_API_KEY`**:
   - Go to **Settings → Secrets and variables → Actions → New repository secret**, or run:
     ```bash
     gh secret set GEMINI_API_KEY
     ```
2. Ensure **Settings → Pages → Source** is set to **GitHub Actions** (already configured for this repository).
3. Trigger your first run manually from **Actions → Weekly YouTube Summarizer & Publish → Run workflow** (or wait for Sunday 08:00 UTC).

## Local Usage

```bash
pip install -e ".[dev]"

# Preview videos published on @aiDotEngineer in the last 7 days without calling Gemini
ai-engineer-summarizer run --days 7 --discovery-mode rss --dry-run

# Summarize the last 7 days with Gemini API and build GitHub Pages locally
export GEMINI_API_KEY="your-key"
ai-engineer-summarizer run --days 7 --build-site

# Rebuild the static site from existing /<date>/<video>.md files
ai-engineer-summarizer build-site --output-dir _site
python3 -m http.server 8000 --directory _site

# Run automated tests
pytest
```

## Repository Layout

```text
.
├── .github/workflows/
│   ├── weekly-summarize.yml   # Weekly cron + manual trigger: summarize, commit, publish
│   └── deploy-pages.yml       # Build, test, and publish GitHub Pages on push to main
├── <YYYY-MM-DD>/
│   └── <video-slug>.md        # Generated per-talk learning notes
├── INDEX.md                   # Compiled Markdown overview table
├── pyproject.toml
├── src/ai_engineer_summarizer/
│   ├── cli.py                 # CLI entrypoint (`run`, `build-site`)
│   ├── models.py              # Pydantic schemas and dataclasses
│   ├── youtube.py             # Channel resolution, Atom RSS parser, transcript helper
│   ├── summarizer.py          # Gemini Interactions API discovery & 3-tier summarizer
│   ├── storage.py             # /<date>/<video>.md writer, parser, and INDEX.md builder
│   └── site_builder.py        # GitHub Pages static site generator + Atom feed
└── tests/
```
