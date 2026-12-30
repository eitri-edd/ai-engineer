"""Static site generator compiling /<date>/<video>.md summaries into GitHub Pages.

Implements the Luminous Glacial AI modular bento-grid design system specified in design.md.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import markdown

from .models import MonthlyReflectionDocument, SummaryDocument
from .storage import load_all_reflections, load_all_summaries, week_bucket, write_overview_index_md

DEFAULT_REPO_URL = "https://github.com/eitri-edd/ai-engineer"
DEFAULT_CHANNEL_URL = "https://www.youtube.com/@aiDotEngineer"
STATIC_ASSETS_DIR = Path(__file__).resolve().parent / "static"

FOUC_SCRIPT = """<script>
try {
  var saved = localStorage.getItem("color-scheme");
  if (saved === "light" || saved === "dark") {
    document.querySelector('meta[name="color-scheme"]').content = saved;
  }
} catch (e) {}
</script>"""

STYLES_CSS = """@layer reset, tokens, base, layout, components, utilities;

@media (prefers-reduced-motion: no-preference) {
  @view-transition {
    navigation: auto;
  }
}

:root {
  color-scheme: light dark;

  &:has(> head > meta[name="color-scheme"][content="dark"]) {
    color-scheme: dark;
  }
  &:has(> head > meta[name="color-scheme"][content="light"]) {
    color-scheme: light;
  }
}

@layer reset {
  *, *::before, *::after {
    box-sizing: border-box;
  }

  html {
    -webkit-text-size-adjust: 100%;
    scrollbar-gutter: stable;
  }

  body, h1, h2, h3, h4, p, ul, ol, figure, blockquote {
    margin: 0;
  }

  img, svg {
    display: block;
    max-inline-size: 100%;
  }

  button, input, select {
    font: inherit;
    color: inherit;
  }
}

@layer tokens {
  :root {
    --font-display: "Manrope", "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --font-sans: "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;

    /* Raw palette tokens */
    --canvas-light: #f8fbff;
    --canvas-dark: #050c1b;

    --surface-light: rgba(255, 255, 255, 0.86);
    --surface-dark: rgba(11, 23, 48, 0.84);

    --surface-ice-light: #eef5ff;
    --surface-ice-dark: #0e1e3d;

    --surface-hover-light: #f4f9ff;
    --surface-hover-dark: #132852;

    --navy-950-light: #061226;
    --navy-950-dark: #0b1b3b;
    --navy-900-light: #0e244d;
    --navy-900-dark: #122b5c;
    --navy-800-light: #163b7e;
    --navy-800-dark: #1b438f;

    --accent-light: #1d4ed8;
    --accent-dark: #60a5fa;
    --accent-bright-light: #2563eb;
    --accent-bright-dark: #38bdf8;
    --accent-hover-light: #1e40af;
    --accent-hover-dark: #93c5fd;
    --accent-soft-light: rgba(37, 99, 235, 0.09);
    --accent-soft-dark: rgba(96, 165, 250, 0.16);
    --accent-border-light: rgba(37, 99, 235, 0.28);
    --accent-border-dark: rgba(96, 165, 250, 0.36);

    --ink-primary-light: #0a1628;
    --ink-primary-dark: #f1f6ff;
    --ink-secondary-light: #3b4e6b;
    --ink-secondary-dark: #b3c7e6;
    --ink-muted-light: #5f7392;
    --ink-muted-dark: #7e98bf;

    --border-subtle-light: rgba(15, 39, 82, 0.09);
    --border-subtle-dark: rgba(147, 197, 253, 0.14);
    --border-strong-light: rgba(29, 78, 216, 0.24);
    --border-strong-dark: rgba(147, 197, 253, 0.30);

    --mesh-1-light: rgba(59, 130, 246, 0.13);
    --mesh-1-dark: rgba(37, 99, 235, 0.24);
    --mesh-2-light: rgba(147, 197, 253, 0.24);
    --mesh-2-dark: rgba(14, 165, 233, 0.14);
    --mesh-3-light: rgba(219, 234, 254, 0.42);
    --mesh-3-dark: rgba(30, 64, 175, 0.18);

    --header-bg-light: rgba(248, 251, 255, 0.80);
    --header-bg-dark: rgba(5, 12, 27, 0.78);

    /* Semantic light-dark() tokens */
    --bg-canvas: light-dark(var(--canvas-light), var(--canvas-dark));
    --bg-surface: light-dark(var(--surface-light), var(--surface-dark));
    --bg-surface-subtle: light-dark(var(--surface-ice-light), var(--surface-ice-dark));
    --bg-surface-hover: light-dark(var(--surface-hover-light), var(--surface-hover-dark));
    --header-bg: light-dark(var(--header-bg-light), var(--header-bg-dark));

    --navy-950: light-dark(var(--navy-950-light), var(--navy-950-dark));
    --navy-900: light-dark(var(--navy-900-light), var(--navy-900-dark));
    --navy-800: light-dark(var(--navy-800-light), var(--navy-800-dark));

    --accent: light-dark(var(--accent-light), var(--accent-dark));
    --accent-bright: light-dark(var(--accent-bright-light), var(--accent-bright-dark));
    --accent-hover: light-dark(var(--accent-hover-light), var(--accent-hover-dark));
    --accent-soft: light-dark(var(--accent-soft-light), var(--accent-soft-dark));
    --accent-border: light-dark(var(--accent-border-light), var(--accent-border-dark));

    --ink-primary: light-dark(var(--ink-primary-light), var(--ink-primary-dark));
    --ink-secondary: light-dark(var(--ink-secondary-light), var(--ink-secondary-dark));
    --ink-muted: light-dark(var(--ink-muted-light), var(--ink-muted-dark));

    --border-subtle: light-dark(var(--border-subtle-light), var(--border-subtle-dark));
    --border-strong: light-dark(var(--border-strong-light), var(--border-strong-dark));

    --mesh-1: light-dark(var(--mesh-1-light), var(--mesh-1-dark));
    --mesh-2: light-dark(var(--mesh-2-light), var(--mesh-2-dark));
    --mesh-3: light-dark(var(--mesh-3-light), var(--mesh-3-dark));

    --shadow-card: light-dark(
      0 1px 2px rgba(7, 20, 43, 0.04), 0 14px 34px -10px rgba(15, 39, 82, 0.09),
      0 2px 6px rgba(2, 6, 18, 0.36), 0 18px 42px -12px rgba(2, 8, 23, 0.56)
    );
    --shadow-card-hover: light-dark(
      0 4px 10px rgba(7, 20, 43, 0.06), 0 24px 48px -14px rgba(29, 78, 216, 0.16),
      0 8px 18px rgba(2, 6, 18, 0.48), 0 26px 54px -14px rgba(37, 99, 235, 0.24)
    );
    --shadow-navy: light-dark(
      0 2px 6px rgba(6, 18, 38, 0.16), 0 22px 46px -14px rgba(6, 18, 38, 0.28),
      0 2px 8px rgba(2, 6, 18, 0.44), 0 24px 50px -14px rgba(2, 8, 23, 0.62)
    );
    --shadow-navy-hover: light-dark(
      0 8px 18px rgba(6, 18, 38, 0.22), 0 30px 60px -16px rgba(29, 78, 216, 0.34),
      0 10px 22px rgba(2, 6, 18, 0.54), 0 30px 60px -16px rgba(37, 99, 235, 0.32)
    );

    --radius-sm: 10px;
    --radius-md: 14px;
    --radius-lg: 18px;
    --radius-xl: 24px;
    --radius-pill: 999px;

    --max-width: 76rem;
    --reading-width: 48rem;

    --ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1);
    --transition-fast: 180ms var(--ease-out-expo);
    --transition-smooth: 280ms var(--ease-out-expo);

    --scrollbar-track: light-dark(#eaf2ff, #091429);
    --scrollbar-thumb: light-dark(#9db7de, #28467a);

    accent-color: var(--accent);
    scrollbar-color: var(--scrollbar-thumb) var(--scrollbar-track);
  }
}

@layer base {
  body {
    font-family: var(--font-sans);
    font-size: 1rem;
    line-height: 1.65;
    color: var(--ink-primary);
    background-color: var(--bg-canvas);
    background-image:
      radial-gradient(ellipse 68% 46% at 88% -6%, var(--mesh-1), transparent 62%),
      radial-gradient(ellipse 56% 42% at 6% 18%, var(--mesh-2), transparent 64%),
      radial-gradient(ellipse 56% 40% at 50% 100%, var(--mesh-3), transparent 72%);
    background-attachment: fixed;
    min-block-size: 100dvh;
    display: flex;
    flex-direction: column;
    font-feature-settings: "cv02", "cv03", "cv04", "cv11";
    -webkit-font-smoothing: antialiased;
    text-rendering: optimizeLegibility;
  }

  a {
    color: var(--accent);
    text-decoration-thickness: 1px;
    text-underline-offset: 0.22em;
    transition: color var(--transition-fast);

    &:hover {
      color: var(--accent-hover);
    }
  }

  :where(a, button, input, select, summary):focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 3px;
    border-radius: 6px;
  }

  code {
    font-family: var(--font-mono);
    font-size: 0.87em;
    background: var(--bg-surface-subtle);
    border: 1px solid var(--border-subtle);
    padding-inline: 0.38em;
    padding-block: 0.12em;
    border-radius: 6px;
  }

  pre {
    font-family: var(--font-mono);
    font-size: 0.875rem;
    line-height: 1.6;
    background: var(--navy-950);
    color: #e6f0ff;
    border: 1px solid rgba(147, 197, 253, 0.16);
    border-radius: var(--radius-md);
    padding: 1.1rem 1.25rem;
    overflow-x: auto;

    code {
      background: transparent;
      border: none;
      padding: 0;
      color: inherit;
    }
  }

  ::selection {
    background: var(--accent-soft);
    color: var(--ink-primary);
  }
}

@layer layout {
  .container {
    inline-size: min(100% - 2rem, var(--max-width));
    margin-inline: auto;
  }

  @media (min-width: 48rem) {
    .container {
      inline-size: min(100% - 3rem, var(--max-width));
    }
  }

  .skip-link {
    position: fixed;
    inset-block-start: 0.75rem;
    inset-inline-start: 0.75rem;
    z-index: 100;
    padding: 0.65rem 1.1rem;
    border-radius: var(--radius-pill);
    background: var(--navy-950);
    color: #ffffff;
    font-weight: 600;
    font-size: 0.875rem;
    text-decoration: none;
    box-shadow: var(--shadow-navy);
  }

  .site-header {
    position: sticky;
    inset-block-start: 0;
    z-index: 30;
    background: var(--header-bg);
    border-block-end: 1px solid var(--border-subtle);
    backdrop-filter: blur(14px) saturate(140%);
  }

  .header-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.55rem 1.25rem;
    padding-block: 0.7rem;
    flex-wrap: wrap;
  }

  .brand {
    display: inline-flex;
    align-items: center;
    gap: 0.65rem;
    text-decoration: none;
    color: var(--ink-primary);
    min-block-size: 2.25rem;

    &:hover {
      color: var(--ink-primary);
    }
  }

  .brand-mark {
    inline-size: 1.9rem;
    block-size: 1.9rem;
    flex-shrink: 0;
    border-radius: 9px;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.24);
  }

  .brand-text {
    display: flex;
    flex-direction: column;
    line-height: 1.12;
  }

  .brand-title {
    font-family: var(--font-display);
    font-size: 1.04rem;
    font-weight: 700;
    letter-spacing: -0.025em;
  }

  .brand-sub {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    color: var(--ink-muted);
    letter-spacing: 0.01em;
  }

  .header-nav {
    display: flex;
    align-items: center;
    gap: 0.2rem;
    flex-wrap: wrap;
  }

  .nav-link {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding-inline: 0.65rem;
    padding-block: 0.4rem;
    min-block-size: 2.25rem;
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--ink-secondary);
    text-decoration: none;
    border: 1px solid transparent;
    border-radius: var(--radius-pill);
    transition: background-color var(--transition-fast), color var(--transition-fast), border-color var(--transition-fast);

    &:hover {
      background: var(--accent-soft);
      color: var(--ink-primary);
    }

    &[aria-current="page"] {
      background: var(--accent-soft);
      border-color: var(--accent-border);
      color: var(--ink-primary);
      font-weight: 600;
    }
  }

  @media (max-width: 44rem) {
    .header-nav {
      inline-size: 100%;
      justify-content: space-between;
      gap: 0.15rem;
    }

    .nav-link {
      padding-inline: 0.45rem;
      font-size: 0.8rem;
    }
  }

  main {
    flex: 1;
    padding-block: 2rem 4.5rem;
  }

  @media (min-width: 64rem) {
    main {
      padding-block: 2.75rem 5.5rem;
    }
  }

  .site-footer {
    border-block-start: 1px solid var(--border-subtle);
    padding-block: 1.85rem;
    background: var(--bg-surface);
    backdrop-filter: blur(10px);
    color: var(--ink-muted);
    font-size: 0.84rem;
  }

  .footer-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.75rem 1.5rem;
  }
}

