# AI Engineer Digest — GitHub Pages Design System (`design.md`)

This document is the authoritative visual, layout, typographic, asset, and interaction specification for the **AI Engineer Digest** GitHub Pages site (`docs/`, compiled by [`src/ai_engineer_summarizer/site_builder.py`](src/ai_engineer_summarizer/site_builder.py)). All future commits that modify templates, styles, visual assets, or client-side interactions must follow these rules.

---

## 1. Visual Identity & Design Principles

**Identity Name:** *Luminous Glacial AI*  
**Aesthetic Goal:** A minimalist, enterprise-ready AI-native product aesthetic—clean, intelligent, visually immersive, approachable, and trustworthy without sci-fi clichés.

### Core Principles
1. **Glacial Clarity First:** Anchor the experience in crisp white (`#F8FBFF`) and glacial ice-blue (`#EEF5FF`) surfaces, accented by deep midnight navy (`#07142B`), royal blue (`#1D4ED8`), and electric blue (`#2563EB` / `#3B82F6`).
2. **Atmospheric Depth Without Noise:** Create depth using smooth, multi-stop radial mesh gradients, soft ambient studio glows, subtle glassmorphism (`blur(10px–14px)`), and layered floating components.
3. **Asymmetrical Modular Contrast:** Organize information into a 12-column asymmetrical bento grid that alternates between **Light Ice-Blue Porcelain** surfaces (~65–70% of visual area) and **Deep Midnight Navy Gradient** anchor cards (~30–35%).
4. **Precision Typography & Oversized Telemetry:** Pair bold, tightly tracked geometric headlines with oversized tabular numerical metrics and restrained supporting copy.
5. **Integrated Imagery:** Blend 3D optical glass renders and talk media seamlessly into card compositions using soft masks, scrims, and subtle optical framing markers—never as disconnected decorative stickers.

---

## 2. Color System & Design Tokens

The site declares `<meta name="color-scheme" content="light dark">` and `:root { color-scheme: light dark; }`, using CSS `light-dark()` backed by raw palette custom properties so both **Light Mode** (the signature glacial-blue identity) and **Dark Mode** (luminous midnight-navy adaptation) remain cohesive and WCAG AA compliant (`>= 4.5:1` for body text, `>= 3:1` for large text and UI controls).

### 2.1 Core Palette

| Role | Token | Light Mode (Signature) | Dark Mode (Adaptive) | Usage |
| :--- | :--- | :--- | :--- | :--- |
| Canvas Base | `--bg-canvas` | `#F8FBFF` | `#050C1B` | Page background underneath atmospheric radial mesh |
| Ice Surface (Primary) | `--bg-surface` | `rgba(255, 255, 255, 0.86)` | `rgba(11, 23, 48, 0.84)` | Standard bento cards, reading surfaces, toolbar |
| Glacial Subtle | `--bg-surface-subtle` | `#EEF5FF` | `#0E1E3D` | Secondary panels, tags, code backgrounds, card footers |
| Ice Surface Hover | `--bg-surface-hover` | `#F4F9FF` | `#12264D` | Hover tint on interactive light/standard surfaces |
| Navy Anchor Start | `--navy-950` | `#061226` | `#0B1B3B` | Deep midnight navy gradient card origin |
| Navy Anchor Mid | `--navy-900` | `#0E244D` | `#122B5C` | Deep midnight navy gradient midpoint |
| Navy Anchor End | `--navy-800` | `#163B7E` | `#1B438F` | Deep midnight navy luminous horizon |
| Royal Blue Accent | `--accent` | `#1D4ED8` | `#60A5FA` | Links, active indicators, focus outlines, primary actions |
| Electric Blue Accent | `--accent-bright` | `#2563EB` | `#38BDF8` | Primary gradient endpoints, telemetry highlights |
| Accent Hover | `--accent-hover` | `#1E40AF` | `#93C5FD` | Interactive hover state for links and controls |
| Accent Soft Fill | `--accent-soft` | `rgba(37, 99, 235, 0.09)` | `rgba(96, 165, 250, 0.16)` | Active filter pills, subtle badges |
| Ink Primary | `--ink-primary` | `#0A1628` | `#F1F6FF` | Headlines, body prose, primary labels |
| Ink Secondary | `--ink-secondary` | `#3B4E6B` | `#B3C7E6` | Descriptions, metadata, supporting copy |
| Ink Muted | `--ink-muted` | `#5F7392` | `#7E98BF` | Timestamps, secondary captions, subtle labels |
| Hairline Border | `--border-subtle` | `rgba(15, 39, 82, 0.09)` | `rgba(147, 197, 253, 0.14)` | Card frames, dividers, input borders |
| Strong Border | `--border-strong` | `rgba(29, 78, 216, 0.24)` | `rgba(147, 197, 253, 0.30)` | Hover borders, active control outlines |

