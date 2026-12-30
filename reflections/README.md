# Monthly Reflections — Schema & Automation Instructions

This directory stores the canonical Markdown source files (`reflections/<YYYY-MM>.md`) that power the interactive, PowerPoint-style **Monthly Reflection Slide Decks** published to GitHub Pages at:

- Latest deck: [`https://eitri-edd.github.io/ai-engineer/reflections/`](https://eitri-edd.github.io/ai-engineer/reflections/)
- Permanent month archive: `https://eitri-edd.github.io/ai-engineer/reflections/<YYYY-MM>/`

For the full end-to-end scheduled runbook executed by Google Antigravity, see [`.agents/skills/monthly-ai-engineer-reflection/SKILL.md`](../.agents/skills/monthly-ai-engineer-reflection/SKILL.md).

---

## Automated Generation Command

Run at the start of each new month (automatically scheduled for the **1st of every month at 09:30 SGT** via `.agents/automations/monthly-ai-engineer-reflection/sidecar.json`):

```bash
# Synthesize the previous calendar month automatically via Gemini Interactions API (gemini-helium)
ai-engineer-summarizer reflect --site-dir docs

# Or target a specific month explicitly (use --force to regenerate an existing file)
ai-engineer-summarizer reflect --month 2026-12 --model gemini-helium --site-dir docs

# Rebuild the static slide decks after manual Markdown/YAML edits (no Gemini API call)
ai-engineer-summarizer build-site --output-dir docs
```

---

## Canonical File Format (`reflections/<YYYY-MM>.md`)

Every file in `reflections/` named `YYYY-MM.md` combines structured **YAML frontmatter** (parsed by `src/ai_engineer_summarizer/storage.py` and compiled into slides by `site_builder.py`) with a human-readable **Markdown body** for browsing directly on GitHub.

### YAML Frontmatter Schema

```yaml
---
month: '2026-12'                           # Required: YYYY-MM
month_label: December 2026                 # Human display label
headline: 4-8 word cover thesis            # Slide 01 display H1
subtitle: 2-sentence executive summary     # Slide 01 supporting lead
talk_count: 26                             # Total archived talks in the month
insight_count: 104                         # Total preview insights across talks
product_count: 6                           # Spotlighted products / launches
model: gemini-helium                       # Synthesis model
generated_at: '2026-12-30T04:15:00+00:00'  # UTC ISO timestamp
macro_shifts:                              # Slide 02 left column (3-4 items)
  - title: Concise Macro Shift Title
    detail: 1-2 sentence cross-talk synthesis.
groups:                                    # Slides 03..(2 + 2*N): 4-6 balanced clusters
  - id: products                           # Kebab-case slug
    name: Products & Launches              # Display group title
    tagline: 1-line executive thesis for this cluster.
    key_takeaways:                         # 3-4 cross-talk synthesis takeaways (odd Navy slide)
      - Concrete cross-talk insight citing real tools/benchmarks.
    metrics:                               # 2-3 quantitative proof points (odd Navy slide)
      - value: '+4.4 pts'
        label: PR quality lift on Codex
        source: RelateDB + Tracetoon
    spotlight_items:                       # Pill badges for tools/products/patterns
      - Kiro Crew (AWS)
      - Sonar Gitar
    talks:                                 # Every classified talk (even Ice grid slide)
      - video_id: 5jxA7FRxFso              # Exact 11-char YouTube video_id
        title: Build Your First Kiro Crew App
        published_date: '2026-12-16'
        speakers: Arundeep Nagaraj & Dan Kiuna · AWS
        key_learning: Crisp 1-2 sentence engineering takeaway for the slide card.
        highlight_tag: Kiro Crew OSS       # 2-4 word badge
        page_path: 2026-12-16/build-your-first-kiro-crew-app-arundeep-nagaraj-dan-kiuna-aws/index.html
playbook:                                  # Final Navy slide (4-6 concrete actions)
  - title: Imperative Engineering Practice
    detail: 1-2 sentence concrete adoption guidance.
    category: Agentic Coding
---
```

---

## Slide Deck Structure Compiled From Each File

`site_builder.py` deterministically compiles each `reflections/<YYYY-MM>.md` into an alternating **Deep Midnight Navy / Light Ice-Blue** widescreen slide deck (`2 + 2 × groups + 1` slides):

1. **Slide 01 (Navy — Cover):** Headline, subtitle, `hero-prism.webp` backdrop, and 4 KPI counters (`Talks Reviewed`, `Theme Clusters`, `Key Insights`, `Products Spotlighted`).
2. **Slide 02 (Ice — Executive Map):** Macro shifts alongside an interactive category bar chart where clicking any bar jumps directly to that theme's slides.
3. **Slides 03..2N+2 (Alternating Navy / Ice pairs per theme):**
   - **Synthesis Slide (Navy):** Group thesis, 3–4 cross-talk takeaways, standout metrics, and spotlight pills.
   - **Talk-by-Talk Learnings Slide (Ice):** Scannable card grid listing every talk classified in the group with highlight tag, publish date, speaker attribution, distilled key learning, and direct link to its full notes page.
4. **Final Slide (Navy — Engineering Playbook):** 4–6 concrete practices to adopt next month plus a CTA back to the full talk archive.

### Interactive Controls Supported Out of the Box

- **Keyboard:** `←` / `→` (or `PageUp` / `PageDown`), `Home` / `End`, `G` (PowerPoint Slide Grid overview), `F` (Fullscreen presentation mode), `Esc` (close grid/fullscreen).
- **Touch / Trackpad:** Native horizontal CSS scroll-snap (`scroll-snap-type: x mandatory`) with `overscroll-behavior-x: contain`.
- **Deep Linking & Printing:** Syncs `#slide-N` URL hash for sharing specific slides and includes `@media print` page breaks for one-slide-per-page PDF export.