@layer components {
  /* Theme toggle */
  .theme-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.38rem;
    padding-inline: 0.8rem;
    padding-block: 0.42rem;
    min-block-size: 2.25rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    color: var(--ink-secondary);
    cursor: pointer;
    font-size: 0.82rem;
    font-weight: 500;
    transition: border-color var(--transition-fast), color var(--transition-fast), background-color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      color: var(--ink-primary);
      background: var(--bg-surface-hover);
    }

    svg {
      inline-size: 0.95rem;
      block-size: 0.95rem;
    }
  }

  .theme-toggle .icon-to-light {
    display: none;
  }
  .theme-toggle .icon-to-dark {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }

  @media (prefers-color-scheme: dark) {
    :root:not(:has(> head > meta[name="color-scheme"][content="light"])) .theme-toggle .icon-to-light {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }
    :root:not(:has(> head > meta[name="color-scheme"][content="light"])) .theme-toggle .icon-to-dark {
      display: none;
    }
  }

  :root:has(> head > meta[name="color-scheme"][content="dark"]) .theme-toggle .icon-to-light {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
  }
  :root:has(> head > meta[name="color-scheme"][content="dark"]) .theme-toggle .icon-to-dark {
    display: none;
  }

  /* Reusable buttons */
  .btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.48rem;
    padding-inline: 1.2rem;
    padding-block: 0.68rem;
    min-block-size: 2.6rem;
    border-radius: var(--radius-pill);
    font-size: 0.88rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    text-decoration: none;
    border: 1px solid transparent;
    cursor: pointer;
    transition: transform var(--transition-fast), box-shadow var(--transition-fast), background-color var(--transition-fast), border-color var(--transition-fast), color var(--transition-fast);
  }

  .btn-primary {
    background: linear-gradient(135deg, #1d4ed8 0%, #2563eb 55%, #0284c7 100%);
    color: #ffffff;
    box-shadow: 0 8px 20px -6px rgba(29, 78, 216, 0.42);

    &:hover {
      color: #ffffff;
      transform: translateY(-1px);
      box-shadow: 0 12px 26px -6px rgba(37, 99, 235, 0.52);
    }
  }

  .btn-secondary {
    background: var(--bg-surface);
    border-color: var(--border-subtle);
    color: var(--ink-primary);
    backdrop-filter: blur(10px);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      color: var(--ink-primary);
      transform: translateY(-1px);
    }
  }

  /* Hero Asymmetrical Bento Grid */
  .hero-bento {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.15rem;
    margin-block-end: 2.25rem;
  }

  @media (min-width: 48rem) {
    .hero-bento {
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 1.25rem;
    }
  }

  .bento-card {
    position: relative;
    border-radius: var(--radius-xl);
    overflow: clip;
    transition: transform var(--transition-smooth), box-shadow var(--transition-smooth), border-color var(--transition-smooth);
  }

  .bento-card--ice {
    background:
      linear-gradient(160deg, var(--bg-surface) 0%, var(--bg-surface-subtle) 100%);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(12px) saturate(135%);
  }

  .bento-card--navy {
    background:
      radial-gradient(circle at 86% 14%, rgba(56, 189, 248, 0.22), transparent 50%),
      linear-gradient(145deg, var(--navy-950) 0%, var(--navy-900) 52%, var(--navy-800) 100%);
    color: #f8fbff;
    border: 1px solid rgba(147, 197, 253, 0.18);
    box-shadow: var(--shadow-navy);
  }

  :is(.bento-card--navy, .talk-card--navy, .aside-card--navy) code {
    background: rgba(96, 165, 250, 0.16);
    border-color: rgba(147, 197, 253, 0.28);
    color: #e0f2fe;
  }

  /* Hero Primary Narrative Card */
  .hero-primary {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.75rem;
    padding: 1.75rem 1.5rem;
    min-block-size: 21rem;
  }

  @media (min-width: 48rem) {
    .hero-primary {
      grid-column: 1 / -1;
      padding: 2.25rem 2.25rem 2rem;
    }
  }

  @media (min-width: 64rem) {
    .hero-primary {
      grid-column: 1 / span 7;
      grid-row: 1 / span 2;
      padding: 2.5rem 2.5rem 2.25rem;
      min-block-size: 27.5rem;
    }
  }

  .hero-copy {
    position: relative;
    z-index: 2;
    display: grid;
    gap: 1rem;
    max-inline-size: 34rem;
  }

  .hero-kicker {
    font-family: var(--font-sans);
    font-size: 0.74rem;
    font-weight: 600;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    color: var(--accent);
  }

  .hero-primary h1 {
    font-family: var(--font-display);
    font-size: clamp(2.2rem, 4.4vw, 3.45rem);
    line-height: 1.05;
    letter-spacing: -0.035em;
    font-weight: 700;
    color: var(--ink-primary);
    text-wrap: balance;
  }

  .hero-lead {
    font-size: 1.02rem;
    line-height: 1.62;
    color: var(--ink-secondary);
    max-inline-size: 46ch;
  }

  .hero-actions {
    position: relative;
    z-index: 2;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.7rem;
  }

  /* Integrated 3D optical core visual inside light hero card */
  .hero-art-light {
    position: absolute;
    inset-inline-end: -2%;
    inset-block-end: -4%;
    inline-size: clamp(13rem, 36%, 22rem);
    aspect-ratio: 4 / 3;
    pointer-events: none;
    z-index: 1;
    opacity: 0.92;
    -webkit-mask-image: radial-gradient(ellipse 84% 84% at 72% 72%, #000 44%, transparent 94%);
    mask-image: radial-gradient(ellipse 84% 84% at 72% 72%, #000 44%, transparent 94%);
    display: none;
  }

  @media (min-width: 44rem) {
    .hero-art-light {
      display: block;
    }
  }

  @media (prefers-color-scheme: dark) {
    :root:not(:has(> head > meta[name="color-scheme"][content="light"])) .hero-art-light {
      display: none;
    }
  }

  :root:has(> head > meta[name="color-scheme"][content="dark"]) .hero-art-light {
    display: none;
  }

  .hero-art-light img {
    inline-size: 100%;
    block-size: 100%;
    object-fit: cover;
  }

  /* Hero Midnight Navy Visual Spotlight Card */
  .hero-visual {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 1.35rem;
    min-block-size: 15.5rem;
  }

  @media (min-width: 48rem) {
    .hero-visual {
      grid-column: 1 / span 7;
    }
  }

  @media (min-width: 64rem) {
    .hero-visual {
      grid-column: 8 / span 5;
      grid-row: 1 / span 1;
      min-block-size: 16.5rem;
    }
  }

  .hero-visual-media {
    position: absolute;
    inset: 0;
    z-index: 0;
  }

  .hero-visual-media img {
    inline-size: 100%;
    block-size: 100%;
    object-fit: cover;
    opacity: 0.88;
    transition: transform 520ms var(--ease-out-expo);
  }

  .hero-visual:hover .hero-visual-media img {
    transform: scale(1.035);
  }

  .hero-visual-scrim {
    position: absolute;
    inset: 0;
    z-index: 1;
    background:
      linear-gradient(180deg, rgba(6, 18, 38, 0.24) 0%, rgba(6, 18, 38, 0.18) 42%, rgba(6, 18, 38, 0.86) 100%);
    pointer-events: none;
  }

  /* Subtle optical recognition frame brackets */
  .optical-frame {
    position: absolute;
    inset: 0.85rem;
    z-index: 2;
    pointer-events: none;
  }

  .optical-frame::before,
  .optical-frame::after {
    content: "";
    position: absolute;
    inline-size: 1rem;
    block-size: 1rem;
    border-color: rgba(147, 197, 253, 0.45);
    border-style: solid;
    border-width: 0;
  }

  .optical-frame::before {
    inset-block-start: 0;
    inset-inline-start: 0;
    border-block-start-width: 1px;
    border-inline-start-width: 1px;
    border-start-start-radius: 4px;
  }

  .optical-frame::after {
    inset-block-start: 0;
    inset-inline-end: 0;
    border-block-start-width: 1px;
    border-inline-end-width: 1px;
    border-start-end-radius: 4px;
  }

  .optical-scan-line {
    position: absolute;
    inset-inline: 1rem;
    inset-block-start: 22%;
    block-size: 1px;
    z-index: 2;
    background: linear-gradient(90deg, transparent 0%, rgba(147, 197, 253, 0.45) 50%, transparent 100%);
    opacity: 0.3;
    pointer-events: none;
  }

  @media (prefers-reduced-motion: no-preference) {
    .optical-scan-line {
      animation: optical-sweep 9s ease-in-out infinite alternate;
    }
  }

  .hero-visual-top {
    position: relative;
    z-index: 3;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: rgba(219, 234, 254, 0.82);
  }

  .spotlight-chip {
    position: relative;
    z-index: 3;
    display: grid;
    gap: 0.25rem;
    padding: 0.9rem 1.05rem;
    border-radius: var(--radius-md);
    background: rgba(6, 18, 38, 0.68);
    border: 1px solid rgba(147, 197, 253, 0.22);
    backdrop-filter: blur(12px);
    text-decoration: none;
    color: #f8fbff;
    transition: border-color var(--transition-fast), background-color var(--transition-fast), transform var(--transition-fast);

    &:hover {
      border-color: rgba(147, 197, 253, 0.44);
      background: rgba(10, 26, 56, 0.78);
      color: #ffffff;
      transform: translateY(-2px);
    }
  }

  .spotlight-label {
    font-family: var(--font-mono);
    font-size: 0.69rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #93c5fd;
  }

  .spotlight-title {
    font-family: var(--font-display);
    font-size: 0.98rem;
    font-weight: 650;
    line-height: 1.28;
    letter-spacing: -0.015em;
    color: #f8fbff;
  }

  /* Hero Metrics Pair */
  .hero-metrics-pair {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.15rem;
  }

  @media (min-width: 48rem) {
    .hero-metrics-pair {
      grid-column: 8 / span 5;
      grid-template-columns: minmax(0, 1fr);
    }
  }

  @media (min-width: 64rem) {
    .hero-metrics-pair {
      grid-column: 8 / span 5;
      grid-row: 2 / span 1;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 1.25rem;
    }
  }

  .metric-card {
    padding: 1.35rem 1.35rem 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 0.85rem;
    min-block-size: 9.75rem;
  }

  .metric-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
  }

  .metric-label {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    color: var(--ink-secondary);
  }

  .bento-card--navy .metric-label {
    color: #bfd7f8;
  }

  .metric-value {
    font-family: var(--font-display);
    font-size: clamp(2.2rem, 3.5vw, 3rem);
    font-weight: 700;
    line-height: 0.98;
    letter-spacing: -0.04em;
    font-variant-numeric: tabular-nums;
    color: var(--ink-primary);
  }

  .bento-card--navy .metric-value {
    color: #ffffff;
  }

  .metric-foot {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--ink-muted);
  }

  .bento-card--navy .metric-foot {
    color: #8fb4e8;
  }

  .metric-spark {
    inline-size: 4.5rem;
    block-size: 1.65rem;
    flex-shrink: 0;
  }

  /* Discovery Filter Bar */
  .toolbar {
    display: grid;
    gap: 1rem;
    padding: 1.15rem 1.25rem;
    margin-block-end: 2.75rem;
    border-radius: var(--radius-xl);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(12px) saturate(135%);
  }

  .toolbar-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
    align-items: center;
  }

  .search-field {
    position: relative;
    flex: 1 1 17rem;
    min-inline-size: 0;
  }

  .search-icon {
    position: absolute;
    inset-inline-start: 0.95rem;
    inset-block-start: 50%;
    transform: translateY(-50%);
    inline-size: 1rem;
    block-size: 1rem;
    color: var(--ink-muted);
    pointer-events: none;
  }

  .search-input {
    inline-size: 100%;
    min-block-size: 2.75rem;
    padding-inline: 2.6rem 1rem;
    padding-block: 0.65rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: var(--bg-surface-subtle);
    color: var(--ink-primary);
    font-size: 0.93rem;
    transition: border-color var(--transition-fast), background-color var(--transition-fast), box-shadow var(--transition-fast);

    &::placeholder {
      color: var(--ink-muted);
    }

    &:hover {
      border-color: var(--border-strong);
    }

    &:focus {
      background: var(--bg-surface);
      border-color: var(--accent);
    }
  }

  .week-select {
    min-block-size: 2.75rem;
    padding-inline: 0.95rem 2.2rem;
    padding-block: 0.65rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: var(--bg-surface-subtle);
    color: var(--ink-primary);
    font-size: 0.9rem;
    font-weight: 500;
    cursor: pointer;
    transition: border-color var(--transition-fast), background-color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface);
    }
  }

  .tag-bar {
    display: flex;
    flex-wrap: wrap;
    flex-wrap: balance;
    gap: 0.45rem;
    align-items: center;
  }

  .tag-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    min-block-size: 2rem;
    padding-inline: 0.8rem;
    padding-block: 0.32rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-pill);
    background: var(--bg-surface-subtle);
    color: var(--ink-secondary);
    font-family: var(--font-mono);
    font-size: 0.74rem;
    cursor: pointer;
    transition: background-color var(--transition-fast), border-color var(--transition-fast), color var(--transition-fast), transform var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      color: var(--ink-primary);
      background: var(--bg-surface-hover);
    }

    &[aria-pressed="true"] {
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
      font-weight: 600;
    }
  }

  .results-meta {
    font-size: 0.82rem;
    color: var(--ink-muted);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding-block-start: 0.2rem;
    border-block-start: 1px solid var(--border-subtle);
  }

  .clear-btn {
    border: none;
    background: transparent;
    color: var(--accent);
    cursor: pointer;
    font-size: 0.82rem;
    font-weight: 600;
    padding: 0.2rem 0.4rem;
    border-radius: 6px;
    text-decoration: underline;
    text-underline-offset: 0.2em;
  }

  /* Weekly Edition Section */
  .week-section {
    margin-block-end: 3.5rem;

    &[hidden] {
      display: none;
    }
  }

  .week-header {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.65rem 1.25rem;
    margin-block-end: 1.35rem;
    padding-block-end: 0.8rem;
    border-block-end: 1px solid var(--border-subtle);
  }

  .week-title {
    font-family: var(--font-display);
    font-size: clamp(1.35rem, 2.2vw, 1.7rem);
    font-weight: 700;
    letter-spacing: -0.025em;
    color: var(--ink-primary);
  }

  .week-code {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    padding: 0.28rem 0.72rem;
    border-radius: var(--radius-pill);
    background: var(--bg-surface-subtle);
    border: 1px solid var(--border-subtle);
    color: var(--ink-secondary);
    font-variant-numeric: tabular-nums;
  }

  /* Asymmetrical 12-Column Modular Bento Archive Grid */
  .bento-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
  }

  @media (min-width: 48rem) {
    .bento-grid {
      grid-template-columns: repeat(12, minmax(0, 1fr));
      gap: 1.35rem;
    }

    .bento-span-12 {
      grid-column: span 12;
    }

    .bento-span-7,
    .bento-span-5,
    .bento-span-6,
    .bento-span-4 {
      grid-column: span 6;
    }
  }

  @media (min-width: 64rem) {
    .bento-span-12 {
      grid-column: span 12;
    }
    .bento-span-7 {
      grid-column: span 7;
    }
    .bento-span-6 {
      grid-column: span 6;
    }
    .bento-span-5 {
      grid-column: span 5;
    }
    .bento-span-4 {
      grid-column: span 4;
    }
  }

  /* Talk Bento Cards (Container-Aware) */
  .talk-card {
    container: talk-card / inline-size;
    display: flex;
    flex-direction: column;
    border-radius: var(--radius-xl);
    overflow: clip;
    position: relative;
    transition: transform var(--transition-smooth), box-shadow var(--transition-smooth), border-color var(--transition-smooth);

    &[hidden] {
      display: none;
    }
  }

  .talk-card--ice {
    background: linear-gradient(165deg, var(--bg-surface) 0%, var(--bg-surface-subtle) 100%);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(12px) saturate(135%);

    &:hover {
      transform: translateY(-3px);
      box-shadow: var(--shadow-card-hover);
      border-color: var(--border-strong);
    }
  }

  .talk-card--navy {
    background:
      radial-gradient(circle at 86% 12%, rgba(56, 189, 248, 0.22), transparent 48%),
      linear-gradient(150deg, var(--navy-950) 0%, var(--navy-900) 52%, var(--navy-800) 100%);
    color: #f8fbff;
    border: 1px solid rgba(147, 197, 253, 0.18);
    box-shadow: var(--shadow-navy);

    &:hover {
      transform: translateY(-3px);
      box-shadow: var(--shadow-navy-hover);
      border-color: rgba(147, 197, 253, 0.34);
    }
  }

  .talk-card-inner {
    display: flex;
    flex-direction: column;
    flex: 1;
    min-inline-size: 0;
  }

  /* Wide single-span bento cards adapt horizontally via container query */
  @container talk-card (inline-size >= 48rem) {
    .talk-card-inner {
      display: grid;
      grid-template-columns: minmax(18rem, 44%) minmax(0, 1fr);
      align-items: stretch;
    }

    .card-thumb-link {
      aspect-ratio: auto;
      min-block-size: 100%;
    }
  }

  .card-thumb-link {
    display: block;
    position: relative;
    aspect-ratio: 16 / 9;
    background: var(--navy-950);
    overflow: clip;
  }

  .card-thumb {
    inline-size: 100%;
    block-size: 100%;
    object-fit: cover;
    transition: transform 420ms var(--ease-out-expo);
  }

  .talk-card:hover .card-thumb {
    transform: scale(1.03);
  }

  .card-thumb-scrim {
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(6, 18, 38, 0.06) 0%, rgba(6, 18, 38, 0.52) 100%);
    pointer-events: none;
  }

  .card-floating-meta {
    position: absolute;
    inset-block-end: 0.75rem;
    inset-inline: 0.75rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    pointer-events: none;
  }

  .card-badge {
    padding-inline: 0.65rem;
    padding-block: 0.26rem;
    border-radius: var(--radius-pill);
    background: rgba(6, 18, 38, 0.76);
    border: 1px solid rgba(147, 197, 253, 0.24);
    color: #eef6ff;
    font-family: var(--font-mono);
    font-size: 0.71rem;
    font-weight: 500;
    backdrop-filter: blur(8px);
    font-variant-numeric: tabular-nums;
  }

  .card-content {
    display: flex;
    flex-direction: column;
    flex: 1;
    min-inline-size: 0;
  }

  .card-body {
    padding: 1.4rem 1.5rem 1.25rem;
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    flex: 1;
  }

  .card-meta-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.74rem;
    color: var(--ink-muted);
    font-family: var(--font-mono);
    text-transform: uppercase;
    letter-spacing: 0.04em;
  }

  .talk-card--navy .card-meta-row {
    color: #93c5fd;
  }

  .card-title {
    font-family: var(--font-display);
    font-size: clamp(1.15rem, 1.8cqi + 0.85rem, 1.42rem);
    line-height: 1.22;
    letter-spacing: -0.022em;
    font-weight: 700;
    text-wrap: balance;

    a {
      color: var(--ink-primary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
      }
    }
  }

  .talk-card--navy .card-title a {
    color: #ffffff;

    &:hover {
      color: #93c5fd;
    }
  }

  .card-speakers {
    font-size: 0.86rem;
    color: var(--ink-secondary);
    font-weight: 500;
  }

  .talk-card--navy .card-speakers {
    color: #c5dcfa;
  }

  .card-tldr {
    font-size: 0.92rem;
    color: var(--ink-secondary);
    line-height: 1.58;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    line-clamp: 3;
    overflow: clip;
  }

  .talk-card--navy .card-tldr {
    color: #d6e6fb;
  }

  .card-points {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.42rem;
    border-block-start: 1px solid var(--border-subtle);
    padding-block-start: 0.8rem;
    font-size: 0.84rem;
    color: var(--ink-secondary);

    li {
      position: relative;
      padding-inline-start: 1rem;
      line-height: 1.42;

      &::before {
        content: "";
        position: absolute;
        inset-inline-start: 0.1rem;
        inset-block-start: 0.52em;
        inline-size: 0.38rem;
        block-size: 0.38rem;
        border-radius: 50%;
        background: var(--accent-bright);
      }
    }
  }

  .talk-card--navy .card-points {
    border-block-start-color: rgba(147, 197, 253, 0.16);
    color: #c7dcf8;

    li::before {
      background: #60a5fa;
    }
  }

  .card-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
    margin-block-start: auto;
    padding-block-start: 0.45rem;
  }

  .mini-tag {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    padding-inline: 0.58rem;
    padding-block: 0.2rem;
    border-radius: var(--radius-pill);
    background: var(--accent-soft);
    color: var(--accent);
    border: 1px solid transparent;
  }

  .talk-card--navy .mini-tag,
  .aside-card--navy .mini-tag {
    background: rgba(96, 165, 250, 0.15);
    border-color: rgba(147, 197, 253, 0.22);
    color: #dbeafe;
  }

  .card-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding: 0.9rem 1.5rem;
    border-block-start: 1px solid var(--border-subtle);
    background: rgba(238, 245, 255, 0.52);
    font-size: 0.84rem;
    font-weight: 600;
  }

  @media (prefers-color-scheme: dark) {
    :root:not(:has(> head > meta[name="color-scheme"][content="light"])) .talk-card--ice .card-footer {
      background: rgba(14, 30, 61, 0.55);
    }
  }

  :root:has(> head > meta[name="color-scheme"][content="dark"]) .talk-card--ice .card-footer {
    background: rgba(14, 30, 61, 0.55);
  }

  .talk-card--navy .card-footer {
    border-block-start-color: rgba(147, 197, 253, 0.15);
    background: rgba(6, 18, 38, 0.34);
  }

  .card-read-link {
    color: var(--ink-primary);
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;

    &:hover {
      color: var(--accent);
    }
  }

  .talk-card--navy .card-read-link {
    color: #ffffff;

    &:hover {
      color: #93c5fd;
    }
  }

  .card-yt-link {
    color: var(--ink-muted);
    text-decoration: none;
    font-size: 0.8rem;
    font-weight: 500;

    &:hover {
      color: var(--accent);
    }
  }

  .talk-card--navy .card-yt-link {
    color: #9ec0ed;

    &:hover {
      color: #ffffff;
    }
  }

  /* Desktop archive: size rows by the number of visible talks after filtering. */
  @media (min-width: 64rem) {
    .week-section .bento-grid {
      gap: 1.25rem;
    }

    .talk-card {
      grid-column: span 4;
      border-radius: var(--radius-lg);
    }

    .card-body {
      padding: 1rem;
      gap: 0.5rem;
    }

    .card-title {
      font-size: 1.125rem;
      text-wrap: pretty;
    }

    .card-points {
      display: none;
    }

    .card-footer {
      padding: 0.75rem 1rem;
    }

    /* Short weeks use the full row with smaller, side-by-side previews. */
    .week-section .bento-grid:not(:has(:nth-child(3 of .talk-card:not([hidden])))) {
      .talk-card {
        grid-column: span 6;
      }

      .talk-card:nth-child(1 of :not([hidden])):nth-last-child(1 of :not([hidden])) {
        grid-column: 1 / -1;
      }
    }

    @container talk-card (inline-size >= 26rem) {
      .talk-card-inner {
        display: grid;
        grid-template-columns: 40% minmax(0, 1fr);
        grid-template-rows: auto auto auto auto 1fr auto;
        gap: 0.5rem 1rem;
        padding: 1rem 1rem 0;
      }

      .card-thumb-link {
        grid-row: 1 / 4;
        align-self: start;
        border-radius: var(--radius-md);
      }

      .card-floating-meta {
        inset-inline: 0.375rem;
        inset-block-end: 0.375rem;
      }

      .card-badge {
        padding: 0.125rem 0.375rem;
      }

      .card-content,
      .card-body {
        display: contents;
      }

      .card-tldr {
        align-self: start;
      }

      .card-tldr,
      .card-tags,
      .card-footer {
        grid-column: 1 / -1;
      }

      .card-footer {
        margin: 0.25rem -1rem 0;
      }
    }

    @container talk-card (inline-size >= 48rem) {
      .talk-card-inner {
        grid-template-columns: 30% minmax(0, 1fr);
      }

      .card-thumb-link {
        grid-row: 1 / 6;
        aspect-ratio: 16 / 9;
        min-block-size: 0;
      }

      .card-tldr,
      .card-tags {
        grid-column: 2;
      }
    }
  }

  /* Empty state */
  .empty-state {
    padding: 3.5rem 2rem;
    text-align: center;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-xl);
    box-shadow: var(--shadow-card);
    max-inline-size: 42rem;
    margin-inline: auto;

    h2 {
      font-family: var(--font-display);
      font-size: 1.55rem;
      letter-spacing: -0.02em;
      margin-block-end: 0.65rem;
    }

    p {
      color: var(--ink-secondary);
      margin-block-end: 1rem;
    }
  }

  /* Detail / Talk Notes Page */
  .breadcrumb {
    font-size: 0.84rem;
    color: var(--ink-muted);
    margin-block-end: 1.4rem;

    ol {
      list-style: none;
      padding: 0;
      margin: 0;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.45rem;
    }

    li {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
    }

    & > ol > li + li::before {
      content: "/" / "";
      color: var(--ink-muted);
    }

    a {
      color: var(--ink-secondary);
      font-weight: 500;
      text-decoration: none;

      &:hover,
      &:focus-visible {
        color: var(--accent);
        text-decoration: underline;
      }

      &[aria-current="page"] {
        color: var(--ink-primary);
        font-weight: 600;
        text-decoration: none;
      }
    }
  }

  .article-hero-bento {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    margin-block-end: 2.25rem;
  }

  @media (min-width: 60rem) {
    .article-hero-bento {
      grid-template-columns: repeat(12, minmax(0, 1fr));
    }
  }

  .article-header-card {
    padding: 1.85rem 1.75rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.25rem;

    h1 {
      font-family: var(--font-display);
      font-size: clamp(1.85rem, 3.2vw, 2.65rem);
      line-height: 1.12;
      letter-spacing: -0.03em;
      font-weight: 700;
      text-wrap: balance;
    }
  }

  @media (min-width: 60rem) {
    .article-header-card {
      grid-column: 1 / span 7;
      padding: 2.25rem 2.25rem;
    }
  }

  .article-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem 1.1rem;
    font-size: 0.82rem;
    color: var(--ink-secondary);
    font-family: var(--font-mono);
  }

  .article-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    padding-block-start: 0.25rem;
  }

  .article-media-card {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 1.15rem;
    gap: 1rem;
  }

  @media (min-width: 60rem) {
    .article-media-card {
      grid-column: 8 / span 5;
    }
  }

  .video-hero {
    display: block;
    position: relative;
    aspect-ratio: 16 / 9;
    border-radius: var(--radius-md);
    overflow: clip;
    border: 1px solid rgba(147, 197, 253, 0.22);
    background: var(--navy-950);

    img {
      inline-size: 100%;
      block-size: 100%;
      object-fit: cover;
      transition: transform 380ms var(--ease-out-expo);
    }

    &:hover img {
      transform: scale(1.03);
    }
  }

  .play-pill {
    position: absolute;
    inset-block-end: 0.85rem;
    inset-inline-start: 0.85rem;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding-inline: 0.9rem;
    padding-block: 0.45rem;
    border-radius: var(--radius-pill);
    background: rgba(6, 18, 38, 0.82);
    border: 1px solid rgba(147, 197, 253, 0.28);
    color: #ffffff;
    font-size: 0.82rem;
    font-weight: 600;
    backdrop-filter: blur(8px);
  }

  .media-telemetry {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: #a9c7f0;
    padding-inline: 0.25rem;
  }

  .article-shell {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 2rem;
    align-items: start;
  }

  @media (min-width: 64rem) {
    .article-shell {
      grid-template-columns: minmax(0, var(--reading-width)) minmax(15rem, 18rem);
      justify-content: space-between;
    }
  }

  .prose-card {
    padding: 1.75rem 1.5rem 2.25rem;
    border-radius: var(--radius-xl);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(10px);
  }

  @media (min-width: 48rem) {
    .prose-card {
      padding: 2.25rem 2.5rem 2.75rem;
    }
  }

  .prose {
    font-size: 1.02rem;
    line-height: 1.75;
    color: var(--ink-primary);

    h2 {
      font-family: var(--font-display);
      font-size: 1.48rem;
      line-height: 1.24;
      letter-spacing: -0.022em;
      font-weight: 700;
      margin-block: 2.25rem 0.9rem;
      padding-block-end: 0.5rem;
      border-block-end: 1px solid var(--border-subtle);
      scroll-margin-block-start: 5.5rem;
    }

    h2:first-child {
      margin-block-start: 0;
    }

    h3 {
      font-family: var(--font-display);
      font-size: 1.12rem;
      line-height: 1.32;
      font-weight: 700;
      letter-spacing: -0.015em;
      margin-block: 1.6rem 0.5rem;
      scroll-margin-block-start: 5.5rem;
    }

    p {
      margin-block-end: 1rem;
      color: var(--ink-primary);
    }

    ul, ol {
      padding-inline-start: 1.35rem;
      margin-block-end: 1.15rem;
      display: grid;
      gap: 0.5rem;
    }

    blockquote {
      padding-inline: 1.2rem;
      padding-block: 0.9rem;
      margin-block: 1.35rem;
      border-inline-start: 3px solid var(--accent);
      background: var(--bg-surface-subtle);
      border-radius: 0 var(--radius-md) var(--radius-md) 0;
      color: var(--ink-secondary);
      font-size: 0.95rem;

      p:last-child {
        margin-block-end: 0;
      }
    }

    .table-wrap {
      inline-size: 100%;
      overflow-x: auto;
      margin-block: 1.25rem 1.75rem;
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-md);
    }

    table {
      inline-size: 100%;
      border-collapse: collapse;
      font-size: 0.91rem;
    }

    th, td {
      text-align: start;
      padding: 0.72rem 0.9rem;
      border-block-end: 1px solid var(--border-subtle);
      vertical-align: top;
    }

    tr:last-child td {
      border-block-end: none;
    }

    th {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--ink-muted);
      background: var(--bg-surface-subtle);
    }
  }

  .article-aside {
    position: sticky;
    inset-block-start: 5.5rem;
    display: grid;
    gap: 1.15rem;
  }

  .aside-card {
    padding: 1.25rem 1.3rem;
    border-radius: var(--radius-lg);

    h2 {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: var(--ink-muted);
      margin-block-end: 0.8rem;
    }
  }

  .aside-card--ice {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(10px);
  }

  .aside-card--navy {
    background:
      radial-gradient(circle at 86% 14%, rgba(56, 189, 248, 0.2), transparent 52%),
      linear-gradient(150deg, var(--navy-950) 0%, var(--navy-900) 56%, var(--navy-800) 100%);
    color: #f8fbff;
    border: 1px solid rgba(147, 197, 253, 0.18);
    box-shadow: var(--shadow-navy);

    h2 {
      color: #93c5fd;
    }
  }

  .toc-list {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.5rem;
    font-size: 0.86rem;

    a {
      color: var(--ink-secondary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
      }
    }
  }

  .aside-metrics {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.75rem;
  }

  .aside-metric-item {
    display: grid;
    gap: 0.15rem;
  }

  .aside-metric-val {
    font-family: var(--font-display);
    font-size: 1.55rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.1;
    font-variant-numeric: tabular-nums;
    color: var(--ink-primary);
  }

  .aside-metric-lbl {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    color: var(--ink-muted);
  }

  .pager {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(15rem, 1fr));
    gap: 1rem;
    margin-block-start: 2.25rem;
  }

  .pager-link {
    display: grid;
    gap: 0.3rem;
    padding: 1.15rem 1.25rem;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-card);
    text-decoration: none;
    color: var(--ink-primary);
    transition: transform var(--transition-fast), border-color var(--transition-fast), box-shadow var(--transition-fast);

    &:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
      box-shadow: var(--shadow-card-hover);
      color: var(--ink-primary);
    }
  }

  .pager-label {
    font-family: var(--font-mono);
    font-size: 0.73rem;
    color: var(--accent);
  }

  .pager-title {
    font-family: var(--font-display);
    font-size: 1.02rem;
    font-weight: 700;
    letter-spacing: -0.015em;
  }

  /* How It Works / Pipeline Architecture Page */
  .pipeline-hero-bento {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    margin-block-end: 2.25rem;
  }

  @media (min-width: 60rem) {
    .pipeline-hero-bento {
      grid-template-columns: repeat(12, minmax(0, 1fr));
    }
  }

  .pipeline-intro-card {
    padding: 1.85rem 1.75rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.4rem;

    h1 {
      font-family: var(--font-display);
      font-size: clamp(2rem, 3.8vw, 3rem);
      line-height: 1.08;
      letter-spacing: -0.032em;
      font-weight: 700;
      text-wrap: balance;
      margin-block-start: 0.45rem;
    }
  }

  @media (min-width: 60rem) {
    .pipeline-intro-card {
      grid-column: 1 / span 7;
      padding: 2.4rem 2.4rem 2.15rem;
    }
  }

  .pipeline-specs-card {
    padding: 1.75rem 1.75rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.25rem;
  }

  @media (min-width: 60rem) {
    .pipeline-specs-card {
      grid-column: 8 / span 5;
      padding: 2rem 2rem;
    }
  }

  .specs-heading {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #93c5fd;
  }

  .spec-list {
    margin: 0;
    display: grid;
    gap: 0.85rem;
  }

  .spec-row {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 1rem;
    padding-block-end: 0.7rem;
    border-block-end: 1px solid rgba(147, 197, 253, 0.14);

    &:last-child {
      padding-block-end: 0;
      border-block-end: none;
    }

    dt {
      font-family: var(--font-mono);
      font-size: 0.76rem;
      color: #9ec0ed;
    }

    dd {
      margin: 0;
      font-family: var(--font-mono);
      font-size: 0.82rem;
      font-weight: 600;
      color: #f8fbff;
      text-align: end;
      font-variant-numeric: tabular-nums;
    }
  }

  .diagram-section {
    margin-block-end: 2.5rem;
  }

  .diagram-card {
    padding: 1.65rem 1.5rem 1.5rem;
    display: grid;
    gap: 1.25rem;
  }

  @media (min-width: 48rem) {
    .diagram-card {
      padding: 2.15rem 2.25rem 1.9rem;
    }
  }

  .diagram-header {
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.75rem 1.5rem;

    h2 {
      font-family: var(--font-display);
      font-size: clamp(1.35rem, 2.2vw, 1.75rem);
      line-height: 1.18;
      letter-spacing: -0.025em;
      font-weight: 700;
      color: #f8fbff;
      margin-block-start: 0.35rem;
    }
  }

  .diagram-kicker {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #93c5fd;
  }

  .diagram-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem 1.15rem;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: #bfd7f8;
  }

  .legend-item {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
  }

  .legend-swatch {
    inline-size: 0.85rem;
    block-size: 0.25rem;
    border-radius: 99px;
    background: #38bdf8;
  }

  .legend-swatch--dashed {
    background: repeating-linear-gradient(
      90deg,
      #93c5fd 0 4px,
      transparent 4px 7px
    );
  }

  .diagram-figure {
    display: grid;
    gap: 0.85rem;
  }

  .diagram-scroll {
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    border-radius: var(--radius-lg);
    background: rgba(5, 14, 32, 0.58);
    border: 1px solid rgba(147, 197, 253, 0.18);
    padding: 0.75rem;
  }

  .pipeline-svg {
    inline-size: 100%;
    min-inline-size: 52rem;
    block-size: auto;
  }

  .diagram-caption {
    font-size: 0.86rem;
    line-height: 1.55;
    color: #bfd7f8;
  }

  .stages-section {
    margin-block-end: 2.5rem;
  }

  .section-intro {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem 1.25rem;
    margin-block-end: 1.25rem;
    padding-block-end: 0.75rem;
    border-block-end: 1px solid var(--border-subtle);

    h2 {
      font-family: var(--font-display);
      font-size: clamp(1.35rem, 2.2vw, 1.7rem);
      font-weight: 700;
      letter-spacing: -0.025em;
    }
  }

  .stage-card {
    padding: 1.65rem 1.75rem;
    display: flex;
    flex-direction: column;
    gap: 0.9rem;

    h3 {
      font-family: var(--font-display);
      font-size: 1.25rem;
      line-height: 1.24;
      letter-spacing: -0.02em;
      font-weight: 700;
    }

    p {
      font-size: 0.93rem;
      line-height: 1.6;
      color: var(--ink-secondary);
    }
  }

  .bento-card--navy.stage-card {
    h3 {
      color: #ffffff;
    }

    p {
      color: #d6e6fb;
    }
  }

  .stage-num {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--accent);
  }

  .bento-card--navy .stage-num {
    color: #93c5fd;
  }

  .stage-list {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.55rem;
    font-size: 0.88rem;
    color: var(--ink-secondary);

    li {
      position: relative;
      padding-inline-start: 1.05rem;
      line-height: 1.5;

      &::before {
        content: "";
        position: absolute;
        inset-inline-start: 0.1rem;
        inset-block-start: 0.55em;
        inline-size: 0.38rem;
        block-size: 0.38rem;
        border-radius: 50%;
        background: var(--accent-bright);
      }
    }
  }

  .bento-card--navy .stage-list {
    color: #c7dcf8;

    li::before {
      background: #60a5fa;
    }
  }

  .tier-ladder {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.65rem;
  }

  .tier-step {
    padding: 0.75rem 0.9rem;
    border-radius: var(--radius-md);
    background: rgba(6, 18, 38, 0.48);
    border: 1px solid rgba(147, 197, 253, 0.2);
    display: grid;
    gap: 0.2rem;
  }

  .tier-step-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: #93c5fd;

    strong {
      font-family: var(--font-sans);
      font-size: 0.9rem;
      color: #ffffff;
    }
  }

  .tier-step-desc {
    font-size: 0.82rem;
    color: #bfd7f8;
    line-height: 1.45;
  }

  .provenance-card {
    padding: 1.75rem 1.5rem;
    display: grid;
    gap: 1.25rem;
  }

  @media (min-width: 48rem) {
    .provenance-card {
      padding: 2rem 2.25rem;
    }
  }

  .provenance-stats {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
  }

  .stat-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.38rem 0.8rem;
    border-radius: var(--radius-pill);
    background: var(--bg-surface-subtle);
    border: 1px solid var(--border-subtle);
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: var(--ink-secondary);

    strong {
      color: var(--ink-primary);
    }
  }

  .provenance-table-wrap {
    inline-size: 100%;
    overflow-x: auto;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);

    table {
      inline-size: 100%;
      border-collapse: collapse;
      font-size: 0.87rem;
    }

    caption {
      text-align: start;
      padding: 0.75rem 0.95rem;
      font-size: 0.82rem;
      color: var(--ink-muted);
      border-block-end: 1px solid var(--border-subtle);
      background: var(--bg-surface-subtle);
    }

    th, td {
      text-align: start;
      padding: 0.7rem 0.95rem;
      border-block-end: 1px solid var(--border-subtle);
      vertical-align: top;
    }

    tr:last-child td {
      border-block-end: none;
    }

    th {
      font-family: var(--font-mono);
      font-size: 0.72rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--ink-muted);
      background: var(--bg-surface-subtle);
      white-space: nowrap;
    }

    td {
      color: var(--ink-secondary);
    }

    .mono-cell {
      font-family: var(--font-mono);
      font-size: 0.78rem;
      white-space: nowrap;
      font-variant-numeric: tabular-nums;
    }
  }

  .provenance-links {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem 1.25rem;
    padding-block-start: 0.5rem;
    border-block-start: 1px solid var(--border-subtle);
    font-size: 0.84rem;
    color: var(--ink-muted);
  }

  .provenance-link-group {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem 1.15rem;
  }

  /* =====================================================================
     Monthly Reflection Spotlight Banner (Main Overview Page)
     ===================================================================== */
  .reflection-banner {
    position: relative;
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    padding: 1.5rem;
    margin-block-end: 2.25rem;
    align-items: center;
  }

  @media (min-width: 64rem) {
    .reflection-banner {
      grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
      gap: 1.75rem;
      padding: 1.85rem 2.2rem;
    }
  }

  .reflection-banner-copy {
    position: relative;
    z-index: 2;
    display: grid;
    gap: 0.65rem;
  }

  .reflection-banner-kicker {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #93c5fd;
  }

  .reflection-banner-title {
    font-family: var(--font-display);
    font-size: clamp(1.32rem, 2.2vw, 1.78rem);
    line-height: 1.16;
    letter-spacing: -0.025em;
    font-weight: 700;
    color: #ffffff;
    text-wrap: balance;
  }

  .reflection-banner-desc {
    font-size: 0.93rem;
    line-height: 1.56;
    color: #c7dcf8;
    max-inline-size: 56ch;
  }

  .reflection-banner-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    padding-block-start: 0.15rem;
  }

  .reflection-banner-pill {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    padding: 0.24rem 0.65rem;
    border-radius: var(--radius-pill);
    background: rgba(96, 165, 250, 0.15);
    border: 1px solid rgba(147, 197, 253, 0.24);
    color: #dbeafe;
  }

  .reflection-banner-cta {
    position: relative;
    z-index: 2;
    display: flex;
    flex-direction: column;
    gap: 0.9rem;
    padding: 1.15rem 1.25rem;
    border-radius: var(--radius-lg);
    background: rgba(6, 18, 38, 0.56);
    border: 1px solid rgba(147, 197, 253, 0.22);
    backdrop-filter: blur(12px);
  }

  .reflection-banner-stats {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.65rem;
  }

  .reflection-stat-mini {
    display: grid;
    gap: 0.12rem;
  }

  .reflection-stat-mini strong {
    font-family: var(--font-display);
    font-size: 1.45rem;
    line-height: 1;
    letter-spacing: -0.035em;
    font-variant-numeric: tabular-nums;
    color: #ffffff;
  }

  .reflection-stat-mini span {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #93c5fd;
  }

  .reflection-banner-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.6rem;
  }

  /* =====================================================================
     PowerPoint-Style Monthly Reflection Slide Deck
     ===================================================================== */
  .deck-topbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.6rem 1rem;
    margin-block-end: 0.85rem;
  }

  main:has(.deck-shell) {
    padding-block: 1.15rem 2.25rem;
  }

  @media (min-width: 64rem) {
    main:has(.deck-shell) {
      padding-block: 1.25rem 2.5rem;
    }
  }

  .deck-topbar-left {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.65rem 1rem;
  }

  .deck-topbar .breadcrumb {
    margin-block-end: 0;
  }

  .deck-month-select {
    min-block-size: 2.25rem;
    padding-inline: 0.85rem 2rem;
    padding-block: 0.38rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    color: var(--ink-primary);
    font-family: var(--font-mono);
    font-size: 0.78rem;
    font-weight: 500;
    cursor: pointer;
    transition: border-color var(--transition-fast), background-color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
    }
  }

  .deck-topbar-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
  }

  .deck-tool-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    min-block-size: 2.25rem;
    padding-inline: 0.85rem;
    padding-block: 0.38rem;
    border-radius: var(--radius-pill);
    border: 1px solid var(--border-subtle);
    background: var(--bg-surface);
    color: var(--ink-secondary);
    font-size: 0.8rem;
    font-weight: 600;
    text-decoration: none;
    cursor: pointer;
    touch-action: manipulation;
    transition: border-color var(--transition-fast), background-color var(--transition-fast), color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      color: var(--ink-primary);
    }

    &[aria-pressed="true"] {
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
    }

    kbd {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      padding: 0.08rem 0.36rem;
      border-radius: 5px;
      border: 1px solid currentColor;
      opacity: 0.65;
    }
  }

  .deck-shell {
    display: grid;
    gap: 0.85rem;
    position: relative;
  }

  .deck-shell:fullscreen {
    background: var(--bg-canvas);
    background-image:
      radial-gradient(ellipse 68% 46% at 88% -6%, var(--mesh-1), transparent 62%),
      radial-gradient(ellipse 56% 42% at 6% 18%, var(--mesh-2), transparent 64%),
      radial-gradient(ellipse 56% 40% at 50% 100%, var(--mesh-3), transparent 72%);
    padding: 1.5rem 2.25rem 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 1rem;
    overflow: auto;
  }

  .deck-shell:fullscreen .deck-track {
    max-inline-size: 84rem;
    inline-size: 100%;
    margin-inline: auto;
  }

  .deck-shell:fullscreen .slide {
    min-block-size: min(76dvh, 46rem);
  }

  .deck-shell:fullscreen .deck-dock {
    max-inline-size: 84rem;
    inline-size: 100%;
    margin-inline: auto;
  }

  .deck-stage-wrap {
    position: relative;
    min-inline-size: 0;
  }

  .deck-track {
    display: flex;
    align-items: flex-start;
    gap: 1.25rem;
    overflow-x: auto;
    overflow-y: hidden;
    scroll-snap-type: x mandatory;
    overscroll-behavior-x: contain;
    scrollbar-width: none;
    touch-action: pan-x pan-y;
    border-radius: var(--radius-xl);
    padding-block: 0.1rem 0.25rem;

    &::-webkit-scrollbar {
      display: none;
    }
  }

  @media (prefers-reduced-motion: no-preference) {
    .deck-track {
      scroll-behavior: smooth;
    }
  }

  .slide {
    flex: 0 0 100%;
    inline-size: 100%;
    min-inline-size: 0;
    scroll-snap-align: center;
    scroll-snap-stop: always;
    position: relative;
    border-radius: var(--radius-xl);
    overflow: clip;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1.15rem;
    padding: 1.35rem 1.25rem 1.15rem;
    min-block-size: 26rem;
  }

  @media (min-width: 48rem) {
    .slide {
      padding: 1.75rem 2rem 1.3rem;
      min-block-size: 32rem;
    }
  }

  @media (min-width: 64rem) {
    .slide {
      padding: 1.9rem 2.45rem 1.3rem;
      gap: 1.1rem;
      min-block-size: clamp(32.5rem, 63dvh, 38.5rem);
    }
  }

  .slide--ice {
    background: linear-gradient(160deg, var(--bg-surface) 0%, var(--bg-surface-subtle) 100%);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    color: var(--ink-primary);
  }

  .slide--navy {
    background:
      radial-gradient(circle at 86% 12%, rgba(56, 189, 248, 0.22), transparent 50%),
      radial-gradient(circle at 12% 92%, rgba(37, 99, 235, 0.18), transparent 48%),
      linear-gradient(145deg, var(--navy-950) 0%, var(--navy-900) 54%, var(--navy-800) 100%);
    border: 1px solid rgba(147, 197, 253, 0.2);
    box-shadow: var(--shadow-navy);
    color: #f8fbff;
  }

  .slide-head {
    position: relative;
    z-index: 2;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding-block-end: 0.7rem;
    border-block-end: 1px solid var(--border-subtle);
  }

  .slide--navy .slide-head {
    border-block-end-color: rgba(147, 197, 253, 0.16);
  }

  .slide-kicker {
    font-family: var(--font-mono);
    font-size: 0.73rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--accent);
  }

  .slide--navy .slide-kicker {
    color: #93c5fd;
  }

  .slide-counter {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    padding: 0.22rem 0.65rem;
    border-radius: var(--radius-pill);
    background: var(--bg-surface-subtle);
    border: 1px solid var(--border-subtle);
    color: var(--ink-secondary);
    flex-shrink: 0;
  }

  .slide--navy .slide-counter {
    background: rgba(6, 18, 38, 0.52);
    border-color: rgba(147, 197, 253, 0.24);
    color: #dbeafe;
  }

  .slide-body {
    position: relative;
    z-index: 2;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    gap: 1.1rem;
  }

  @media (min-width: 64rem) {
    .slide-body {
      justify-content: center;
      gap: 1.15rem;
    }
  }

  .slide-title {
    font-family: var(--font-display);
    font-size: clamp(1.55rem, 2.8vw, 2.25rem);
    line-height: 1.12;
    letter-spacing: -0.03em;
    font-weight: 700;
    text-wrap: balance;
    color: var(--ink-primary);
  }

  .slide--navy .slide-title {
    color: #ffffff;
  }

  .slide-title--cover {
    font-size: clamp(2.1rem, 4.3vw, 3.4rem);
    line-height: 1.05;
    letter-spacing: -0.038em;
    max-inline-size: 18ch;
  }

  .slide-lead {
    font-size: clamp(0.96rem, 1.3vw, 1.08rem);
    line-height: 1.58;
    color: var(--ink-secondary);
    max-inline-size: 62ch;
  }

  .slide--navy .slide-lead {
    color: #c7dcf8;
  }

  .slide-foot {
    position: relative;
    z-index: 2;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem 1rem;
    padding-block-start: 0.8rem;
    border-block-start: 1px solid var(--border-subtle);
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--ink-muted);
  }

  .slide--navy .slide-foot {
    border-block-start-color: rgba(147, 197, 253, 0.14);
    color: #8fb4e8;
  }

  /* Cover slide backdrop & KPI strip */
  .slide-cover-media {
    position: absolute;
    inset-block: 0;
    inset-inline-end: 0;
    inline-size: min(56%, 34rem);
    z-index: 0;
    pointer-events: none;
    opacity: 0.52;
    -webkit-mask-image: linear-gradient(90deg, transparent 0%, #000 42%);
    mask-image: linear-gradient(90deg, transparent 0%, #000 42%);
    display: none;
  }

  @media (min-width: 48rem) {
    .slide-cover-media {
      display: block;
    }
  }

  .slide-cover-media img {
    inline-size: 100%;
    block-size: 100%;
    object-fit: cover;
  }

  .cover-kpi-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.85rem;
    margin-block-start: 0.5rem;
  }

  @media (min-width: 48rem) {
    .cover-kpi-grid {
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 1rem;
    }
  }

  .cover-kpi {
    padding: 1rem 1.15rem;
    border-radius: var(--radius-lg);
    background: rgba(6, 18, 38, 0.62);
    border: 1px solid rgba(147, 197, 253, 0.22);
    backdrop-filter: blur(12px);
    display: grid;
    gap: 0.25rem;
  }

  .cover-kpi-val {
    font-family: var(--font-display);
    font-size: clamp(1.75rem, 3vw, 2.45rem);
    font-weight: 700;
    line-height: 1;
    letter-spacing: -0.04em;
    font-variant-numeric: tabular-nums;
    color: #ffffff;
  }

  .cover-kpi-lbl {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #93c5fd;
  }

  /* Slide 2: Executive Map split layout */
  .slide-split {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    align-items: start;
  }

  @media (min-width: 56rem) {
    .slide-split {
      grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
      gap: 1.75rem;
    }
  }

  .slide-split--weighted {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 1.25rem;
    align-items: start;
  }

  @media (min-width: 56rem) {
    .slide-split--weighted {
      grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
      gap: 1.75rem;
    }
  }

  .shift-list {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.85rem;
  }

  .shift-card {
    padding: 1rem 1.15rem;
    border-radius: var(--radius-lg);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    gap: 0.85rem;
    align-items: start;
  }

  .shift-num {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    font-weight: 700;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    border-radius: 8px;
    padding: 0.24rem 0.48rem;
    font-variant-numeric: tabular-nums;
  }

  .shift-card h3 {
    font-family: var(--font-display);
    font-size: 1rem;
    line-height: 1.24;
    letter-spacing: -0.015em;
    color: var(--ink-primary);
    margin-block-end: 0.25rem;
  }

  .shift-card p {
    font-size: 0.86rem;
    line-height: 1.5;
    color: var(--ink-secondary);
  }

  .theme-chart-panel {
    padding: 1.2rem 1.25rem;
    border-radius: var(--radius-lg);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    display: grid;
    gap: 0.9rem;
  }

  .theme-chart-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--ink-muted);
  }

  .theme-bars {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.65rem;
  }

  .theme-bar-btn {
    inline-size: 100%;
    text-align: start;
    padding: 0.65rem 0.8rem;
    border-radius: var(--radius-md);
    border: 1px solid var(--border-subtle);
    background: var(--bg-surface-subtle);
    cursor: pointer;
    display: grid;
    gap: 0.42rem;
    transition: border-color var(--transition-fast), background-color var(--transition-fast), transform var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      transform: translateX(3px);
    }
  }

  .theme-bar-top {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 0.6rem;
  }

  .theme-bar-name {
    font-family: var(--font-display);
    font-size: 0.92rem;
    font-weight: 700;
    color: var(--ink-primary);
  }

  .theme-bar-meta {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    font-variant-numeric: tabular-nums;
    color: var(--accent);
    white-space: nowrap;
  }

  .theme-bar-track {
    block-size: 0.42rem;
    border-radius: var(--radius-pill);
    background: var(--accent-soft);
    overflow: hidden;
  }

  .theme-bar-fill {
    block-size: 100%;
    border-radius: var(--radius-pill);
    background: linear-gradient(90deg, var(--accent) 0%, var(--accent-bright) 100%);
  }

  /* Category Synthesis Slide (Navy) */
  .takeaway-list {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.85rem;
  }

  .takeaway-item {
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    gap: 0.85rem;
    align-items: start;
    padding: 0.95rem 1.1rem;
    border-radius: var(--radius-lg);
    background: rgba(6, 18, 38, 0.48);
    border: 1px solid rgba(147, 197, 253, 0.18);
  }

  .takeaway-idx {
    font-family: var(--font-mono);
    font-size: 0.78rem;
    font-weight: 700;
    color: #7dd3fc;
    padding-block-start: 0.1rem;
    font-variant-numeric: tabular-nums;
  }

  .takeaway-text {
    font-size: 0.94rem;
    line-height: 1.56;
    color: #e6f0ff;
  }

  .synth-aside {
    display: grid;
    gap: 0.9rem;
  }

  .synth-metrics {
    display: grid;
    gap: 0.7rem;
  }

  .synth-metric-card {
    padding: 0.9rem 1.05rem;
    border-radius: var(--radius-md);
    background: rgba(6, 18, 38, 0.58);
    border: 1px solid rgba(147, 197, 253, 0.22);
    display: grid;
    gap: 0.18rem;
  }

  .synth-metric-val {
    font-family: var(--font-display);
    font-size: clamp(1.45rem, 2.2vw, 1.9rem);
    font-weight: 700;
    line-height: 1.08;
    letter-spacing: -0.03em;
    font-variant-numeric: tabular-nums;
    color: #ffffff;
  }

  .synth-metric-lbl {
    font-size: 0.83rem;
    color: #d6e6fb;
    line-height: 1.35;
  }

  .synth-metric-src {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    color: #93c5fd;
  }

  .spotlight-box {
    padding: 0.95rem 1.05rem;
    border-radius: var(--radius-md);
    background: rgba(14, 36, 77, 0.52);
    border: 1px solid rgba(147, 197, 253, 0.18);
    display: grid;
    gap: 0.6rem;
  }

  .spotlight-box-title {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #93c5fd;
  }

  .spotlight-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
  }

  .spotlight-pill {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    padding: 0.26rem 0.62rem;
    border-radius: var(--radius-pill);
    background: rgba(96, 165, 250, 0.16);
    border: 1px solid rgba(147, 197, 253, 0.28);
    color: #e0f2fe;
  }

  /* Category Talk Learnings Grid Slide (Ice) */
  .slide-talk-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.85rem;
  }

  @media (min-width: 48rem) {
    .slide-talk-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.95rem;
    }
  }

  @media (min-width: 64rem) {
    .slide-talk-grid--cols-3 {
      grid-template-columns: repeat(3, minmax(0, 1fr));
    }
    .slide-talk-grid--cols-2 {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  .slide-talk-card {
    padding: 1rem 1.1rem;
    border-radius: var(--radius-lg);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    display: flex;
    flex-direction: column;
    gap: 0.48rem;
    transition: transform var(--transition-fast), border-color var(--transition-fast), box-shadow var(--transition-fast);

    &:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
      box-shadow: var(--shadow-card);
    }
  }

  .slide-talk-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
  }

  .slide-talk-tag {
    font-family: var(--font-mono);
    font-size: 0.68rem;
    font-weight: 600;
    padding: 0.18rem 0.55rem;
    border-radius: var(--radius-pill);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    color: var(--accent);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-inline-size: 70%;
  }

  .slide-talk-date {
    font-family: var(--font-mono);
    font-size: 0.69rem;
    color: var(--ink-muted);
    font-variant-numeric: tabular-nums;
    flex-shrink: 0;
  }

  .slide-talk-title {
    font-family: var(--font-display);
    font-size: 0.98rem;
    line-height: 1.24;
    letter-spacing: -0.018em;
    font-weight: 700;

    a {
      color: var(--ink-primary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
        text-decoration: underline;
      }
    }
  }

  .slide-talk-speaker {
    font-size: 0.77rem;
    font-weight: 500;
    color: var(--ink-muted);
  }

  .slide-talk-learning {
    font-size: 0.84rem;
    line-height: 1.48;
    color: var(--ink-secondary);
    flex: 1;
  }

  .slide-talk-link {
    font-size: 0.77rem;
    font-weight: 600;
    color: var(--accent);
    text-decoration: none;
    margin-block-start: 0.15rem;

    &:hover {
      color: var(--accent-hover);
      text-decoration: underline;
    }
  }

  /* Playbook Closing Slide (Navy) */
  .playbook-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.85rem;
  }

  @media (min-width: 48rem) {
    .playbook-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (min-width: 64rem) {
    .playbook-grid {
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 1rem;
    }
  }

  .playbook-card {
    padding: 1.05rem 1.15rem;
    border-radius: var(--radius-lg);
    background: rgba(6, 18, 38, 0.56);
    border: 1px solid rgba(147, 197, 253, 0.2);
    display: grid;
    align-content: start;
    gap: 0.42rem;
  }

  .playbook-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.69rem;
    color: #93c5fd;
  }

  .playbook-num {
    font-weight: 700;
    color: #7dd3fc;
  }

  .playbook-card h3 {
    font-family: var(--font-display);
    font-size: 0.98rem;
    line-height: 1.24;
    letter-spacing: -0.015em;
    color: #ffffff;
  }

  .playbook-card p {
    font-size: 0.83rem;
    line-height: 1.48;
    color: #c7dcf8;
  }

  /* Deck Navigation Dock (PowerPoint Controls Bar) */
  .deck-dock {
    position: sticky;
    inset-block-end: 0.65rem;
    z-index: 15;
    display: grid;
    grid-template-columns: auto minmax(0, 1fr) auto;
    align-items: center;
    gap: 0.75rem 1rem;
    padding: 0.65rem 0.95rem;
    border-radius: var(--radius-xl);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-card);
    backdrop-filter: blur(12px) saturate(135%);
  }

  .deck-nav-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    min-block-size: 2.5rem;
    min-inline-size: 2.5rem;
    padding-inline: 1rem;
    border-radius: var(--radius-pill);
    border: 1px solid var(--border-subtle);
    background: var(--bg-surface-subtle);
    color: var(--ink-primary);
    font-size: 0.84rem;
    font-weight: 600;
    cursor: pointer;
    touch-action: manipulation;
    transition: border-color var(--transition-fast), background-color var(--transition-fast), transform var(--transition-fast), opacity var(--transition-fast);

    &:hover:not(:disabled) {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      transform: translateY(-1px);
    }

    &:disabled {
      opacity: 0.42;
      cursor: not-allowed;
    }
  }

  @media (max-width: 36rem) {
    .deck-nav-btn .deck-nav-label {
      display: none;
    }
    .deck-nav-btn {
      padding-inline: 0.75rem;
    }
  }

  .deck-dock-center {
    display: grid;
    gap: 0.35rem;
    justify-items: center;
    min-inline-size: 0;
  }

  .deck-dock-status {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 0.78rem;
    color: var(--ink-secondary);
    max-inline-size: 100%;
    overflow: hidden;
  }

  .deck-dock-counter {
    font-family: var(--font-mono);
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    color: var(--accent);
    flex-shrink: 0;
  }

  .deck-dock-title {
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    font-weight: 500;
  }

  .deck-markers {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-wrap: wrap;
    gap: 0.12rem;
  }

  /* WCAG 2.5.8 >=24x24 target size via transparent padding + background-clip,
     WCAG 1.4.1 non-color active indicator via wider pill + outline border */
  .deck-marker {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-inline-size: 24px;
    min-block-size: 24px;
    padding: 0;
    border: none;
    background: transparent;
    cursor: pointer;
    touch-action: manipulation;
  }

  .deck-marker-dot {
    display: block;
    inline-size: 8px;
    block-size: 8px;
    border-radius: var(--radius-pill);
    background: var(--ink-muted);
    opacity: 0.45;
    border: 1.5px solid transparent;
    transition: inline-size var(--transition-fast), background-color var(--transition-fast), opacity var(--transition-fast), border-color var(--transition-fast);
  }

  .deck-marker:hover .deck-marker-dot {
    opacity: 0.85;
    background: var(--accent);
  }

  .deck-marker[aria-current="true"] .deck-marker-dot {
    inline-size: 22px;
    block-size: 9px;
    background: var(--accent);
    opacity: 1;
    border-color: var(--accent-bright);
    box-shadow: 0 0 0 2px var(--accent-soft);
  }

  /* Slide Sorter Overview Grid (PowerPoint Grid View) */
  .deck-sorter {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 0.9rem;

    &[hidden] {
      display: none;
    }
  }

  @media (min-width: 44rem) {
    .deck-sorter {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (min-width: 64rem) {
    .deck-sorter {
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 1.05rem;
    }
  }

  .sorter-card {
    text-align: start;
    padding: 1.1rem 1.2rem;
    border-radius: var(--radius-lg);
    cursor: pointer;
    display: grid;
    gap: 0.45rem;
    align-content: start;
    min-block-size: 8.5rem;
    transition: transform var(--transition-fast), border-color var(--transition-fast), box-shadow var(--transition-fast);

    &:hover {
      transform: translateY(-2px);
    }

    &[aria-current="true"] {
      outline: 2px solid var(--accent);
      outline-offset: 2px;
    }
  }

  .sorter-card--ice {
    background: linear-gradient(160deg, var(--bg-surface) 0%, var(--bg-surface-subtle) 100%);
    border: 1px solid var(--border-subtle);
    color: var(--ink-primary);
  }

  .sorter-card--navy {
    background: linear-gradient(145deg, var(--navy-950) 0%, var(--navy-900) 60%, var(--navy-800) 100%);
    border: 1px solid rgba(147, 197, 253, 0.22);
    color: #f8fbff;
  }

  .sorter-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--accent);
  }

  .sorter-card--navy .sorter-card-top {
    color: #93c5fd;
  }

  .sorter-card-title {
    font-family: var(--font-display);
    font-size: 1rem;
    font-weight: 700;
    line-height: 1.24;
    letter-spacing: -0.015em;
  }

  .sorter-card-sub {
    font-size: 0.8rem;
    line-height: 1.42;
    color: var(--ink-secondary);
  }

  .sorter-card--navy .sorter-card-sub {
    color: #c7dcf8;
  }

  /* Print-friendly PowerPoint PDF export */
  @media print {
    .site-header,
    .site-footer,
    .deck-topbar,
    .deck-dock,
    .deck-sorter {
      display: none !important;
    }

    .deck-track {
      display: block !important;
      overflow: visible !important;
    }

    .slide {
      break-after: page;
      page-break-after: always;
      margin-block-end: 1rem;
      min-block-size: auto;
      box-shadow: none !important;
    }
  }

  /* Restrained entrance motion (strictly opt-in for reduced-motion safety) */
  @media (prefers-reduced-motion: no-preference) {
    .reveal-card {
      animation: fade-lift 520ms var(--ease-out-expo) both;
      animation-delay: var(--reveal-delay, 0ms);
    }
  }

  @media (pointer: coarse) {
    .nav-link,
    .theme-toggle,
    .tag-chip,
    .btn,
    .deck-tool-btn,
    .deck-nav-btn {
      min-block-size: 2.75rem;
    }
  }

  @media (forced-colors: active) {
    .nav-link[aria-current="page"],
    .breadcrumb a[aria-current="page"] {
      text-decoration: underline;
    }
    .deck-marker[aria-current="true"] .deck-marker-dot {
      outline: 2px solid ButtonText;
    }
  }
}