### 2.2 Atmospheric Mesh Gradients & Surface Recipes

- **Page Ambient Mesh (Light):**
  ```css
  background-image:
    radial-gradient(ellipse 68% 48% at 88% -6%, rgba(59, 130, 246, 0.14), transparent 62%),
    radial-gradient(ellipse 56% 42% at 6% 18%, rgba(147, 197, 253, 0.22), transparent 64%),
    radial-gradient(ellipse 52% 40% at 50% 100%, rgba(219, 234, 254, 0.34), transparent 70%);
  ```
- **Page Ambient Mesh (Dark):**
  ```css
  background-image:
    radial-gradient(ellipse 66% 44% at 85% -8%, rgba(37, 99, 235, 0.24), transparent 60%),
    radial-gradient(ellipse 54% 40% at 8% 20%, rgba(14, 165, 233, 0.14), transparent 64%),
    radial-gradient(ellipse 60% 38% at 50% 100%, rgba(30, 64, 175, 0.18), transparent 68%);
  ```
- **Deep Midnight Navy Gradient Card (`.bento-card--navy`):**
  ```css
  background:
    radial-gradient(circle at 86% 14%, rgba(56, 189, 248, 0.22), transparent 48%),
    linear-gradient(145deg, var(--navy-950) 0%, var(--navy-900) 52%, var(--navy-800) 100%);
  color: #F8FBFF;
  border: 1px solid rgba(147, 197, 253, 0.18);
  ```
- **Subtle Glassmorphism Surface (`.glass-surface`):**
  - Keep blur restrained (`backdrop-filter: blur(12px) saturate(135%)`).
  - Maintain `>= 80%` fill opacity so text remains crisp over atmospheric gradients without muddy bleed-through.
- **Diffused Shadows:**
  - Resting card shadow: `0 1px 2px rgba(7, 20, 43, 0.04), 0 12px 32px -8px rgba(15, 39, 82, 0.08)` (light) / `0 2px 6px rgba(2, 6, 18, 0.38), 0 18px 40px -10px rgba(2, 8, 23, 0.56)` (dark).
  - Hover elevation shadow: `0 4px 10px rgba(7, 20, 43, 0.06), 0 22px 46px -12px rgba(29, 78, 216, 0.16)` (light) / `0 8px 18px rgba(2, 6, 18, 0.45), 0 26px 52px -12px rgba(37, 99, 235, 0.24)` (dark).

---

## 3. Typography

Use modern geometric sans-serif typography paired with a crisp technical monospace for timestamps, metrics, and metadata.

