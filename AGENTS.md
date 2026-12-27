# Antigravity Agent Instructions — AI Engineer Weekly Digest

This repository is maintained by **Google Antigravity** on a weekly schedule (every **Sunday at 09:00 SGT**, `CRON_TZ=Asia/Singapore 0 9 * * 0`) rather than GitHub Actions pipelines.

## Key Conventions

- **Runbook Skill**: Follow `.agents/skills/weekly-ai-engineer-digest/SKILL.md` for every scheduled or manual weekly summarization run.
- **Gemini API Access**: Use the `gemini-api` plugin (`google-genai >= 3.8.0` Interactions API, default model `gemini-helium`) authenticated via the predefined `$GEMINI_API_KEY` secret in Antigravity (never print or log the secret; host `generativelanguage.googleapis.com` requires custom header `x-goog-api-key`).
- **Summary Layout**: Persist every summarized talk to `/<YYYY-MM-DD>/<video-slug>.md` at the repository root and update `INDEX.md`.
- **GitHub Pages Publishing**: Compile the static site directly into `docs/` (tracked in Git on `main`). GitHub Pages is configured to serve directly from `main` → `/docs` at `https://eitri-edd.github.io/ai-engineer/` with zero CI pipelines.
- **Design System**: Follow `design.md` for all GitHub Pages visual, layout, typographic, asset, and interaction changes in `src/ai_engineer_summarizer/site_builder.py` and `src/ai_engineer_summarizer/static/`.
- **Verification**: Run `pytest -q` before committing and pushing to `origin/main`.