@keyframes fade-lift {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes optical-sweep {
  0% {
    transform: translateY(0);
    opacity: 0.16;
  }
  50% {
    opacity: 0.42;
  }
  100% {
    transform: translateY(7.5rem);
    opacity: 0.16;
  }
}

@layer utilities {
  .visually-hidden:where(:not(:focus-within, :active)),
  .sr-only {
    position: absolute !important;
    clip-path: inset(50%) !important;
    overflow: hidden !important;
    inline-size: 1px !important;
    block-size: 1px !important;
    margin: -1px !important;
    padding: 0 !important;
    border: 0 !important;
    white-space: nowrap !important;
  }
}
"""

APP_JS = """(() => {
  const meta = document.querySelector('meta[name="color-scheme"]');
  const toggleBtn = document.getElementById("theme-toggle");
  const systemMedia = window.matchMedia("(prefers-color-scheme: dark)");

  function getSystemScheme() {
    return systemMedia.matches ? "dark" : "light";
  }

  function getRenderedScheme() {
    if (meta && (meta.content === "light" || meta.content === "dark")) {
      return meta.content;
    }
    return getSystemScheme();
  }

  function applyScheme(value) {
    if (!meta) return;
    meta.content = value === "light" || value === "dark" ? value : "light dark";
  }

  if (toggleBtn) {
    toggleBtn.addEventListener("click", () => {
      const current = getRenderedScheme();
      const target = current === "dark" ? "light" : "dark";
      const system = getSystemScheme();
      try {
        if (target === system) {
          localStorage.removeItem("color-scheme");
          applyScheme("light dark");
        } else {
          localStorage.setItem("color-scheme", target);
          applyScheme(target);
        }
      } catch (e) {
        applyScheme(target);
      }
    });
  }

  systemMedia.addEventListener("change", () => {
    try {
      if (!localStorage.getItem("color-scheme")) {
        applyScheme("light dark");
      }
    } catch (e) {}
  });

  window.addEventListener("storage", (event) => {
    if (event.key === "color-scheme") {
      applyScheme(event.newValue || "light dark");
    }
  });

  // Search, week & tag filtering on the overview page
  const searchInput = document.getElementById("search-input");
  const weekSelect = document.getElementById("week-select");
  const tagButtons = Array.from(document.querySelectorAll(".tag-chip[data-tag]"));
  const cards = Array.from(document.querySelectorAll(".talk-card"));
  const weekSections = Array.from(document.querySelectorAll(".week-section"));
  const resultsCount = document.getElementById("results-count");
  const clearBtn = document.getElementById("clear-filters");
  const noMatches = document.getElementById("no-matches");

  if (cards.length) {
    let activeTag = "";

    function updateFilter() {
      const query = (searchInput ? searchInput.value : "").trim().toLowerCase();
      const selectedWeek = weekSelect ? weekSelect.value : "";
      let visibleCount = 0;

      for (const card of cards) {
        const haystack = card.dataset.search || "";
        const cardTags = (card.dataset.tags || "").split(",").filter(Boolean);
        const cardWeek = card.dataset.week || "";

        const matchQuery = !query || haystack.includes(query);
        const matchTag = !activeTag || cardTags.includes(activeTag);
        const matchWeek = !selectedWeek || cardWeek === selectedWeek;

        const visible = matchQuery && matchTag && matchWeek;
        card.hidden = !visible;
        if (visible) visibleCount += 1;
      }

      for (const section of weekSections) {
        const hasVisible = section.querySelector(".talk-card:not([hidden])") !== null;
        section.hidden = !hasVisible;
      }

      const hasFilters = Boolean(query || activeTag || selectedWeek);
      if (resultsCount) {
        resultsCount.textContent = hasFilters
          ? `Showing ${visibleCount} of ${cards.length} talks`
          : `${cards.length} ${cards.length === 1 ? "talk" : "talks"}`;
      }
      if (clearBtn) {
        clearBtn.hidden = !hasFilters;
      }
      if (noMatches) {
        noMatches.hidden = visibleCount > 0;
      }
    }

    if (searchInput) {
      searchInput.addEventListener("input", updateFilter);
    }
    if (weekSelect) {
      weekSelect.addEventListener("change", updateFilter);
    }
    for (const btn of tagButtons) {
      btn.addEventListener("click", () => {
        const tag = btn.dataset.tag || "";
        activeTag = activeTag === tag ? "" : tag;
        for (const b of tagButtons) {
          b.setAttribute("aria-pressed", String(b.dataset.tag === activeTag));
        }
        updateFilter();
      });
    }
    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        if (searchInput) searchInput.value = "";
        if (weekSelect) weekSelect.value = "";
        activeTag = "";
        for (const b of tagButtons) {
          b.setAttribute("aria-pressed", "false");
        }
        updateFilter();
      });
    }
  }

  // Monthly Reflection Slide Deck controller (scroll-snap + keyboard + overview + fullscreen)
  const deckShell = document.getElementById("reflection-deck");
  const deckTrack = document.getElementById("deck-track");
  if (!deckShell || !deckTrack) return;

  const slides = Array.from(deckTrack.querySelectorAll(".slide"));
  if (!slides.length) return;

  const prevBtn = deckShell.querySelector('[data-deck-action="prev"]');
  const nextBtn = deckShell.querySelector('[data-deck-action="next"]');
  const markerNav = deckShell.querySelector(".deck-markers");
  const dockCounter = document.getElementById("deck-dock-counter");
  const dockTitle = document.getElementById("deck-dock-title");
  const liveStatus = document.getElementById("deck-status");
  const sorterToggle = document.getElementById("deck-sorter-toggle");
  const sorterGrid = document.getElementById("deck-sorter");
  const stageWrap = document.getElementById("deck-stage-wrap");
  const deckDock = document.getElementById("deck-dock");
  const fullscreenBtn = document.getElementById("deck-fullscreen-btn");
  const monthSelect = document.getElementById("deck-month-select");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  if (monthSelect) {
    monthSelect.addEventListener("change", () => {
      if (monthSelect.value) {
        window.location.href = monthSelect.value;
      }
    });
  }

  // Build slide marker buttons dynamically from slide metadata
  const markers = [];
  if (markerNav) {
    markerNav.innerHTML = "";
    slides.forEach((slide, idx) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "deck-marker";
      const label = slide.dataset.markerName || `Go to slide ${idx + 1}`;
      btn.setAttribute("aria-label", label);
      btn.dataset.slideTarget = String(idx);
      const dot = document.createElement("span");
      dot.className = "deck-marker-dot";
      dot.setAttribute("aria-hidden", "true");
      btn.appendChild(dot);
      btn.addEventListener("click", () => goToSlide(idx));
      markerNav.appendChild(btn);
      markers.push(btn);
    });
  }

  const sorterCards = sorterGrid ? Array.from(sorterGrid.querySelectorAll(".sorter-card")) : [];

  let activeIdx = 0;
  let settledIdx = 0;
  let pendingIdx = null;
  let scrollRaf = null;
  let settleTimer = null;

  function nearestSlideIndex() {
    const trackRect = deckTrack.getBoundingClientRect();
    const trackCenter = trackRect.left + trackRect.width / 2;
    let bestIdx = 0;
    let bestDist = Infinity;
    for (let i = 0; i < slides.length; i += 1) {
      const r = slides[i].getBoundingClientRect();
      const dist = Math.abs(r.left + r.width / 2 - trackCenter);
      if (dist < bestDist) {
        bestDist = dist;
        bestIdx = i;
      }
    }
    return bestIdx;
  }

  function syncTrackHeight(idx) {
    const activeSlide = slides[idx];
    if (!activeSlide) return;
    const h = activeSlide.offsetHeight;
    if (h > 0) {
      deckTrack.style.height = `${h + 6}px`;
    }
  }

  function updateIndicators(idx) {
    activeIdx = idx;
    const total = slides.length;
    const numStr = String(idx + 1).padStart(2, "0");
    const totalStr = String(total).padStart(2, "0");
    if (dockCounter) dockCounter.textContent = `${numStr} / ${totalStr}`;
    if (dockTitle) dockTitle.textContent = slides[idx].dataset.slideTitle || "";
    syncTrackHeight(idx);

    markers.forEach((m, i) => {
      if (i === idx) {
        m.setAttribute("aria-current", "true");
      } else {
        m.removeAttribute("aria-current");
      }
    });
    sorterCards.forEach((c, i) => {
      if (i === idx) {
        c.setAttribute("aria-current", "true");
      } else {
        c.removeAttribute("aria-current");
      }
    });
  }

  window.addEventListener("resize", () => {
    syncTrackHeight(activeIdx);
  });

  function updateNavButtons(idx) {
    const atStart = idx <= 0;
    const atEnd = idx >= slides.length - 1;
    if (prevBtn) {
      const wasFocused = document.activeElement === prevBtn;
      prevBtn.disabled = atStart;
      if (atStart && wasFocused && nextBtn && !nextBtn.disabled) {
        nextBtn.focus();
      }
    }
    if (nextBtn) {
      const wasFocused = document.activeElement === nextBtn;
      nextBtn.disabled = atEnd;
      if (atEnd && wasFocused && prevBtn && !prevBtn.disabled) {
        prevBtn.focus();
      }
    }
  }

  function syncHash(idx) {
    const hash = `#slide-${idx + 1}`;
    if (window.location.hash !== hash) {
      try {
        history.replaceState(null, "", hash);
      } catch (e) {}
    }
  }

  function onScrollSettled(silent) {
    const idx = nearestSlideIndex();
    pendingIdx = null;
    updateIndicators(idx);
    updateNavButtons(idx);
    syncHash(idx);
    if (!silent && idx !== settledIdx && liveStatus) {
      const title = slides[idx].dataset.slideTitle || "";
      liveStatus.textContent = `Slide ${idx + 1} of ${slides.length}${title ? `: ${title}` : ""}`;
    }
    settledIdx = idx;
  }

  function goToSlide(targetIdx, { instant = false, focusHeading = false } = {}) {
    const clamped = Math.max(0, Math.min(slides.length - 1, targetIdx));
    if (sorterGrid && !sorterGrid.hidden) {
      setSorterOpen(false);
    }
    pendingIdx = clamped;
    updateIndicators(clamped);
    updateNavButtons(clamped);

    const targetSlide = slides[clamped];
    const targetLeft = targetSlide.offsetLeft - deckTrack.offsetLeft;
    const behavior = instant || reducedMotion.matches ? "auto" : "smooth";
    deckTrack.scrollTo({ left: targetLeft, behavior });

    if (instant || reducedMotion.matches) {
      onScrollSettled(false);
    }
    if (focusHeading) {
      const h = targetSlide.querySelector("h1, h2");
      if (h) {
        h.setAttribute("tabindex", "-1");
        h.focus({ preventScroll: true });
      }
    }
  }

  function stepSlide(delta) {
    const base = pendingIdx !== null ? pendingIdx : nearestSlideIndex();
    const target = Math.max(0, Math.min(slides.length - 1, base + delta));
    if (target !== base) {
      goToSlide(target);
    }
  }

  if (prevBtn) prevBtn.addEventListener("click", () => stepSlide(-1));
  if (nextBtn) nextBtn.addEventListener("click", () => stepSlide(1));

  // Jump links inside slides (e.g. Slide 2 theme bars)
  deckShell.querySelectorAll("[data-jump-slide]").forEach((el) => {
    el.addEventListener("click", () => {
      const idx = Number.parseInt(el.dataset.jumpSlide || "0", 10);
      if (!Number.isNaN(idx)) {
        goToSlide(idx, { focusHeading: true });
      }
    });
  });

  // Slide sorter toggle
  function setSorterOpen(open) {
    if (!sorterGrid || !stageWrap || !deckDock || !sorterToggle) return;
    sorterGrid.hidden = !open;
    stageWrap.hidden = open;
    deckDock.hidden = open;
    sorterToggle.setAttribute("aria-pressed", String(open));
  }

  if (sorterToggle && sorterGrid) {
    sorterToggle.addEventListener("click", () => {
      setSorterOpen(sorterGrid.hidden);
    });
    sorterCards.forEach((card, idx) => {
      card.addEventListener("click", () => {
        goToSlide(idx, { instant: true, focusHeading: true });
      });
    });
  }

  // Fullscreen presentation toggle
  if (fullscreenBtn) {
    if (!document.fullscreenEnabled || !deckShell.requestFullscreen) {
      fullscreenBtn.hidden = true;
    } else {
      fullscreenBtn.addEventListener("click", () => {
        if (document.fullscreenElement === deckShell) {
          document.exitFullscreen().catch(() => {});
        } else {
          deckShell.requestFullscreen().catch(() => {});
        }
      });
      document.addEventListener("fullscreenchange", () => {
        const isFs = document.fullscreenElement === deckShell;
        fullscreenBtn.setAttribute("aria-pressed", String(isFs));
        const lbl = fullscreenBtn.querySelector(".fs-label");
        if (lbl) lbl.textContent = isFs ? "Exit" : "Present";
        // Re-align snapped slide after viewport geometry changes
        requestAnimationFrame(() => goToSlide(activeIdx, { instant: true }));
      });
    }
  }

  // Scroll listeners: rAF live markers + scrollend (with debounced scroll fallback)
  const supportsScrollEnd = "onscrollend" in window;
  deckTrack.addEventListener(
    "scroll",
    () => {
      if (pendingIdx === null && scrollRaf === null) {
        scrollRaf = requestAnimationFrame(() => {
          scrollRaf = null;
          const idx = nearestSlideIndex();
          if (idx !== activeIdx) {
            updateIndicators(idx);
          }
        });
      }
      if (!supportsScrollEnd) {
        clearTimeout(settleTimer);
        settleTimer = setTimeout(() => onScrollSettled(false), 140);
      }
    },
    { passive: true },
  );

  if (supportsScrollEnd) {
    deckTrack.addEventListener("scrollend", () => onScrollSettled(false));
  }

  // Keyboard navigation (preserves native behavior on form controls, links, and buttons)
  document.addEventListener("keydown", (event) => {
    if (event.metaKey || event.ctrlKey || event.altKey) return;
    const tag = (event.target && event.target.tagName) ? event.target.tagName.toLowerCase() : "";
    if (tag === "input" || tag === "textarea" || tag === "select") return;

    const sorterOpen = Boolean(sorterGrid && !sorterGrid.hidden);

    if (event.key === "Escape" && sorterOpen) {
      event.preventDefault();
      setSorterOpen(false);
      if (sorterToggle) sorterToggle.focus();
      return;
    }

    if (event.key === "g" || event.key === "G") {
      if (sorterToggle) {
        event.preventDefault();
        setSorterOpen(!sorterOpen);
      }
      return;
    }

    if (event.key === "f" || event.key === "F") {
      if (fullscreenBtn && !fullscreenBtn.hidden) {
        event.preventDefault();
        fullscreenBtn.click();
      }
      return;
    }

    if (sorterOpen) return;

    if (event.key === "ArrowRight" || event.key === "PageDown") {
      event.preventDefault();
      stepSlide(1);
    } else if (event.key === "ArrowLeft" || event.key === "PageUp") {
      event.preventDefault();
      stepSlide(-1);
    } else if (event.key === "Home") {
      event.preventDefault();
      goToSlide(0);
    } else if (event.key === "End") {
      event.preventDefault();
      goToSlide(slides.length - 1);
    }
  });

  // Initial sync from URL hash (#slide-N) without live announcement on load
  const hashMatch = /^#slide-(\\d+)$/.exec(window.location.hash);
  if (hashMatch) {
    const startIdx = Math.max(0, Math.min(slides.length - 1, Number.parseInt(hashMatch[1], 10) - 1));
    goToSlide(startIdx, { instant: true });
    settledIdx = startIdx;
    if (liveStatus) liveStatus.textContent = "";
  } else {
    updateIndicators(0);
    updateNavButtons(0);
    settledIdx = 0;
  }
})();
"""


def _esc(value: str) -> str:
    return html.escape(value or "", quote=True)


def _strip_leading_h1_and_meta_quote(body_md: str) -> str:
    """Remove duplicate top H1 and metadata blockquote when rendering the article page."""
    lines = body_md.splitlines()
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx < len(lines) and lines[idx].startswith("# "):
        idx += 1
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    while idx < len(lines) and lines[idx].startswith(">"):
        idx += 1
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    return "\n".join(lines[idx:])


def _render_markdown_with_toc(body_md: str) -> tuple[str, list[tuple[str, str]]]:
    cleaned = _strip_leading_h1_and_meta_quote(body_md)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"permalink": False, "toc_depth": "2-2"}},
    )
    rendered_html = md.convert(cleaned)
    # Enhance semantic table headers and wrap tables in a scrollable container
    rendered_html = re.sub(r"<th>", '<th scope="col">', rendered_html)
    rendered_html = re.sub(
        r"(<table>.*?</table>)",
        r'<div class="table-wrap">\1</div>',
        rendered_html,
        flags=re.DOTALL,
    )
    toc_items: list[tuple[str, str]] = []
    for token in getattr(md, "toc_tokens", []):
        toc_items.append((str(token.get("id", "")), html.unescape(str(token.get("name", "")))))
    return rendered_html, toc_items


def _bento_week_layout(total: int) -> list[tuple[str, str]]:
    """Return per-card (grid_span_class, surface_variant) packed into exact 12-column rows.

    Follows design.md Sections 1.3 and 4.3:
    - Row 1 opens with the signature 7/5 Midnight Navy + Light Ice-Blue split (or 12-col solo card).
    - Subsequent rows alternate 4/4/4, 6/6, and 5/7 so every row sums to 12 columns with zero orphans,
      maintaining ~65-70% Light Ice-Blue and ~30-35% Deep Midnight Navy across multi-talk weeks.
    """
    if total <= 0:
        return []
    if total == 1:
        return [("bento-span-12", "talk-card--navy")]
    if total == 2:
        return [("bento-span-7", "talk-card--navy"), ("bento-span-5", "talk-card--ice")]
    if total == 3:
        return [
            ("bento-span-7", "talk-card--navy"),
            ("bento-span-5", "talk-card--ice"),
            ("bento-span-12", "talk-card--ice"),
        ]

    # Row 1: signature 7 (navy) + 5 (ice)
    layout: list[tuple[str, str]] = [
        ("bento-span-7", "talk-card--navy"),
        ("bento-span-5", "talk-card--ice"),
    ]
    rem = total - 2
    if rem % 3 == 0:
        n3, n2 = rem // 3, 0
    elif rem % 3 == 1:
        n3, n2 = (rem - 4) // 3, 2
    else:
        n3, n2 = (rem - 2) // 3, 1

    # Interleave 3-card (4/4/4) and 2-card (6/6 or 5/7) rows for asymmetrical rhythm
    row_sizes: list[int] = []
    r3, r2 = n3, n2
    while r3 > 0 or r2 > 0:
        if r3 > 0:
            row_sizes.append(3)
            r3 -= 1
        if r2 > 0:
            row_sizes.append(2)
            r2 -= 1

    total_cols = 12 * (1 + len(row_sizes))
    target_navy_cols = round(total_cols * 0.33)
    navy_cols = 7

    for row_idx, size in enumerate(row_sizes):
        if size == 3:
            if navy_cols + 4 <= target_navy_cols + 2:
                navy_pos = (row_idx + 1) % 3
                for pos in range(3):
                    variant = "talk-card--navy" if pos == navy_pos else "talk-card--ice"
                    layout.append(("bento-span-4", variant))
                navy_cols += 4
            else:
                layout.extend([("bento-span-4", "talk-card--ice")] * 3)
        else:
            if navy_cols + 7 <= target_navy_cols + 1:
                layout.extend([("bento-span-5", "talk-card--ice"), ("bento-span-7", "talk-card--navy")])
                navy_cols += 7
            elif navy_cols + 6 <= target_navy_cols + 2:
                layout.extend([("bento-span-6", "talk-card--ice"), ("bento-span-6", "talk-card--navy")])
                navy_cols += 6
            else:
                layout.extend([("bento-span-6", "talk-card--ice"), ("bento-span-6", "talk-card--ice")])

    return layout


def _bento_card_layout(idx: int, total: int) -> tuple[str, str]:
    """Return (grid_span_class, surface_variant) for an asymmetrical bento cadence."""
    return _bento_week_layout(total)[idx]


def _render_sparkbar_svg(docs: list[SummaryDocument]) -> str:
    """Render a minimal inline SVG telemetry bar chart from archived talk insight counts."""
    counts = [max(len(d.learning_points_preview), 2) for d in reversed(docs[:6])]
    while len(counts) < 6:
        counts.insert(0, 2)
    peak = max(counts) or 1
    bars: list[str] = []
    for i, val in enumerate(counts):
        h = max(6, round((val / peak) * 24))
        x = i * 11 + 2
        y = 26 - h
        fill = "#2563eb" if i == len(counts) - 1 else "currentColor"
        opacity = "0.95" if i == len(counts) - 1 else "0.28"
        bars.append(
            f'<rect x="{x}" y="{y}" width="7" height="{h}" rx="3" fill="{fill}" fill-opacity="{opacity}"/>'
        )
    return (
        '<svg class="metric-spark" viewBox="0 0 68 28" aria-hidden="true">'
        + "".join(bars)
        + "</svg>"
    )


def _reflection_slide_count(reflection: MonthlyReflectionDocument) -> int:
    """Return total slide count for a monthly reflection deck."""
    return 2 + 2 * len(reflection.groups) + (1 if reflection.playbook else 0)


def _render_header(
    prefix: str,
    repo_url: str,
    channel_url: str,
    *,
    active_page: str = "",
) -> str:
    overview_current = ' aria-current="page"' if active_page == "overview" else ""
    reflections_current = ' aria-current="page"' if active_page == "reflections" else ""
    how_current = ' aria-current="page"' if active_page == "how-it-works" else ""
    return f"""<header class="site-header">
  <a class="skip-link visually-hidden" href="#main-content">Skip to main content</a>
  <div class="container header-inner">
    <a class="brand" href="{prefix}index.html">
      <svg class="brand-mark" viewBox="0 0 32 32" fill="none" aria-hidden="true">
        <defs>
          <linearGradient id="brand-grad" x1="0" y1="0" x2="32" y2="32" gradientUnits="userSpaceOnUse">
            <stop offset="0%" stop-color="#07142B"/>
            <stop offset="55%" stop-color="#1D4ED8"/>
            <stop offset="100%" stop-color="#38BDF8"/>
          </linearGradient>
        </defs>
        <rect width="32" height="32" rx="9" fill="url(#brand-grad)"/>
        <path d="M16 7.5 23.5 21.5h-4.4L16 15.6l-3.1 5.9H8.5L16 7.5Z" fill="#F8FBFF"/>
        <circle cx="16" cy="22.8" r="2" fill="#93C5FD"/>
      </svg>
      <span class="brand-text">
        <span class="brand-title">AI Engineer Digest</span>
        <span class="brand-sub">@aiDotEngineer</span>
      </span>
    </a>
    <nav class="header-nav" aria-label="Primary">
      <a class="nav-link" href="{prefix}index.html"{overview_current}>Overview</a>
      <a class="nav-link" href="{prefix}reflections/index.html"{reflections_current}>Monthly Reflection</a>
      <a class="nav-link" href="{prefix}how-it-works/index.html"{how_current}>How It Works</a>
      <a class="nav-link" href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">YouTube</a>
      <a class="nav-link" href="{prefix}feed.xml">RSS</a>
      <a class="nav-link" href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">GitHub</a>
      <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Toggle color theme">
        <span class="icon-to-dark">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
          <span>Dark</span>
        </span>
        <span class="icon-to-light">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32 1.41 1.41M2 12h2m16 0h2M4.93 19.07l1.41-1.41m11.32-11.32 1.41-1.41"/></svg>
          <span>Light</span>
        </span>
      </button>
    </nav>
  </div>