| Category | Font Stack | Weight | Scale & Line Height | Tracking |
| :--- | :--- | :--- | :--- | :--- |
| Display Headline (`h1`) | `"Manrope", "Inter", system-ui, sans-serif` | `700` | `clamp(2.2rem, 4.4vw, 3.45rem)` / `1.06` | `-0.035em` |
| Section Heading (`h2`) | `"Manrope", "Inter", system-ui, sans-serif` | `700` | `clamp(1.35rem, 2.2vw, 1.75rem)` / `1.18` | `-0.025em` |
| Card Heading (`h3`) | `"Manrope", "Inter", system-ui, sans-serif` | `650` | `clamp(1.12rem, 1.5vw, 1.38rem)` / `1.24` | `-0.02em` |
| Oversized Metric | `"Manrope", "Inter", system-ui, sans-serif` | `700` | `clamp(2.2rem, 3.6vw, 3.1rem)` / `1.0` | `-0.04em` (`tabular-nums`) |
| Body Copy | `"Inter", system-ui, sans-serif` | `400`–`500` | `1rem` (`1.03rem` in article prose) / `1.65`–`1.75` | `0` (`cv02, cv03, cv04, cv11`) |
| Eyebrow / Overline | `"Inter", system-ui, sans-serif` | `600` | `0.74rem` / `1.2` | `+0.09em` (uppercase) |
| Technical Mono | `"JetBrains Mono", ui-monospace, monospace` | `400`–`600` | `0.75rem`–`0.85rem` / `1.45` | `0` (`tabular-nums`) |

### Typographic Rules
- Every page has exactly **one `<h1>`** and a strictly sequential heading hierarchy (`h1 -> h2 -> h3`).
- Keep headlines concise (3–7 words for hero copy) and limit body copy inside hero and archive cards to brief scannable summaries (3-line clamp on card TL;DR).
- Never use gradient-filled text on headlines; rely on crisp high-contrast ink (`#0A1628` on light, `#F8FBFF` on navy).

---

## 4. Layout, Spacing & Asymmetrical Bento Architecture

### 4.1 Grid & Container System
- **Max Container Width:** `76rem` (`1216px`) with fluid horizontal gutters (`width: min(100% - 2rem, 76rem)` on mobile, `min(100% - 3rem, 76rem)` on tablet/desktop).
- **Reading Column Width:** `48rem` (`768px`) on summary detail pages.
- **Border Radii:**
  - Large Bento Cards: `24px` (`--radius-xl`)
  - Standard Cards / Inputs / Controls: `16px` (`--radius-lg`)
  - Nested Media / Callouts: `12px` (`--radius-md`)
  - Pills / Chips: `999px` (`--radius-pill`)
- **Spacing Rhythm:** Built on an 8px-aligned `rem` scale (`0.5rem`, `0.75rem`, `1rem`, `1.25rem`, `1.5rem`, `2rem`, `3rem`, `4rem`). Generous internal card padding (`1.5rem`–`2.25rem`).

### 4.2 Responsive Breakpoints & Container Queries
- **Mobile (`< 44rem` / `< 704px`):** Single-column vertical stack with full-width bento cards, streamlined navigation, and generous touch targets (`min-block-size: 44px` under `@media (pointer: coarse)`).
- **Tablet (`44rem` – `63.99rem`):** 6-column asymmetrical grid; hero and featured cards adapt cleanly without crowding.
- **Desktop (`>= 64rem` / `>= 1024px`):** Full **12-column asymmetrical bento grid** with `1.25rem` (`20px`) gaps.
- **Component Container Queries:** Every talk card establishes `container: talk-card / inline-size;`. On desktop, cards at least 26rem wide place the thumbnail beside the title. At 48rem, the summary and tags also move beside the thumbnail.
- **DOM Order Guarantee:** Never use `grid-auto-flow: dense` on interactive cards so keyboard focus order always matches visual reading order.

### 4.3 Overview Page Composition (`docs/index.html`)