</header>"""


def _render_page_shell(
    *,
    title: str,
    description: str,
    prefix: str,
    main_html: str,
    repo_url: str,
    channel_url: str,
    active_page: str = "",
) -> str:
    favicon = (
        "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
        "%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='32' y2='32' gradientUnits='userSpaceOnUse'%3E"
        "%3Cstop offset='0%25' stop-color='%2307142B'/%3E%3Cstop offset='60%25' stop-color='%231D4ED8'/%3E"
        "%3Cstop offset='100%25' stop-color='%2338BDF8'/%3E%3C/linearGradient%3E%3C/defs%3E"
        "%3Crect width='32' height='32' rx='9' fill='url(%23g)'/%3E"
        "%3Cpath d='M16 7.5 23.5 21.5h-4.4L16 15.6l-3.1 5.9H8.5L16 7.5Z' fill='%23F8FBFF'/%3E%3C/svg%3E"
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  {FOUC_SCRIPT}
  <title>{_esc(title)}</title>
  <meta name="description" content="{_esc(description)}">
  <link rel="icon" type="image/svg+xml" href="{favicon}">
  <link rel="alternate" type="application/atom+xml" title="AI Engineer Digest Atom Feed" href="{prefix}feed.xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/styles.css">
</head>
<body>
  {_render_header(prefix, repo_url, channel_url, active_page=active_page)}
  <main id="main-content" class="container">
    {main_html}
  </main>
  <footer class="site-footer">
    <div class="container footer-inner">
      <span>Engineering notes from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">@aiDotEngineer</a> talks.</span>
      <span><a href="{prefix}reflections/index.html">Monthly Reflection</a> · <a href="{prefix}how-it-works/index.html">How it works</a> · <a href="{prefix}feed.xml">RSS</a> · <a href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">GitHub</a></span>
    </div>
  </footer>
  <script src="{prefix}assets/app.js" defer></script>
</body>
</html>
"""