The main page focuses strictly on derived AI Engineer talk content—pipeline, model, extraction, and build metadata are kept off the overview and placed on [`docs/how-it-works/index.html`](#45-how-it-works--pipeline-architecture-page-docshow-it-worksindexhtml).

```text
+-------------------------------------------------------------------------+
| Sticky Glass Navigation Bar: Brand Mark + Title | Overview How It Works |
|                                                   YouTube RSS GitHub ◐  |
+-------------------------------------------------------------------------+
| HERO BENTO GRID (12 Columns on Desktop)                                 |
| +---------------------------------------+ +---------------------------+ |
| | Cols 1-7, Rows 1-2 (Light Ice-Blue)   | | Cols 8-12, Row 1 (Navy)   | |
| | Eyebrow + Concise H1 + Content Lead   | | 3D Glass Prism Visual +   | |
| | Primary CTA + Secondary CTA           | | Optical Corner Reticle +  | |
| | Integrated 3D Optical Core (bottom-R) | | Floating Latest Talk Card | |
| |                                       | +---------------------------+ |
| |                                       | +------------+ +------------+ |
| |                                       | | Cols 8-9.5 | | Cols 9.5-12| |
| |                                       | | Ice Card:  | | Navy Card: | |
| |                                       | | 09 Talks   | | 36 Insights| |
| |                                       | | + Sparkbar | | + Topics   | |
| +---------------------------------------+ +------------+ +------------+ |
+-------------------------------------------------------------------------+
| Floating Glass Discovery Bar: Search Input | Week Select | Results Meta |
| Balanced Topic Filter Pills (`flex-wrap: wrap; flex-wrap: balance;`)    |
+-------------------------------------------------------------------------+
| WEEKLY ARCHIVE BENTO GRID (Repeated per ISO Week)                       |
| Desktop rows adapt to the visible talks after filtering.               |
| 1 talk     | 12 columns with the summary beside the thumbnail          |
| 2 talks    | 6/6 columns with compact side-by-side previews            |
| 3+ talks   | 4/4/4 columns with 16:9 thumbnails above the titles       |
| Show the insight count on desktop. Keep the full list on detail pages. |
+-------------------------------------------------------------------------+
```

### 4.4 Talk Detail Page Composition (`docs/<date>/<slug>/index.html`)
- **Semantic Breadcrumb Bar:** `<nav aria-label="Breadcrumbs"><ol>...</ol></nav>` linking Overview → Week anchor → Current Date (`aria-current="page"`).
- **Asymmetrical 12-Column Article Hero Bento:**
  - **Cols 1–7 (Light Ice-Blue Surface):** Date & reading-time chips, `<h1>` talk title, speaker attribution, topic tags, and action buttons (`Watch on YouTube`, `Source Markdown`).
  - **Cols 8–12 (Deep Midnight Navy Surface):** Integrated 16:9 YouTube preview framed with subtle optical recognition brackets, floating glass `Watch full talk` trigger pill, and content counts (`key insights`, `concepts & tools`).
- **Two-Column Content Shell (`minmax(0, 48rem) minmax(15rem, 18rem)` on desktop):**
  - **Main Reading Card:** Clean white/ice elevated card with generous margins, clear section borders, royal-blue accent blockquotes, and responsive horizontal-scroll timestamp tables (`<th scope="col">`).
  - **Sticky Aside Stack:**
    1. *On This Page* (Light ice glass TOC card)
    2. *Stack & Concepts* (Deep midnight navy contrast card with luminous sky-blue concept pills)
    3. *At a Glance* (Compact ice-blue insights & read-time readout)

### 4.5 How It Works / Pipeline Architecture Page (`docs/how-it-works/index.html`)
Dedicated page housing all extraction, model, automation, and build provenance metadata removed from the main and talk pages:
- **Asymmetrical 12-Column Hero Bento:** Narrative explanation (Ice, Cols 1–7) paired with a Midnight Navy *Pipeline Specifications* readout (Orchestrator, Schedule, Synthesis, Default Model, Last Build UTC).
- **Visual Architecture Diagram Card (Full-Width Midnight Navy):** Accessible inline SVG flowchart (`role="img"`, `<title>`, `<desc>`, `<figure>`/`<figcaption>`) illustrating all 4 derivation stages (Weekly Trigger → Hybrid Discovery → 3-Tier Gemini Synthesis & Schema Validation → Markdown Archive & GitHub Pages Compiler) inside a touch-scrollable frame on narrow viewports.
- **4-Stage Deep Dive Bento Grid:** 6/6 asymmetrical breakdown of Hybrid Discovery, the 3-Tier Gemini Interactions waterfall, Canonical Markdown archival, and Static Compilation.
- **Archive Provenance & Build Telemetry Table:** Dynamic summary pills plus a semantic `<table>` (`<caption>`, `<th scope="col">`) listing each archived talk's model, extraction tier, synthesis timestamp, and source Markdown link alongside machine-readable artifact links (`summaries.json`, `feed.xml`).

### 4.6 Monthly Reflection Slide Deck Page (`docs/reflections/index.html` & `docs/reflections/<YYYY-MM>/index.html`)
A PowerPoint-style widescreen slide presentation synthesizing all talks from a calendar month into balanced thematic clusters (`Products & Launches`, `Agentic Coding & Verification`, `Agent Management & Orchestration`, `Agent Infrastructure & Inference`, `Trust, Security & Agent Search`):
- **Main Page Entry Points:** Linked from the sticky header navigation (`Monthly Reflection`), a dedicated Midnight Navy **Monthly Reflection Spotlight Banner** directly beneath the Overview Hero Bento (showing slide count, talk count, theme pills, and CTA), the hero secondary CTA, and the site footer.
- **Presentation Topbar:** Breadcrumbs (`Overview → Monthly Reflection → <Month>`), month switcher `<select>` when multiple months exist, `Slide Grid (G)` overview toggle, `Present (F)` fullscreen trigger, and `Source .md ↗` link.
- **Horizontal Scroll-Snap Stage (`.deck-track`):** Native `scroll-snap-type: x mandatory` and `overscroll-behavior-x: contain`, alternating **Deep Midnight Navy** (Cover, Category Syntheses, Closing Engineering Playbook) and **Light Ice-Blue Porcelain** (Executive Map & Interactive Jump Bar Chart, Category Talk-by-Talk Learnings Grids) slides.
- **Deck Navigation Dock (`.deck-dock`):** Previous/Next buttons with finite-end focus redirection, live `NN / MM` counter and slide title, accessible dot/pill slide markers (`>= 24×24px` target size, non-color-only active pill indicator with `aria-current="true"`), and a polite visually hidden live status announcer settled via `scrollend` (with debounced `scroll` fallback).
- **PowerPoint Slide Sorter & Print Export:** `G` toggles a 3-column miniature slide grid for random access; `@media print` formats slides cleanly one per page for PDF export.

---

## 5. Visual Assets & Intelligent Overlays

### 5.1 Bundled Static 3D Assets
Stored in [`src/ai_engineer_summarizer/static/`](src/ai_engineer_summarizer/static/) and copied automatically into `docs/assets/` by `build_site()`:

| Asset | Dimensions & Format | Integration Surface | Purpose |
| :--- | :--- | :--- | :--- |
| `hero-prism.webp` | `1344 × 756` WebP (~45 KB) | Hero Midnight Navy Spotlight Card (`fetchpriority="high"`, eager) | Translucent frosted optical glass & sapphire crystalline 3D render integrated with optical reticle overlay |
| `optical-core.webp` | `1152 × 864` WebP (~22 KB) | Hero Primary Ice-Blue Card (`decoding="async"`) | Minimalist frosted crystal discs & cobalt glass sphere blended into porcelain background via soft edge masking |

### 5.2 Optical Framing & Data Visualization Elements
- **Subtle Recognition Brackets:** Crisp `1px` corner viewfinder marks (`rgba(147, 197, 253, 0.42)`) inside dark navy media frames to evoke intelligent video transcript indexing without loud HUD clutter.
- **Restrained Optical Scan Accent:** A whisper-thin luminous blue hairline sheen (`opacity <= 0.35`) subtly integrated along the media edge; static by default and softly animated only under `@media (prefers-reduced-motion: no-preference)`.
- **Inline Telemetry Sparkbar:** Minimal inline SVG bar chart (`aria-hidden="true"`) inside the oversized metrics card visualizing weekly insight density across archived talks.
- **Image Loading Priority:**
  - Primary LCP hero image (`hero-prism.webp` on index, video hero thumbnail on detail pages) uses `fetchpriority="high"` and **never** uses `loading="lazy"`.
  - Below-the-fold archive thumbnails use `loading="lazy"` and `decoding="async"` with explicit `width` and `height` attributes to eliminate Cumulative Layout Shift (CLS).

---

## 6. Interaction, Motion & Accessibility

### 6.1 Hover & Micro-Interactions
- **Timing Curve:** `--ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1)` with fast (`180ms`) and smooth (`280ms`) durations.
- **Card Elevation:** Subtle `translateY(-3px)`, diffused shadow expansion, hairline border brightening, and gentle media zoom (`scale(1.025)`).
- **Button Polish:** Subtle vertical lift (`translateY(-1px)`) and royal-to-electric gradient sheen shift on hover.
- **Compositor-Only Motion:** Animate only `transform` and `opacity` (plus non-layout color/border/shadow transitions). Never animate `scrollbar-color` or layout-triggering dimensions.

### 6.2 Reduced Motion & View Transitions
- Default every element to its **final visible static state** (`opacity: 1`).
- Opt into staggered card entrance motion and cross-document `@view-transition { navigation: auto; }` strictly inside `@media (prefers-reduced-motion: no-preference)`.
- Never include rapid flashing (`> 3 Hz`) or unbounded auto-playing distractions.

### 6.3 Accessibility Floor (WCAG 2.1 AA+)
- **Skip Link:** Provide `<a href="#main-content" class="skip-link visually-hidden">Skip to main content</a>` targeting `<main id="main-content">`.
- **Landmarks:** Single `<main>`, labeled `<nav aria-label="...">`, semantic `<header>`, `<aside>`, and `<footer>`.
- **Keyboard Focus:** High-contrast `:focus-visible` ring (`2px solid var(--accent); outline-offset: 3px;`) preserved across all interactive controls, links, cards, and inputs.
- **Accessible Names:** Explicit `<label for="...">` on search and filter controls, `aria-pressed` on toggleable topic pills, `aria-live="polite"` on live filter counts, `alt=""` on decorative visuals, and `aria-hidden="true"` on decorative inline SVGs.
- **Touch Targets:** Minimum `24×24px` everywhere and `min-block-size: 44px` on coarse pointers (`@media (pointer: coarse)`).

---

## 7. Explicit Guardrails — What to Avoid

Future commits MUST NOT introduce:
1. **Excessive neon effects:** No glowing outer neon shadows, cyan/magenta cyberpunk trails, or harsh fluorescent text.
2. **Heavy glassmorphism or muddy blur:** No `blur(> 16px)` or low-opacity translucent cards that harm text contrast.
3. **Generic stock illustrations or icon-stuffed cards:** Never decorate bento tiles with arbitrary generic icons or flat clip-art.
4. **Overcrowded dashboards:** Keep each bento card focused on a single primary focal point (one metric, one narrative, or one talk).
5. **Cliché AI-landing tropes:** No purple-on-dark gradients, no pulsing status-dot biscuit pills above headlines, no gradient text fills on headlines, no wireframe gridline page backgrounds, and no triple-nested rounded cards.
6. **Excessive copy:** Keep card descriptions concise, scannable, and strictly hierarchy-driven.

---

## 8. Implementation & Verification Checklist for Future Commits

Whenever modifying `src/ai_engineer_summarizer/site_builder.py` or `src/ai_engineer_summarizer/static/`:
1. Ensure all CSS tokens remain organized in `@layer reset, tokens, base, layout, components, utilities;`.
2. Preserve `<meta name="color-scheme" content="light dark">` and the zero-FOUC theme bootstrap script.
3. Rebuild the static GitHub Pages bundle with:
   ```bash
   ai-engineer-summarizer build-site --output-dir docs
   ```
4. Run the test suite:
   ```bash
   pytest -q
   ```
5. Verify both **desktop (`1440×900`)** and **mobile (`390×844`)** viewports in light and dark modes for visual balance, zero horizontal overflow, clean bento alignment, and legible contrast.