def _render_reflection_banner(reflections: list[MonthlyReflectionDocument]) -> str:
    """Render a high-contrast Monthly Reflection spotlight card for the overview page."""
    if not reflections:
        return ""
    latest = reflections[0]
    slide_count = _reflection_slide_count(latest)
    deck_href = f"./reflections/{latest.month_key}/index.html"
    theme_pills = "".join(
        f'<span class="reflection-banner-pill">{_esc(str(g.get("name", "")))}</span>'
        for g in latest.groups[:5]
    )
    return f"""<section class="bento-card bento-card--navy reflection-banner reveal-card" style="--reveal-delay: 180ms;" aria-labelledby="monthly-reflection-banner-title">
  <div class="optical-frame" aria-hidden="true"></div>
  <div class="reflection-banner-copy">
    <span class="reflection-banner-kicker">Monthly Reflection Slide Deck · {_esc(latest.month_label)}</span>
    <h2 id="monthly-reflection-banner-title" class="reflection-banner-title">{_esc(latest.headline)}</h2>
    <p class="reflection-banner-desc">{_esc(latest.subtitle)}</p>
    <div class="reflection-banner-pills">{theme_pills}</div>
  </div>
  <div class="reflection-banner-cta">
    <div class="reflection-banner-stats">
      <div class="reflection-stat-mini">
        <strong>{slide_count:02d}</strong>
        <span>Slides</span>
      </div>
      <div class="reflection-stat-mini">
        <strong>{latest.talk_count:02d}</strong>
        <span>Talks</span>
      </div>
      <div class="reflection-stat-mini">
        <strong>{len(latest.groups):02d}</strong>
        <span>Themes</span>
      </div>
    </div>
    <div class="reflection-banner-actions">
      <a class="btn btn-primary" href="{_esc(deck_href)}">Open {_esc(latest.month_label)} Deck →</a>
    </div>
  </div>
</section>"""


def _render_index_html(
    docs: list[SummaryDocument],
    *,
    repo_url: str,
    channel_url: str,
    reflections: list[MonthlyReflectionDocument] | None = None,
) -> str:
    grouped: dict[tuple[str, str], list[SummaryDocument]] = defaultdict(list)
    tag_counter: Counter[str] = Counter()
    total_points = 0
    for doc in docs:
        grouped[week_bucket(doc.published_date)].append(doc)
        total_points += len(doc.learning_points_preview)
        for tag in doc.tags:
            tag_counter[tag] += 1

    sorted_weeks = sorted(grouped.items(), key=lambda x: x[0][0], reverse=True)
    top_tags = [tag for tag, _ in tag_counter.most_common(12)]
    latest_doc = docs[0] if docs else None
    latest_date = latest_doc.published_date if latest_doc else "Pending"
    latest_href = (
        f"./{latest_doc.date_folder}/{latest_doc.slug}/index.html"
        if latest_doc is not None
        else "#archive"
    )
    talks_metric = f"{len(docs):02d}" if len(docs) < 100 else str(len(docs))
    points_metric = f"{total_points:02d}" if total_points < 100 else str(total_points)
    topic_count = len(tag_counter)
    spark_svg = _render_sparkbar_svg(docs)
    reflection_list = reflections or []
    reflection_banner_html = _render_reflection_banner(reflection_list)
    latest_reflection = reflection_list[0] if reflection_list else None
    hero_secondary_href = (
        f"./reflections/{latest_reflection.month_key}/index.html"
        if latest_reflection is not None
        else "#archive"
    )
    hero_secondary_label = (
        f"{latest_reflection.month_label} Reflection Deck"
        if latest_reflection is not None
        else "Browse all talks"
    )

    if latest_doc is not None:
        spotlight_meta = (
            ", ".join(latest_doc.speakers[:2])
            if latest_doc.speakers
            else f"{latest_doc.reading_time_minutes} min read"
        )
        spotlight_html = f"""<a class="spotlight-chip" href="{_esc(latest_href)}">
      <span class="spotlight-label">{_esc(spotlight_meta)}</span>
      <span class="spotlight-title">{_esc(latest_doc.title)}</span>
    </a>"""
    else:
        spotlight_html = """<div class="spotlight-chip">
      <span class="spotlight-label">@aiDotEngineer</span>
      <span class="spotlight-title">First talk notes arriving soon</span>
    </div>"""

    hero_bento = f"""<section class="hero-bento">
  <div class="bento-card bento-card--ice hero-primary reveal-card" style="--reveal-delay: 0ms;">
    <div class="hero-copy">
      <span class="hero-kicker">AI Engineer · @aiDotEngineer</span>
      <h1>AI Engineering, Distilled.</h1>
      <p class="hero-lead">
        Architectures, agent workflows, benchmarks, and engineering takeaways from
        <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">AI Engineer</a> talks.
      </p>
    </div>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{_esc(latest_href)}">Explore latest talk →</a>
      <a class="btn btn-secondary" href="{_esc(hero_secondary_href)}">{_esc(hero_secondary_label)}</a>
    </div>
    <div class="hero-art-light" aria-hidden="true">
      <img src="./assets/optical-core.webp" alt="" width="1152" height="864" decoding="async">
    </div>
  </div>

  <div class="bento-card bento-card--navy hero-visual reveal-card" style="--reveal-delay: 70ms;">
    <div class="hero-visual-media" aria-hidden="true">
      <img src="./assets/hero-prism.webp" alt="" width="1344" height="756" fetchpriority="high" decoding="async">
    </div>
    <div class="hero-visual-scrim" aria-hidden="true"></div>
    <div class="optical-frame" aria-hidden="true"></div>
    <div class="optical-scan-line" aria-hidden="true"></div>
    <div class="hero-visual-top">
      <span>Latest Talk</span>
      <span>{_esc(latest_date)}</span>
    </div>
    {spotlight_html}
  </div>

  <div class="hero-metrics-pair">
    <div class="bento-card bento-card--ice metric-card reveal-card" style="--reveal-delay: 120ms;">
      <div class="metric-header">
        <span class="metric-label">Talks</span>
        {spark_svg}
      </div>
      <div class="metric-value">{_esc(talks_metric)}</div>
      <div class="metric-foot">{len(sorted_weeks)} weekly {"edition" if len(sorted_weeks) == 1 else "editions"}</div>
    </div>

    <div class="bento-card bento-card--navy metric-card reveal-card" style="--reveal-delay: 160ms;">
      <div class="metric-header">
        <span class="metric-label">Key Insights</span>
      </div>
      <div class="metric-value">{_esc(points_metric)}</div>
      <div class="metric-foot">{topic_count} engineering {"topic" if topic_count == 1 else "topics"}</div>
    </div>
  </div>
</section>"""

    if not docs:
        body = hero_bento + reflection_banner_html + """<section id="archive" class="empty-state">
  <h2>No talk notes published yet</h2>
  <p>Structured engineering notes for recent AI Engineer talks will appear here as soon as the archive is populated. See <a href="./how-it-works/index.html">How It Works</a> for details on how notes are derived.</p>
</section>"""
        return _render_page_shell(
            title="AI Engineer Digest — Talk Notes & Engineering Takeaways",
            description="Structured architectures, workflows, and engineering takeaways from AI Engineer (@aiDotEngineer) talks.",
            prefix="./",
            main_html=body,
            repo_url=repo_url,
            channel_url=channel_url,
            active_page="overview",
        )

    week_options = "\n".join(
        f'<option value="{_esc(wk)}">{_esc(label)} ({len(items)})</option>'
        for (wk, label), items in sorted_weeks
    )
    tag_chips = "\n".join(
        f'<button type="button" class="tag-chip" data-tag="{_esc(tag)}" aria-pressed="false">#{_esc(tag)}</button>'
        for tag in top_tags
    )

    toolbar = f"""<section class="toolbar" id="archive" aria-label="Filter talks">
  <div class="toolbar-controls">
    <div class="search-field">
      <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
      <label class="visually-hidden" for="search-input">Search talks, speakers, or learning points</label>
      <input id="search-input" class="search-input" type="search" placeholder="Search talks, speakers, tools, or learning points…" autocomplete="off">
    </div>
    <label class="visually-hidden" for="week-select">Filter by week</label>
    <select id="week-select" class="week-select">
      <option value="">All weeks ({len(sorted_weeks)})</option>
      {week_options}
    </select>
  </div>
  {f'<div class="tag-bar" role="group" aria-label="Filter by topic">{tag_chips}</div>' if tag_chips else ''}
  <div class="results-meta">
    <span id="results-count" aria-live="polite">{len(docs)} {"talk" if len(docs) == 1 else "talks"}</span>
    <button type="button" id="clear-filters" class="clear-btn" hidden>Clear filters</button>
  </div>
</section>"""

    sections_html: list[str] = []
    for (week_key, week_label), items in sorted_weeks:
        cards_html: list[str] = []
        total_in_week = len(items)
        for idx, item in enumerate(items):
            detail_href = f"./{item.date_folder}/{item.slug}/index.html"
            span_cls, variant_cls = _bento_card_layout(idx, total_in_week)
            delay_ms = min(idx * 55, 240)
            search_blob = " ".join(
                [
                    item.title,
                    " ".join(item.speakers),
                    item.tldr,
                    " ".join(item.learning_points_preview),
                    " ".join(item.concepts_and_tools),
                    " ".join(item.tags),
                    item.published_date,
                ]
            ).lower()

            points_li = "".join(
                f"<li>{_esc(pt)}</li>" for pt in item.learning_points_preview[:3]
            )
            tags_span = "".join(
                f'<span class="mini-tag">#{_esc(t)}</span>' for t in item.tags[:4]
            )
            speakers_html = (
                f'<div class="card-speakers">{_esc(", ".join(item.speakers))}</div>'
                if item.speakers
                else ""
            )
            points_block = f'<ul class="card-points">{points_li}</ul>' if points_li else ""
            frame_overlay = (
                '<div class="optical-frame" aria-hidden="true"></div>'
                if variant_cls == "talk-card--navy"
                else ""
            )

            cards_html.append(
                f"""<article class="talk-card {span_cls} {variant_cls} reveal-card" style="--reveal-delay: {delay_ms}ms;" data-search="{_esc(search_blob)}" data-tags="{_esc(','.join(item.tags))}" data-week="{_esc(week_key)}">
  <div class="talk-card-inner">
    <a class="card-thumb-link" href="{_esc(detail_href)}">
      <img class="card-thumb" src="{_esc(item.thumbnail_url)}" alt="{_esc(item.title)}" width="480" height="270" loading="lazy" decoding="async">
      <div class="card-thumb-scrim" aria-hidden="true"></div>
      {frame_overlay}
      <div class="card-floating-meta">
        <span class="card-badge">{_esc(item.published_date)}</span>
        <span class="card-badge">{item.reading_time_minutes} min</span>
      </div>
    </a>
    <div class="card-content">
      <div class="card-body">
        <div class="card-meta-row">
          <span>{_esc(item.channel)}</span>
          <span>{len(item.learning_points_preview)} insights</span>
        </div>
        <h3 class="card-title"><a href="{_esc(detail_href)}">{_esc(item.title)}</a></h3>
        {speakers_html}
        <p class="card-tldr">{_esc(item.tldr)}</p>
        {points_block}
        <div class="card-tags">{tags_span}</div>
      </div>
      <div class="card-footer">
        <a class="card-read-link" href="{_esc(detail_href)}">Read learning notes →</a>
        <a class="card-yt-link" href="{_esc(item.url)}" target="_blank" rel="noopener noreferrer">YouTube ↗</a>
      </div>
    </div>
  </div>
</article>"""
            )

        sections_html.append(
            f"""<section class="week-section" id="week-{_esc(week_key)}">
  <div class="week-header">
    <h2 class="week-title">{_esc(week_label)}</h2>
    <span class="week-code">{_esc(week_key)} · {len(items)} {"talk" if len(items) == 1 else "talks"}</span>
  </div>
  <div class="bento-grid">
    {"".join(cards_html)}
  </div>
</section>"""
        )

    no_matches = """<section id="no-matches" class="empty-state" hidden>
  <h2>No matching talks</h2>
  <p>Try broadening your search query or clearing the active topic or week filters.</p>
</section>"""

    return _render_page_shell(
        title="AI Engineer Digest — Talk Notes & Engineering Takeaways",
        description="Structured architectures, workflows, and engineering takeaways from AI Engineer (@aiDotEngineer) talks.",
        prefix="./",
        main_html=hero_bento + reflection_banner_html + toolbar + "\n".join(sections_html) + no_matches,
        repo_url=repo_url,
        channel_url=channel_url,
        active_page="overview",
    )


def _render_detail_html(
    doc: SummaryDocument,
    *,
    prev_doc: SummaryDocument | None,
    next_doc: SummaryDocument | None,
    repo_url: str,
    channel_url: str,
) -> str:
    prefix = "../../"
    body_html, toc_items = _render_markdown_with_toc(doc.body_markdown)
    week_key, week_label = week_bucket(doc.published_date)
    raw_md_url = f"{repo_url.rstrip('/')}/blob/main/{doc.relative_path}"

    speakers_meta = (
        f"<span>Speakers: {_esc(', '.join(doc.speakers))}</span>" if doc.speakers else ""
    )
    tags_html = "".join(f'<span class="mini-tag">#{_esc(t)}</span>' for t in doc.tags)

    toc_html = (
        "".join(f'<li><a href="#{_esc(anchor)}">{_esc(label)}</a></li>' for anchor, label in toc_items)
        if toc_items
        else '<li><a href="#top">Top of notes</a></li>'
    )

    tools_html = ""
    if doc.concepts_and_tools:
        tools_chips = "".join(
            f'<span class="mini-tag">{_esc(tool)}</span>' for tool in doc.concepts_and_tools[:12]
        )
        tools_html = f"""<div class="aside-card aside-card--navy">
  <h2>Stack &amp; Concepts</h2>
  <div class="card-tags">{tools_chips}</div>
</div>"""

    pager_items: list[str] = []
    if prev_doc is not None:
        pager_items.append(
            f"""<a class="pager-link" href="{prefix}{_esc(prev_doc.date_folder)}/{_esc(prev_doc.slug)}/index.html">
  <span class="pager-label">← Newer talk ({_esc(prev_doc.published_date)})</span>
  <span class="pager-title">{_esc(prev_doc.title)}</span>
</a>"""
        )
    if next_doc is not None:
        pager_items.append(
            f"""<a class="pager-link" href="{prefix}{_esc(next_doc.date_folder)}/{_esc(next_doc.slug)}/index.html">
  <span class="pager-label">Older talk ({_esc(next_doc.published_date)}) →</span>
  <span class="pager-title">{_esc(next_doc.title)}</span>
</a>"""
        )
    pager_html = f'<nav class="pager" aria-label="Adjacent summaries">{"".join(pager_items)}</nav>' if pager_items else ""

    insights_count = len(doc.learning_points_preview)
    concepts_count = len(doc.concepts_and_tools)

    main_html = f"""<nav class="breadcrumb" aria-label="Breadcrumbs" id="top">
  <ol>
    <li><a href="{prefix}index.html">Overview</a></li>
    <li><a href="{prefix}index.html#week-{_esc(week_key)}">{_esc(week_label)}</a></li>
    <li><a href="#top" aria-current="page">{_esc(doc.published_date)}</a></li>
  </ol>
</nav>

<section class="article-hero-bento">
  <header class="bento-card bento-card--ice article-header-card reveal-card" style="--reveal-delay: 0ms;">
    <div>
      <span class="hero-kicker">{_esc(doc.channel)} · {_esc(doc.published_date)}</span>
      <h1>{_esc(doc.title)}</h1>
    </div>
    <div class="article-meta">
      <span>{doc.reading_time_minutes} min read</span>
      {speakers_meta}
    </div>
    {f'<div class="card-tags">{tags_html}</div>' if tags_html else ''}
    <div class="article-actions">
      <a class="btn btn-primary" href="{_esc(doc.url)}" target="_blank" rel="noopener noreferrer">Watch on YouTube ↗</a>
      <a class="btn btn-secondary" href="{_esc(raw_md_url)}" target="_blank" rel="noopener noreferrer">Source Markdown</a>
    </div>
  </header>

  <div class="bento-card bento-card--navy article-media-card reveal-card" style="--reveal-delay: 70ms;">
    <a class="video-hero" href="{_esc(doc.url)}" target="_blank" rel="noopener noreferrer">
      <img src="{_esc(doc.thumbnail_url)}" alt="{_esc(doc.title)}" width="960" height="540" fetchpriority="high" decoding="async">
      <div class="optical-frame" aria-hidden="true"></div>
      <span class="play-pill">▶ Watch full talk</span>
    </a>
    <div class="media-telemetry">
      <span>{insights_count} key {"insight" if insights_count == 1 else "insights"}</span>
      <span>{concepts_count} {"concept &amp; tool" if concepts_count == 1 else "concepts &amp; tools"}</span>
    </div>
  </div>
</section>

<div class="article-shell">
  <div>
    <article class="prose-card">
      <div class="prose">
        {body_html}
      </div>
    </article>
    {pager_html}
  </div>

  <aside class="article-aside" aria-label="Talk navigation">
    <nav class="aside-card aside-card--ice" aria-label="On this page">
      <h2>On This Page</h2>
      <ul class="toc-list">
        {toc_html}
      </ul>
    </nav>
    {tools_html}
    <div class="aside-card aside-card--ice">
      <h2>At a Glance</h2>
      <div class="aside-metrics">
        <div class="aside-metric-item">
          <span class="aside-metric-val">{insights_count:02d}</span>
          <span class="aside-metric-lbl">Insights</span>
        </div>
        <div class="aside-metric-item">
          <span class="aside-metric-val">{doc.reading_time_minutes:02d}m</span>
          <span class="aside-metric-lbl">Read Time</span>
        </div>
      </div>
    </div>
  </aside>
</div>"""

    return _render_page_shell(
        title=f"{doc.title} — AI Engineer Digest",
        description=doc.tldr or f"Engineering notes and key takeaways for {doc.title}.",
        prefix=prefix,
        main_html=main_html,
        repo_url=repo_url,
        channel_url=channel_url,
    )


def _render_pipeline_diagram_svg() -> str:
    """Render an accessible, theme-consistent inline SVG architecture diagram of the derivation pipeline."""
    return """<svg class="pipeline-svg" viewBox="0 0 1080 444" role="img" aria-labelledby="pipeline-svg-title pipeline-svg-desc" xmlns="http://www.w3.org/2000/svg">
  <title id="pipeline-svg-title">AI Engineer Digest Content Derivation Pipeline</title>
  <desc id="pipeline-svg-desc">Four-stage architecture flowchart: Stage 1 weekly Antigravity cron trigger monitoring the @aiDotEngineer YouTube channel; Stage 2 hybrid discovery combining YouTube Atom RSS with Gemini Google Search fallback and video ID deduplication; Stage 3 three-tier Gemini Interactions API synthesis using gemini-helium (Tier 1 YouTube transcript layer, Tier 2 native YouTube video URI, Tier 3 local caption fallback) producing a validated Pydantic JSON schema; Stage 4 canonical Markdown archival, static site compilation into docs, and GitHub Pages publishing.</desc>
  <defs>
    <linearGradient id="diag-bg" x1="0" y1="0" x2="1080" y2="444" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#061226"/>
      <stop offset="55%" stop-color="#0b1f44"/>
      <stop offset="100%" stop-color="#112f66"/>
    </linearGradient>
    <radialGradient id="diag-glow" cx="85%" cy="15%" r="55%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="diag-accent-node" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1d4ed8"/>
      <stop offset="100%" stop-color="#2563eb"/>
    </linearGradient>
    <marker id="arrow-primary" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#38bdf8"/>
    </marker>
    <marker id="arrow-fallback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="#93c5fd"/>
    </marker>
  </defs>

  <rect width="1080" height="444" rx="16" fill="url(#diag-bg)"/>
  <rect width="1080" height="444" rx="16" fill="url(#diag-glow)"/>

  <!-- Stage Lanes -->
  <g fill="#0e244d" fill-opacity="0.46" stroke="#93c5fd" stroke-opacity="0.16" stroke-width="1">
    <rect x="16" y="14" width="194" height="416" rx="14"/>
    <rect x="244" y="14" width="232" height="416" rx="14"/>
    <rect x="512" y="14" width="282" height="416" rx="14"/>
    <rect x="830" y="14" width="234" height="416" rx="14"/>
  </g>

  <!-- Stage Lane Titles -->
  <g font-family="JetBrains Mono, ui-monospace, monospace" font-size="10.5" font-weight="600" letter-spacing="0.8" fill="#93c5fd">
    <text x="30" y="38">01 · TRIGGER</text>
    <text x="258" y="38">02 · HYBRID DISCOVERY</text>
    <text x="526" y="38">03 · 3-TIER GEMINI SYNTHESIS</text>
    <text x="844" y="38">04 · ARCHIVE &amp; PUBLISH</text>
  </g>

  <!-- Stage 1 Nodes -->
  <g>
    <rect x="28" y="58" width="170" height="96" rx="12" fill="#091a38" stroke="#60a5fa" stroke-opacity="0.42" stroke-width="1.2"/>
    <text x="42" y="80" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">WEEKLY SCHEDULE</text>
    <text x="42" y="103" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">Antigravity Cron</text>
    <text x="42" y="123" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10.5" fill="#bfd7f8">Sun 09:00 SGT</text>
    <text x="42" y="140" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">7-day lookback window</text>

    <rect x="28" y="198" width="170" height="108" rx="12" fill="#091a38" stroke="#93c5fd" stroke-opacity="0.32" stroke-width="1.2"/>
    <text x="42" y="220" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#93c5fd">SOURCE CHANNEL</text>
    <text x="42" y="243" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">@aiDotEngineer</text>
    <text x="42" y="264" font-family="Inter, sans-serif" font-size="11" fill="#bfd7f8">AI Engineer YouTube</text>
    <text x="42" y="282" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">Talks, demos &amp; keynotes</text>

    <rect x="28" y="340" width="170" height="68" rx="11" fill="#07152e" stroke="#93c5fd" stroke-opacity="0.2" stroke-width="1"/>
    <text x="42" y="364" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#93c5fd">AUTH &amp; SECRETS</text>
    <text x="42" y="384" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10.5" fill="#e2eeff">x-goog-api-key</text>
    <text x="42" y="399" font-family="Inter, sans-serif" font-size="10" fill="#9ec0ed">Network secret · never logged</text>
  </g>

  <!-- Stage 2 Nodes -->
  <g>
    <rect x="258" y="58" width="204" height="96" rx="12" fill="#0b2047" stroke="#38bdf8" stroke-opacity="0.68" stroke-width="1.4"/>
    <text x="272" y="80" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">PRIMARY FEED</text>
    <text x="272" y="103" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">YouTube Atom RSS</text>
    <text x="272" y="123" font-family="Inter, sans-serif" font-size="11" fill="#bfd7f8">Authoritative channel feed</text>
    <text x="272" y="140" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">Exact titles &amp; timestamps</text>

    <rect x="258" y="188" width="204" height="94" rx="12" fill="#091a38" stroke="#93c5fd" stroke-opacity="0.52" stroke-width="1.2" stroke-dasharray="5 4"/>
    <text x="272" y="210" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#93c5fd">FALLBACK &amp; OVERFLOW</text>
    <text x="272" y="233" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">Gemini Google Search</text>
    <text x="272" y="253" font-family="Inter, sans-serif" font-size="11" fill="#bfd7f8">Grounded video lookup</text>
    <text x="272" y="270" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">Triggers on RSS error / ≥15</text>

    <rect x="258" y="320" width="204" height="88" rx="12" fill="#091a38" stroke="#60a5fa" stroke-opacity="0.4" stroke-width="1.2"/>
    <text x="272" y="342" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">IDEMPOTENT FILTER</text>
    <text x="272" y="365" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">Deduplicate Queue</text>
    <text x="272" y="385" font-family="Inter, sans-serif" font-size="11" fill="#bfd7f8">Skip archived video_ids</text>
  </g>

  <!-- Stage 3 Nodes -->
  <g>
    <rect x="526" y="58" width="254" height="76" rx="12" fill="#0b2047" stroke="#38bdf8" stroke-opacity="0.72" stroke-width="1.4"/>
    <rect x="538" y="69" width="48" height="17" rx="8.5" fill="#0284c7" fill-opacity="0.35" stroke="#38bdf8" stroke-opacity="0.6"/>
    <text x="562" y="81" text-anchor="middle" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" font-weight="600" fill="#e0f2fe">TIER 1</text>
    <text x="768" y="81" text-anchor="end" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" fill="#7dd3fc">PRIMARY</text>
    <text x="538" y="106" font-family="Manrope, Inter, sans-serif" font-size="13.5" font-weight="700" fill="#f8fbff">YouTube Transcript Layer</text>
    <text x="538" y="123" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#bfd7f8">content_layers: ["transcript"]</text>

    <rect x="526" y="156" width="254" height="74" rx="12" fill="#091a38" stroke="#60a5fa" stroke-opacity="0.52" stroke-width="1.2" stroke-dasharray="5 4"/>
    <rect x="538" y="167" width="48" height="17" rx="8.5" fill="#1d4ed8" fill-opacity="0.32" stroke="#60a5fa" stroke-opacity="0.55"/>
    <text x="562" y="179" text-anchor="middle" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" font-weight="600" fill="#dbeafe">TIER 2</text>
    <text x="768" y="179" text-anchor="end" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" fill="#93c5fd">FALLBACK</text>
    <text x="538" y="203" font-family="Manrope, Inter, sans-serif" font-size="13.5" font-weight="700" fill="#f8fbff">Native YouTube Video URI</text>
    <text x="538" y="220" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#bfd7f8">gemini-youtube-video</text>

    <rect x="526" y="252" width="254" height="74" rx="12" fill="#091a38" stroke="#93c5fd" stroke-opacity="0.46" stroke-width="1.2" stroke-dasharray="5 4"/>
    <rect x="538" y="263" width="48" height="17" rx="8.5" fill="#1e3a8a" fill-opacity="0.38" stroke="#93c5fd" stroke-opacity="0.5"/>
    <text x="562" y="275" text-anchor="middle" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" font-weight="600" fill="#dbeafe">TIER 3</text>
    <text x="768" y="275" text-anchor="end" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9" fill="#93c5fd">FALLBACK</text>
    <text x="538" y="299" font-family="Manrope, Inter, sans-serif" font-size="13.5" font-weight="700" fill="#f8fbff">Local Caption Extraction</text>
    <text x="538" y="316" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#bfd7f8">youtube-transcript-api → text</text>

    <rect x="526" y="348" width="254" height="64" rx="12" fill="url(#diag-accent-node)" stroke="#93c5fd" stroke-opacity="0.55" stroke-width="1.2"/>
    <text x="540" y="373" font-family="Manrope, Inter, sans-serif" font-size="13.5" font-weight="700" fill="#ffffff">Structured JSON Schema</text>
    <text x="540" y="393" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#e0f2fe">gemini-helium · VideoSummary</text>
  </g>

  <!-- Stage 4 Nodes -->
  <g>
    <rect x="844" y="58" width="206" height="96" rx="12" fill="#091a38" stroke="#60a5fa" stroke-opacity="0.45" stroke-width="1.2"/>
    <text x="858" y="80" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">CANONICAL ARCHIVE</text>
    <text x="858" y="103" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">Markdown &amp; YAML</text>
    <text x="858" y="123" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#bfd7f8">/&lt;date&gt;/&lt;slug&gt;.md</text>
    <text x="858" y="140" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">Updates root INDEX.md</text>

    <rect x="844" y="188" width="206" height="94" rx="12" fill="#091a38" stroke="#60a5fa" stroke-opacity="0.45" stroke-width="1.2"/>
    <text x="858" y="210" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">STATIC COMPILER</text>
    <text x="858" y="233" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">site_builder.py</text>
    <text x="858" y="253" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10" fill="#bfd7f8">HTML · feed.xml · JSON</text>
    <text x="858" y="270" font-family="Inter, sans-serif" font-size="10.5" fill="#9ec0ed">Compiles directly to docs/</text>

    <rect x="844" y="320" width="206" height="88" rx="12" fill="#0b2047" stroke="#38bdf8" stroke-opacity="0.72" stroke-width="1.4"/>
    <text x="858" y="342" font-family="JetBrains Mono, ui-monospace, monospace" font-size="9.5" fill="#7dd3fc">LIVE SITE</text>
    <text x="858" y="365" font-family="Manrope, Inter, sans-serif" font-size="14" font-weight="700" fill="#f8fbff">GitHub Pages</text>
    <text x="858" y="385" font-family="JetBrains Mono, ui-monospace, monospace" font-size="10.5" fill="#e0f2fe">main → / · dev → /dev/</text>
  </g>

  <!-- Primary Flow Connectors -->
  <g fill="none" stroke="#38bdf8" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">
    <path d="M 113 154 V 192" marker-end="url(#arrow-primary)"/>
    <path d="M 198 252 H 222 Q 227 252 227 247 V 111 Q 227 106 232 106 H 252" marker-end="url(#arrow-primary)"/>
    <path d="M 360 282 V 314" marker-end="url(#arrow-primary)"/>
    <path d="M 462 364 H 489 Q 494 364 494 359 V 101 Q 494 96 499 96 H 520" marker-end="url(#arrow-primary)"/>
    <path d="M 653 326 V 342" marker-end="url(#arrow-primary)"/>
    <path d="M 780 380 H 807 Q 812 380 812 375 V 111 Q 812 106 817 106 H 838" marker-end="url(#arrow-primary)"/>
    <path d="M 947 154 V 182" marker-end="url(#arrow-primary)"/>
    <path d="M 947 282 V 314" marker-end="url(#arrow-primary)"/>
  </g>

  <!-- Fallback / Secondary Connectors -->
  <g fill="none" stroke="#93c5fd" stroke-width="1.4" stroke-dasharray="4 3.5" stroke-linecap="round">
    <path d="M 227 235 H 252" marker-end="url(#arrow-fallback)"/>
    <path d="M 360 154 V 182" marker-end="url(#arrow-fallback)"/>
    <path d="M 653 134 V 150" marker-end="url(#arrow-fallback)"/>
    <path d="M 653 230 V 246" marker-end="url(#arrow-fallback)"/>
  </g>
</svg>"""


def _render_how_it_works_html(
    docs: list[SummaryDocument],
    *,
    repo_url: str,
    channel_url: str,
    generated_at: str,
) -> str:
    prefix = "../"
    model_counts: Counter[str] = Counter()
    method_counts: Counter[str] = Counter()
    for doc in docs:
        model_counts[doc.model or "gemini-helium"] += 1
        method_counts[doc.method or "gemini-youtube-transcript"] += 1

    primary_model = model_counts.most_common(1)[0][0] if model_counts else "gemini-helium"
    methods_summary = (
        ", ".join(f"{count}× {method}" for method, count in method_counts.most_common())
        if method_counts
        else "Pending first run"
    )

    if docs:
        rows_html: list[str] = []
        for doc in docs:
            detail_href = f"{prefix}{doc.date_folder}/{doc.slug}/index.html"
            raw_md_url = f"{repo_url.rstrip('/')}/blob/main/{doc.relative_path}"
            summarized_short = doc.summarized_at[:19].replace("T", " ") + " UTC" if doc.summarized_at else "—"
            rows_html.append(
                f"""<tr>
  <td class="mono-cell">{_esc(doc.published_date)}</td>
  <td><a href="{_esc(detail_href)}">{_esc(doc.title)}</a></td>
  <td class="mono-cell">{_esc(doc.model or "gemini-helium")}</td>
  <td class="mono-cell">{_esc(doc.method or "transcript")}</td>
  <td class="mono-cell">{_esc(summarized_short)}</td>
  <td class="mono-cell"><a href="{_esc(raw_md_url)}" target="_blank" rel="noopener noreferrer">.md ↗</a></td>
</tr>"""
            )
        provenance_table_html = f"""<div class="provenance-table-wrap">
  <table>
    <caption>Extraction model, pipeline tier, and synthesis timestamp recorded in each talk's YAML frontmatter.</caption>
    <thead>
      <tr>
        <th scope="col">Published</th>
        <th scope="col">Talk</th>
        <th scope="col">Model</th>
        <th scope="col">Pipeline Tier</th>
        <th scope="col">Synthesized</th>
        <th scope="col">Source</th>
      </tr>
    </thead>
    <tbody>
      {"".join(rows_html)}
    </tbody>
  </table>
</div>"""
    else:
        provenance_table_html = (
            "<p>No talk summaries have been archived yet. Enable the weekly Antigravity automation "
            "(Sundays 09:00 SGT) with <code>GEMINI_API_KEY</code> to populate the archive.</p>"
        )

    diagram_svg = _render_pipeline_diagram_svg()

    main_html = f"""<nav class="breadcrumb" aria-label="Breadcrumbs" id="top">
  <ol>
    <li><a href="{prefix}index.html">Overview</a></li>
    <li><a href="#top" aria-current="page">How It Works</a></li>
  </ol>
</nav>

<section class="pipeline-hero-bento">
  <header class="bento-card bento-card--ice pipeline-intro-card reveal-card" style="--reveal-delay: 0ms;">
    <div>
      <span class="hero-kicker">Architecture &amp; Provenance</span>
      <h1>How the Digest Is Derived.</h1>
      <p class="hero-lead">
        New talks from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">AI Engineer</a>
        are discovered and synthesized every week with the Gemini Interactions API into structured architectures,
        workflows, and engineering takeaways—keeping the main page strictly focused on the talks themselves.
      </p>
    </div>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{prefix}index.html">← Back to talk notes</a>
      <a class="btn btn-secondary" href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">Inspect source on GitHub ↗</a>
    </div>
  </header>

  <aside class="bento-card bento-card--navy pipeline-specs-card reveal-card" style="--reveal-delay: 70ms;" aria-label="Pipeline specifications">
    <span class="specs-heading">Pipeline Specifications</span>
    <dl class="spec-list">
      <div class="spec-row">
        <dt>Orchestrator</dt>
        <dd>Google Antigravity</dd>
      </div>
      <div class="spec-row">
        <dt>Schedule</dt>
        <dd>Sun 09:00 SGT (Weekly)</dd>
      </div>
      <div class="spec-row">
        <dt>Synthesis</dt>
        <dd>Gemini Interactions · 3-Tier</dd>
      </div>
      <div class="spec-row">
        <dt>Default Model</dt>
        <dd>{_esc(primary_model)}</dd>
      </div>
      <div class="spec-row">
        <dt>Last Build</dt>
        <dd>{_esc(generated_at)} UTC</dd>
      </div>
    </dl>
  </aside>
</section>

<section class="diagram-section">
  <div class="bento-card bento-card--navy diagram-card reveal-card" style="--reveal-delay: 110ms;">
    <div class="diagram-header">
      <div>
        <span class="diagram-kicker">Visual Architecture</span>
        <h2>From YouTube Talk to Structured Notes</h2>
      </div>
      <div class="diagram-legend" aria-hidden="true">
        <span class="legend-item"><span class="legend-swatch"></span>Primary flow</span>
        <span class="legend-item"><span class="legend-swatch legend-swatch--dashed"></span>Resilient fallback</span>
      </div>
    </div>
    <figure class="diagram-figure">
      <div class="diagram-scroll">
        {diagram_svg}
      </div>
      <figcaption class="diagram-caption">
        End-to-end weekly derivation pipeline: Antigravity runs hybrid RSS + Google Search discovery, routes each unseen
        <code>@aiDotEngineer</code> video through a 3-tier Gemini Interactions synthesis waterfall validated by a Pydantic JSON schema,
        archives canonical Markdown files, and compiles static HTML, Atom RSS, and JSON artifacts directly into <code>docs/</code>.
      </figcaption>
    </figure>
  </div>
</section>

<section class="stages-section">
  <div class="section-intro">
    <h2>Pipeline Stages</h2>
    <span class="week-code">4 deterministic phases</span>
  </div>
  <div class="bento-grid">
    <article class="bento-card bento-card--ice stage-card bento-span-6 reveal-card" style="--reveal-delay: 0ms;">
      <span class="stage-num">Stage 01 · Hybrid Discovery</span>
      <h3>YouTube Atom RSS + Search Grounding</h3>
      <p>
        Every Sunday at 09:00 SGT (<code>CRON_TZ=Asia/Singapore</code>), the pipeline checks the trailing 7-day window
        for new <code>@aiDotEngineer</code> uploads.
      </p>
      <ul class="stage-list">
        <li>Reads YouTube&rsquo;s authoritative Atom RSS feed first for exact titles, video IDs, and UTC publish timestamps.</li>
        <li>Automatically invokes Gemini Google Search grounding if RSS fails or hits the 15-item cap during conference drops.</li>
        <li>Deduplicates against existing <code>video_id</code> frontmatter across <code>/&lt;YYYY-MM-DD&gt;/*.md</code> so runs remain idempotent.</li>
      </ul>
    </article>

    <article class="bento-card bento-card--navy stage-card bento-span-6 reveal-card" style="--reveal-delay: 60ms;">
      <span class="stage-num">Stage 02 · Resilient Synthesis</span>
      <h3>3-Tier Gemini Interactions Waterfall</h3>
      <p>
        Each unseen talk is analyzed with exponential-backoff retries through <code>gemini-helium</code> using strict
        structured JSON output enforcement.
      </p>
      <ol class="tier-ladder">
        <li class="tier-step">
          <div class="tier-step-head"><strong>Tier 1 · YouTube Transcript Layer</strong><span>gemini-youtube-transcript</span></div>
          <span class="tier-step-desc">Passes the YouTube URI natively with <code>content_layers: ["transcript"]</code> for fast, high-fidelity extraction.</span>
        </li>
        <li class="tier-step">
          <div class="tier-step-head"><strong>Tier 2 · Native Video Understanding</strong><span>gemini-youtube-video</span></div>
          <span class="tier-step-desc">Falls back to full native YouTube URI video ingestion if the transcript layer is unavailable.</span>
        </li>
        <li class="tier-step">
          <div class="tier-step-head"><strong>Tier 3 · Local Caption Fallback</strong><span>transcript-text-fallback</span></div>
          <span class="tier-step-desc">Fetches captions locally via <code>youtube-transcript-api</code> and synthesizes directly from text.</span>
        </li>
      </ol>
    </article>

    <article class="bento-card bento-card--ice stage-card bento-span-6 reveal-card" style="--reveal-delay: 110ms;">
      <span class="stage-num">Stage 03 · Canonical Markdown</span>
      <h3>Schema-Validated Archive</h3>
      <p>
        Gemini outputs are validated against a Pydantic <code>VideoSummary</code> contract before anything is written to Git.
      </p>
      <ul class="stage-list">
        <li>Extracts speakers, TL;DR thesis, 5&ndash;8 timestamped learning points, stack &amp; tools, highlight table, and actionable takeaways.</li>
        <li>Persists human-readable Markdown with YAML frontmatter at <code>/&lt;YYYY-MM-DD&gt;/&lt;video-slug&gt;.md</code>.</li>
        <li>Regenerates the root <code>INDEX.md</code> weekly lookup table alongside every commit.</li>
      </ul>
    </article>

    <article class="bento-card bento-card--ice stage-card bento-span-6 reveal-card" style="--reveal-delay: 150ms;">
      <span class="stage-num">Stage 04 · Static Publishing</span>
      <h3>Zero-Dependency Site Compiler</h3>
      <p>
        <code>site_builder.py</code> compiles the Markdown archive into static pages with zero runtime frameworks or trackers.
      </p>
      <ul class="stage-list">
        <li>Generates the main overview, per-talk note pages, raw <code>.md</code> copies, Atom <code>feed.xml</code>, and <code>summaries.json</code>.</li>
        <li>Publishes <code>main</code> directly from <code>/docs</code> at the root URL and previews <code>dev</code> automatically at <code>/dev/</code>.</li>
        <li>Verified with <code>pytest -q</code> before every push and pull request.</li>
      </ul>
    </article>
  </div>
</section>

<section aria-labelledby="provenance-heading">
  <div class="bento-card bento-card--ice provenance-card reveal-card" style="--reveal-delay: 160ms;">
    <div class="section-intro" style="margin-block-end: 0;">
      <h2 id="provenance-heading">Archive Provenance &amp; Build Telemetry</h2>
      <span class="week-code">Built {_esc(generated_at)} UTC</span>
    </div>
    <div class="provenance-stats">
      <span class="stat-pill"><span>Archived Talks</span><strong>{len(docs)}</strong></span>
      <span class="stat-pill"><span>Primary Model</span><strong>{_esc(primary_model)}</strong></span>
      <span class="stat-pill"><span>Extraction Tiers</span><strong>{_esc(methods_summary)}</strong></span>
    </div>
    {provenance_table_html}
    <div class="provenance-links">
      <span>Machine-readable artifacts compiled alongside HTML pages:</span>
      <div class="provenance-link-group">
        <a href="{prefix}summaries.json">summaries.json</a>
        <a href="{prefix}feed.xml">feed.xml (Atom)</a>
        <a href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">Markdown Archive &amp; Source ↗</a>
      </div>
    </div>
  </div>
</section>"""

    return _render_page_shell(
        title="How It Works — AI Engineer Digest",
        description="Visual architecture diagram and provenance metadata showing how AI Engineer Digest derives structured notes from @aiDotEngineer talks.",
        prefix=prefix,
        main_html=main_html,
        repo_url=repo_url,
        channel_url=channel_url,
        active_page="how-it-works",
    )


def _render_atom_feed(
    docs: list[SummaryDocument],
    *,
    site_url: str,
    generated_iso: str,
) -> str:
    base = site_url.rstrip("/")
    entries: list[str] = []
    for doc in docs[:40]:
        entry_url = f"{base}/{doc.date_folder}/{doc.slug}/"
        updated = doc.summarized_at or doc.published_at or generated_iso
        entries.append(
            f"""  <entry>
    <title>{_esc(doc.title)}</title>
    <id>{_esc(entry_url)}</id>
    <link href="{_esc(entry_url)}" rel="alternate" type="text/html"/>
    <link href="{_esc(doc.url)}" rel="related" type="text/html"/>
    <published>{_esc(doc.published_at)}</published>
    <updated>{_esc(updated)}</updated>
    <summary>{_esc(doc.tldr)}</summary>
  </entry>"""
        )

    return f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>AI Engineer Digest — Talk Notes &amp; Takeaways</title>
  <subtitle>Structured engineering notes and key takeaways from @aiDotEngineer talks.</subtitle>
  <id>{_esc(base)}/feed.xml</id>
  <link href="{_esc(base)}/feed.xml" rel="self"/>
  <link href="{_esc(base)}/"/>
  <updated>{_esc(generated_iso)}</updated>
{chr(10).join(entries)}
</feed>
"""


def _render_reflection_empty_html(
    *,
    prefix: str,
    repo_url: str,
    channel_url: str,
) -> str:
    main_html = f"""<nav class="breadcrumb" aria-label="Breadcrumbs" id="top">
  <ol>
    <li><a href="{prefix}index.html">Overview</a></li>
    <li><a href="#top" aria-current="page">Monthly Reflection</a></li>
  </ol>
</nav>

<section class="empty-state">
  <h1>Monthly Reflections</h1>
  <p>No monthly reflection slide decks have been generated yet. Run <code>ai-engineer-summarizer reflect --month YYYY-MM</code> to synthesize the month&rsquo;s talks into an interactive slide deck.</p>
</section>"""
    return _render_page_shell(
        title="Monthly Reflection — AI Engineer Digest",
        description="Slide-based monthly engineering reflections grouping key learnings across @aiDotEngineer talks.",
        prefix=prefix,
        main_html=main_html,
        repo_url=repo_url,
        channel_url=channel_url,
        active_page="reflections",
    )


def _render_reflection_deck_html(
    reflection: MonthlyReflectionDocument,
    all_reflections: list[MonthlyReflectionDocument],
    *,
    prefix: str,
    month_link_prefix: str,
    repo_url: str,
    channel_url: str,
) -> str:
    """Render a PowerPoint-like widescreen slide deck for a monthly reflection."""
    raw_md_url = f"{repo_url.rstrip('/')}/blob/main/{reflection.relative_path}"
    slides_meta: list[dict[str, str]] = []
    slides_html: list[str] = []

    total_slides = _reflection_slide_count(reflection)
    groups = reflection.groups
    max_group_talks = max((len(g.get("talks") or []) for g in groups), default=1)

    def _add_slide(
        *,
        idx: int,
        variant: str,
        kicker: str,
        short_title: str,
        sorter_sub: str,
        body_html: str,
        foot_right: str,
        extra_backdrop: str = "",
    ) -> None:
        num = idx + 1
        slides_meta.append(
            {
                "num": f"{num:02d}",
                "variant": variant,
                "kicker": kicker,
                "title": short_title,
                "sub": sorter_sub,
            }
        )
        slides_html.append(
            f"""<article class="slide slide--{variant}" id="slide-{num}" role="group" aria-roledescription="slide" aria-label="{num} of {total_slides}" data-slide-index="{idx}" data-slide-title="{_esc(short_title)}" data-marker-name="Go to slide {num}: {_esc(short_title)}">
  {extra_backdrop}
  <div class="slide-head">
    <span class="slide-kicker">{_esc(kicker)}</span>
    <span class="slide-counter">{num:02d} / {total_slides:02d}</span>
  </div>
  <div class="slide-body">
    {body_html}
  </div>
  <div class="slide-foot">
    <span>AI Engineer Digest · {_esc(reflection.month_label)}</span>
    <span>{_esc(foot_right)}</span>
  </div>
</article>"""
        )

    # Slide 1: Cover Slide (Midnight Navy)
    kpi_products = reflection.product_count or len(
        [t for g in groups if "product" in str(g.get("id", "")) for t in (g.get("talks") or [])]
    )
    cover_backdrop = f"""<div class="slide-cover-media" aria-hidden="true">
    <img src="{prefix}assets/hero-prism.webp" alt="" width="1344" height="756" fetchpriority="high" decoding="async">
  </div>
  <div class="optical-frame" aria-hidden="true"></div>"""
    cover_body = f"""<div style="display: grid; gap: 1rem;">
      <h1 class="slide-title slide-title--cover">{_esc(reflection.headline)}</h1>
      <p class="slide-lead">{_esc(reflection.subtitle)}</p>
    </div>
    <div class="cover-kpi-grid">
      <div class="cover-kpi">
        <span class="cover-kpi-val">{reflection.talk_count:02d}</span>
        <span class="cover-kpi-lbl">Talks Reviewed</span>
      </div>
      <div class="cover-kpi">
        <span class="cover-kpi-val">{len(groups):02d}</span>
        <span class="cover-kpi-lbl">Theme Clusters</span>
      </div>
      <div class="cover-kpi">
        <span class="cover-kpi-val">{reflection.insight_count or reflection.talk_count * 4}</span>
        <span class="cover-kpi-lbl">Key Insights</span>
      </div>
      <div class="cover-kpi">
        <span class="cover-kpi-val">{kpi_products:02d}</span>
        <span class="cover-kpi-lbl">Products Spotlighted</span>
      </div>
    </div>"""
    _add_slide(
        idx=0,
        variant="navy",
        kicker=f"Monthly Reflection · {reflection.month_label}",
        short_title=f"{reflection.month_label} Cover",
        sorter_sub=f"{reflection.talk_count} talks · {len(groups)} theme clusters",
        body_html=cover_body,
        foot_right="Use ← / → keys or swipe to advance",
        extra_backdrop=cover_backdrop,
    )

    # Slide 2: Executive Map & Theme Distribution (Ice)
    shifts_html = "".join(
        f"""<li class="shift-card">
          <span class="shift-num">{i:02d}</span>
          <div>
            <h3>{_esc(s.get("title", ""))}</h3>
            <p>{_esc(s.get("detail", ""))}</p>
          </div>
        </li>"""
        for i, s in enumerate(reflection.macro_shifts, start=1)
    )
    bars_html_parts: list[str] = []
    for g_idx, group in enumerate(groups):
        g_talks = group.get("talks") or []
        g_count = len(g_talks)
        pct = max(14, round((g_count / max_group_talks) * 100))
        target_slide_idx = 2 + g_idx * 2
        bars_html_parts.append(
            f"""<li>
          <button type="button" class="theme-bar-btn" data-jump-slide="{target_slide_idx}">
            <span class="theme-bar-top">
              <span class="theme-bar-name">{_esc(str(group.get("name", "")))}</span>
              <span class="theme-bar-meta">{g_count} {"talk" if g_count == 1 else "talks"} → Slide {target_slide_idx + 1:02d}</span>
            </span>
            <span class="theme-bar-track" aria-hidden="true">
              <span class="theme-bar-fill" style="display: block; inline-size: {pct}%;"></span>
            </span>
          </button>
        </li>"""
        )

    exec_body = f"""<div>
      <h2 class="slide-title">Macro Shifts &amp; Theme Classification</h2>
      <p class="slide-lead">Every talk from {_esc(reflection.month_label)} grouped into {len(groups)} engineering tracks—select any cluster to jump directly to its slides.</p>
    </div>
    <div class="slide-split">
      <ol class="shift-list">
        {shifts_html}
      </ol>
      <div class="theme-chart-panel">
        <div class="theme-chart-heading">
          <span>Talks by Category</span>
          <span>{reflection.talk_count} Total</span>
        </div>
        <ul class="theme-bars">
          {"".join(bars_html_parts)}
        </ul>
      </div>
    </div>"""
    _add_slide(
        idx=1,
        variant="ice",
        kicker="Executive Synthesis · Agenda",
        short_title="Macro Shifts & Theme Map",
        sorter_sub=f"{len(reflection.macro_shifts)} macro shifts & category distribution",
        body_html=exec_body,
        foot_right="Click any theme bar to jump to its section",
    )

    # Slides 3..(2 + 2*len(groups)): Alternating Category Synthesis (Navy) + Category Talk Learnings (Ice)
    slide_cursor = 2
    for g_idx, group in enumerate(groups, start=1):
        g_name = str(group.get("name", "Theme"))
        g_tagline = str(group.get("tagline", ""))
        g_takeaways = [str(t) for t in (group.get("key_takeaways") or [])]
        g_metrics = [m for m in (group.get("metrics") or []) if isinstance(m, dict)]
        g_spotlights = [str(s) for s in (group.get("spotlight_items") or [])]
        g_talks = [t for t in (group.get("talks") or []) if isinstance(t, dict)]

        # Synthesis slide (Navy)
        takeaways_li = "".join(
            f"""<li class="takeaway-item">
          <span class="takeaway-idx">{i:02d}</span>
          <span class="takeaway-text">{_esc(pt)}</span>
        </li>"""
            for i, pt in enumerate(g_takeaways, start=1)
        )
        metrics_html = "".join(
            f"""<div class="synth-metric-card">
          <span class="synth-metric-val">{_esc(str(m.get("value", "")))}</span>
          <span class="synth-metric-lbl">{_esc(str(m.get("label", "")))}</span>
          {f'<span class="synth-metric-src">{_esc(str(m.get("source", "")))}</span>' if m.get("source") else ''}
        </div>"""
            for m in g_metrics[:3]
        )
        spotlight_html = ""
        if g_spotlights:
            pills = "".join(f'<span class="spotlight-pill">{_esc(s)}</span>' for s in g_spotlights[:8])
            spotlight_label = "Launched &amp; Demoed" if "product" in str(group.get("id", "")) else "Key Tools &amp; Patterns"
            spotlight_html = f"""<div class="spotlight-box">
          <span class="spotlight-box-title">{spotlight_label}</span>
          <div class="spotlight-pills">{pills}</div>
        </div>"""

        synth_body = f"""<div>
      <h2 class="slide-title">{_esc(g_name)}</h2>
      <p class="slide-lead">{_esc(g_tagline)}</p>
    </div>
    <div class="slide-split--weighted">
      <ol class="takeaway-list">
        {takeaways_li}
      </ol>
      <div class="synth-aside">
        {f'<div class="synth-metrics">{metrics_html}</div>' if metrics_html else ''}
        {spotlight_html}
      </div>
    </div>"""
        _add_slide(
            idx=slide_cursor,
            variant="navy",
            kicker=f"Theme {g_idx:02d} of {len(groups):02d} · Synthesis",
            short_title=f"{g_name} — Key Patterns",
            sorter_sub=f"Core takeaways & proof points ({len(g_talks)} talks)",
            body_html=synth_body,
            foot_right=f"Next slide: {len(g_talks)} talk learnings in {g_name}",
            extra_backdrop='<div class="optical-frame" aria-hidden="true"></div>',
        )
        slide_cursor += 1

        # Talk Learnings Grid slide (Ice)
        cols_cls = "slide-talk-grid--cols-2" if len(g_talks) in (2, 4) else "slide-talk-grid--cols-3"
        talk_cards: list[str] = []
        for talk in g_talks:
            t_title = str(talk.get("title", ""))
            t_date = str(talk.get("published_date", ""))
            t_speakers = str(talk.get("speakers", ""))
            t_learning = str(talk.get("key_learning", ""))
            t_tag = str(talk.get("highlight_tag", ""))
            t_page = str(talk.get("page_path", ""))
            t_href = f"{prefix}{t_page}" if t_page else ""

            title_inner = (
                f'<a href="{_esc(t_href)}">{_esc(t_title)}</a>' if t_href else _esc(t_title)
            )
            read_link = (
                f'<a class="slide-talk-link" href="{_esc(t_href)}">Full talk notes →</a>'
                if t_href
                else ""
            )
            tag_html = f'<span class="slide-talk-tag">{_esc(t_tag)}</span>' if t_tag else "<span></span>"

            talk_cards.append(
                f"""<div class="slide-talk-card">
          <div class="slide-talk-top">
            {tag_html}
            <span class="slide-talk-date">{_esc(t_date)}</span>
          </div>
          <h3 class="slide-talk-title">{title_inner}</h3>
          {f'<div class="slide-talk-speaker">{_esc(t_speakers)}</div>' if t_speakers else ''}
          <p class="slide-talk-learning">{_esc(t_learning)}</p>
          {read_link}
        </div>"""
            )

        talks_body = f"""<div>
      <h2 class="slide-title">{_esc(g_name)}: Talk-by-Talk Learnings</h2>
    </div>
    <div class="slide-talk-grid {cols_cls}">
      {"".join(talk_cards)}
    </div>"""
        _add_slide(
            idx=slide_cursor,
            variant="ice",
            kicker=f"Theme {g_idx:02d} of {len(groups):02d} · {len(g_talks)} {'Talk' if len(g_talks) == 1 else 'Talks'}",
            short_title=f"{g_name} — Talk Learnings",
            sorter_sub=f"{len(g_talks)} classified talks with direct links",
            body_html=talks_body,
            foot_right="Click any talk title to open its full engineering notes",
        )
        slide_cursor += 1

    # Final Slide: Engineering Playbook (Navy)
    if reflection.playbook:
        playbook_cards = "".join(
            f"""<div class="playbook-card">
          <div class="playbook-head">
            <span class="playbook-num">ACTION {i:02d}</span>
            <span>{_esc(a.get("category", ""))}</span>
          </div>
          <h3>{_esc(a.get("title", ""))}</h3>
          <p>{_esc(a.get("detail", ""))}</p>
        </div>"""
            for i, a in enumerate(reflection.playbook, start=1)
        )
        playbook_body = f"""<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 1rem;">
      <div>
        <h2 class="slide-title">Engineering Playbook: What to Adopt Next</h2>
        <p class="slide-lead">Six concrete practices distilled from {_esc(reflection.month_label)}&rsquo;s {reflection.talk_count} AI Engineer talks.</p>
      </div>
      <a class="btn btn-primary" href="{prefix}index.html#archive">Explore all {reflection.talk_count} talks →</a>
    </div>
    <div class="playbook-grid">
      {playbook_cards}
    </div>"""
        _add_slide(
            idx=slide_cursor,
            variant="navy",
            kicker=f"Actionable Playbook · {reflection.month_label}",
            short_title="Engineering Playbook",
            sorter_sub=f"{len(reflection.playbook)} concrete practices to adopt",
            body_html=playbook_body,
            foot_right=f"End of {reflection.month_label} Deck",
            extra_backdrop='<div class="optical-frame" aria-hidden="true"></div>',
        )

    # Slide Sorter Grid (PowerPoint Slide Overview)
    sorter_cards_html = "".join(
        f"""<button type="button" class="sorter-card sorter-card--{m['variant']}" data-sorter-idx="{i}">
      <span class="sorter-card-top">
        <span>Slide {m['num']}</span>
        <span>{_esc(m['kicker'].split('·')[0].strip())}</span>
      </span>
      <span class="sorter-card-title">{_esc(m['title'])}</span>
      <span class="sorter-card-sub">{_esc(m['sub'])}</span>
    </button>"""
        for i, m in enumerate(slides_meta)
    )

    month_switcher_html = ""
    if len(all_reflections) > 1:
        month_opts = "\n".join(
            f'<option value="{_esc(month_link_prefix)}{_esc(r.month_key)}/index.html"'
            f'{" selected" if r.month_key == reflection.month_key else ""}>'
            f'{_esc(r.month_label)} ({r.talk_count} talks)</option>'
            for r in all_reflections
        )
        month_switcher_html = f"""<label class="visually-hidden" for="deck-month-select">Choose reflection month</label>
    <select id="deck-month-select" class="deck-month-select">{month_opts}</select>"""

    main_html = f"""<div class="deck-topbar">
  <div class="deck-topbar-left">
    <nav class="breadcrumb" aria-label="Breadcrumbs" id="top">
      <ol>
        <li><a href="{prefix}index.html">Overview</a></li>
        <li><a href="{prefix}reflections/index.html">Monthly Reflection</a></li>
        <li><a href="#top" aria-current="page">{_esc(reflection.month_label)}</a></li>
      </ol>
    </nav>
    {month_switcher_html}
  </div>
  <div class="deck-topbar-actions">
    <button type="button" id="deck-sorter-toggle" class="deck-tool-btn" aria-pressed="false">
      <span>Slide Grid</span>
      <kbd>G</kbd>
    </button>
    <button type="button" id="deck-fullscreen-btn" class="deck-tool-btn" aria-pressed="false">
      <span class="fs-label">Present</span>
      <kbd>F</kbd>
    </button>
    <a class="deck-tool-btn" href="{_esc(raw_md_url)}" target="_blank" rel="noopener noreferrer">Source .md ↗</a>
  </div>
</div>

<section id="reflection-deck" class="deck-shell" aria-roledescription="carousel" aria-label="{_esc(reflection.month_label)} Monthly Reflection Slide Deck">
  <div id="deck-stage-wrap" class="deck-stage-wrap">
    <div id="deck-track" class="deck-track" tabindex="0" role="group" aria-label="Slides">
      {"".join(slides_html)}
    </div>
  </div>

  <div id="deck-sorter" class="deck-sorter" aria-label="Slide overview grid" hidden>
    {sorter_cards_html}
  </div>

  <p id="deck-status" class="visually-hidden" role="status" aria-live="polite"></p>

  <div id="deck-dock" class="deck-dock">
    <button type="button" class="deck-nav-btn" data-deck-action="prev" aria-label="Previous slide" disabled>
      <span aria-hidden="true">←</span>
      <span class="deck-nav-label">Previous</span>
    </button>
    <div class="deck-dock-center">
      <div class="deck-dock-status">
        <span id="deck-dock-counter" class="deck-dock-counter">01 / {total_slides:02d}</span>
        <span id="deck-dock-title" class="deck-dock-title">{_esc(slides_meta[0]["title"])}</span>
      </div>
      <nav class="deck-markers" aria-label="Choose a slide"></nav>
    </div>
    <button type="button" class="deck-nav-btn" data-deck-action="next" aria-label="Next slide">
      <span class="deck-nav-label">Next</span>
      <span aria-hidden="true">→</span>
    </button>
  </div>
</section>"""

    return _render_page_shell(
        title=f"{reflection.month_label} Reflection — {reflection.headline} | AI Engineer Digest",
        description=reflection.subtitle or f"Monthly slide deck summarizing {reflection.month_label} @aiDotEngineer talks.",
        prefix=prefix,
        main_html=main_html,
        repo_url=repo_url,
        channel_url=channel_url,
        active_page="reflections",
    )


def build_site(
    repo_root: Path,
    output_dir: Path,
    *,
    repo_url: str = DEFAULT_REPO_URL,
    site_url: str = "https://eitri-edd.github.io/ai-engineer",
    channel_url: str = DEFAULT_CHANNEL_URL,
    update_index_md: bool = True,
) -> list[SummaryDocument]:
    """Compile all /<date>/<video>.md files and monthly reflections into a static GitHub Pages bundle."""
    docs = load_all_summaries(repo_root)
    reflections = load_all_reflections(repo_root, docs=docs)
    if update_index_md:
        write_overview_index_md(repo_root, docs)

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    assets_dir = output_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "styles.css").write_text(STYLES_CSS, encoding="utf-8")
    (assets_dir / "app.js").write_text(APP_JS, encoding="utf-8")
    if STATIC_ASSETS_DIR.exists():
        for asset_file in STATIC_ASSETS_DIR.iterdir():
            if asset_file.is_file():
                shutil.copy2(asset_file, assets_dir / asset_file.name)
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    now_utc = datetime.now(timezone.utc)
    generated_at = now_utc.strftime("%Y-%m-%d %H:%M")
    generated_iso = now_utc.isoformat()

    # Main overview page (strictly derived AI Engineer talk content)
    index_html = _render_index_html(
        docs,
        repo_url=repo_url,
        channel_url=channel_url,
        reflections=reflections,
    )
    (output_dir / "index.html").write_text(index_html, encoding="utf-8")

    # Monthly Reflection slide decks (docs/reflections/index.html + docs/reflections/<YYYY-MM>/index.html)
    reflections_out_dir = output_dir / "reflections"
    reflections_out_dir.mkdir(parents=True, exist_ok=True)
    if reflections:
        latest_refl = reflections[0]
        latest_refl_html = _render_reflection_deck_html(
            latest_refl,
            reflections,
            prefix="../",
            month_link_prefix="./",
            repo_url=repo_url,
            channel_url=channel_url,
        )
        (reflections_out_dir / "index.html").write_text(latest_refl_html, encoding="utf-8")

        for refl in reflections:
            month_dir = reflections_out_dir / refl.month_key
            month_dir.mkdir(parents=True, exist_ok=True)
            deck_html = _render_reflection_deck_html(
                refl,
                reflections,
                prefix="../../",
                month_link_prefix="../",
                repo_url=repo_url,
                channel_url=channel_url,
            )
            (month_dir / "index.html").write_text(deck_html, encoding="utf-8")
            shutil.copy2(refl.path, reflections_out_dir / f"{refl.month_key}.md")
    else:
        empty_refl_html = _render_reflection_empty_html(
            prefix="../",
            repo_url=repo_url,
            channel_url=channel_url,
        )
        (reflections_out_dir / "index.html").write_text(empty_refl_html, encoding="utf-8")

    # Dedicated pipeline architecture & metadata page
    how_dir = output_dir / "how-it-works"
    how_dir.mkdir(parents=True, exist_ok=True)
    how_html = _render_how_it_works_html(
        docs,
        repo_url=repo_url,
        channel_url=channel_url,
        generated_at=generated_at,
    )
    (how_dir / "index.html").write_text(how_html, encoding="utf-8")

    # Individual summary pages + raw markdown copies for direct linking
    for idx, doc in enumerate(docs):
        prev_doc = docs[idx - 1] if idx > 0 else None
        next_doc = docs[idx + 1] if idx + 1 < len(docs) else None

        page_dir = output_dir / doc.date_folder / doc.slug
        page_dir.mkdir(parents=True, exist_ok=True)
        detail_html = _render_detail_html(
            doc,
            prev_doc=prev_doc,
            next_doc=next_doc,
            repo_url=repo_url,
            channel_url=channel_url,
        )
        (page_dir / "index.html").write_text(detail_html, encoding="utf-8")

        # Also copy original .md at /<date>/<video>.md inside _site for direct access
        raw_target = output_dir / doc.date_folder / f"{doc.slug}.md"
        shutil.copy2(doc.path, raw_target)

    # Machine-readable catalog + Atom feed
    catalog = [
        {
            "title": d.title,
            "video_id": d.video_id,
            "url": d.url,
            "published_at": d.published_at,
            "published_date": d.published_date,
            "week": week_bucket(d.published_date)[0],
            "speakers": d.speakers,
            "tags": d.tags,
            "tldr": d.tldr,
            "learning_points_preview": d.learning_points_preview,
            "concepts_and_tools": d.concepts_and_tools,
            "thumbnail_url": d.thumbnail_url,
            "reading_time_minutes": d.reading_time_minutes,
            "markdown_path": d.relative_path,
            "page_path": f"{d.date_folder}/{d.slug}/index.html",
            "model": d.model,
        }
        for d in docs
    ]
    reflections_catalog = [
        {
            "month": r.month_key,
            "month_label": r.month_label,
            "headline": r.headline,
            "talk_count": r.talk_count,
            "group_count": len(r.groups),
            "slide_count": _reflection_slide_count(r),
            "markdown_path": r.relative_path,
            "page_path": f"reflections/{r.month_key}/index.html",
        }
        for r in reflections
    ]
    (output_dir / "summaries.json").write_text(
        json.dumps(
            {
                "generated_at": generated_iso,
                "count": len(docs),
                "summaries": catalog,
                "reflections": reflections_catalog,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (output_dir / "feed.xml").write_text(
        _render_atom_feed(docs, site_url=site_url, generated_iso=generated_iso),
        encoding="utf-8",
    )

    return docs

