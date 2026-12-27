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

from .models import SummaryDocument
from .storage import load_all_summaries, week_bucket, write_overview_index_md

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
    border-radius: var(--radius-pill);
    transition: background-color var(--transition-fast), color var(--transition-fast);

    &:hover {
      background: var(--accent-soft);
      color: var(--ink-primary);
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

  .hero-float-pill {
    position: relative;
    z-index: 2;
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    align-self: flex-start;
    padding: 0.45rem 0.85rem;
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    box-shadow: 0 8px 20px -8px rgba(15, 39, 82, 0.14);
    backdrop-filter: blur(12px);
    font-family: var(--font-mono);
    font-size: 0.72rem;
    color: var(--ink-secondary);
  }

  .hero-float-pill strong {
    color: var(--ink-primary);
    font-weight: 600;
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
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.84rem;
    color: var(--ink-muted);
    margin-block-end: 1.4rem;

    a {
      color: var(--ink-secondary);
      font-weight: 500;
      text-decoration: none;

      &:hover {
        color: var(--accent);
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
    .btn {
      min-block-size: 2.75rem;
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

  if (!cards.length) return;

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
        ? `Showing ${visibleCount} of ${cards.length} summaries`
        : `${cards.length} ${cards.length === 1 ? "summary" : "summaries"} archived`;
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


def _render_header(prefix: str, repo_url: str, channel_url: str) -> str:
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
      <a class="nav-link" href="{prefix}index.html">Overview</a>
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
    generated_at: str,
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
  {_render_header(prefix, repo_url, channel_url)}
  <main id="main-content" class="container">
    {main_html}
  </main>
  <footer class="site-footer">
    <div class="container footer-inner">
      <span>Synthesized weekly from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">@aiDotEngineer</a> via Gemini Interactions API.</span>
      <span>Built {_esc(generated_at)} UTC · <a href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">Markdown Archive &amp; Source</a></span>
    </div>
  </footer>
  <script src="{prefix}assets/app.js" defer></script>
</body>
</html>
"""


def _render_index_html(
    docs: list[SummaryDocument],
    *,
    repo_url: str,
    channel_url: str,
    generated_at: str,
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
    spark_svg = _render_sparkbar_svg(docs)

    if latest_doc is not None:
        spotlight_html = f"""<a class="spotlight-chip" href="{_esc(latest_href)}">
      <span class="spotlight-label">Latest Indexed · {_esc(latest_doc.published_date)}</span>
      <span class="spotlight-title">{_esc(latest_doc.title)}</span>
    </a>"""
    else:
        spotlight_html = """<div class="spotlight-chip">
      <span class="spotlight-label">Automation Schedule</span>
      <span class="spotlight-title">Sundays · 09:00 SGT via Antigravity</span>
    </div>"""

    hero_bento = f"""<section class="hero-bento">
  <div class="bento-card bento-card--ice hero-primary reveal-card" style="--reveal-delay: 0ms;">
    <div class="hero-copy">
      <span class="hero-kicker">Weekly Transcript Intelligence · @aiDotEngineer</span>
      <h1>AI Engineering, Distilled.</h1>
      <p class="hero-lead">
        New talks from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">AI Engineer</a>
        synthesized every week with Gemini into structured architectures, workflows, and engineering takeaways.
      </p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="{_esc(latest_href)}">Explore latest talk →</a>
        <a class="btn btn-secondary" href="./feed.xml">Subscribe Atom RSS</a>
      </div>
    </div>
    <div class="hero-float-pill">
      <span>Pipeline</span>
      <strong>Gemini Interactions · 3-Tier Synthesis</strong>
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
      <span>Optical Index</span>
      <span>{_esc(latest_date)}</span>
    </div>
    {spotlight_html}
  </div>

  <div class="hero-metrics-pair">
    <div class="bento-card bento-card--ice metric-card reveal-card" style="--reveal-delay: 120ms;">
      <div class="metric-header">
        <span class="metric-label">Talks Archived</span>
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
      <div class="metric-foot">Sun 09:00 SGT · Automated</div>
    </div>
  </div>
</section>"""

    if not docs:
        body = hero_bento + """<section id="archive" class="empty-state">
  <h2>Waiting for the first weekly digest</h2>
  <p>No <code>/&lt;date&gt;/&lt;video&gt;.md</code> summaries have been committed yet. Enable the weekly <strong>Antigravity Automation</strong> (every Sunday at 09:00 SGT) with the <code>gemini-api</code> plugin and <code>GEMINI_API_KEY</code> secret to populate and publish this archive.</p>
</section>"""
        return _render_page_shell(
            title="AI Engineer Digest — Weekly YouTube Learning Notes",
            description="Weekly Gemini-powered transcript summaries and learning points from the AI Engineer YouTube channel.",
            prefix="./",
            main_html=body,
            repo_url=repo_url,
            channel_url=channel_url,
            generated_at=generated_at,
        )

    week_options = "\n".join(
        f'<option value="{_esc(wk)}">{_esc(label)} ({len(items)})</option>'
        for (wk, label), items in sorted_weeks
    )
    tag_chips = "\n".join(
        f'<button type="button" class="tag-chip" data-tag="{_esc(tag)}" aria-pressed="false">#{_esc(tag)}</button>'
        for tag in top_tags
    )

    toolbar = f"""<section class="toolbar" id="archive" aria-label="Filter summaries">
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
    <span id="results-count" aria-live="polite">{len(docs)} {"summary" if len(docs) == 1 else "summaries"} archived</span>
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
        title="AI Engineer Digest — Weekly YouTube Learning Notes",
        description="Weekly Gemini-powered transcript summaries and engineering learning points from AI Engineer (@aiDotEngineer).",
        prefix="./",
        main_html=hero_bento + toolbar + "\n".join(sections_html) + no_matches,
        repo_url=repo_url,
        channel_url=channel_url,
        generated_at=generated_at,
    )


def _render_detail_html(
    doc: SummaryDocument,
    *,
    prev_doc: SummaryDocument | None,
    next_doc: SummaryDocument | None,
    repo_url: str,
    channel_url: str,
    generated_at: str,
) -> str:
    prefix = "../../"
    body_html, toc_items = _render_markdown_with_toc(doc.body_markdown)
    _, week_label = week_bucket(doc.published_date)
    raw_md_url = f"{repo_url.rstrip('/')}/blob/main/{doc.relative_path}"

    speakers_meta = (
        f"<span>Speakers: {_esc(', '.join(doc.speakers))}</span>" if doc.speakers else ""
    )
    model_meta = _esc(doc.model or "gemini-helium")
    method_meta = _esc(doc.method or "transcript")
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

    main_html = f"""<nav class="breadcrumb" aria-label="Breadcrumb" id="top">
  <a href="{prefix}index.html">← All summaries</a>
  <span aria-hidden="true">/</span>
  <span>{_esc(week_label)}</span>
  <span aria-hidden="true">/</span>
  <span>{_esc(doc.published_date)}</span>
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
      <span>Model · {model_meta}</span>
      <span>Pipeline · {method_meta}</span>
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

  <aside class="article-aside" aria-label="Summary navigation">
    <nav class="aside-card aside-card--ice" aria-label="On this page">
      <h2>On This Page</h2>
      <ul class="toc-list">
        {toc_html}
      </ul>
    </nav>
    {tools_html}
    <div class="aside-card aside-card--ice">
      <h2>Talk Telemetry</h2>
      <div class="aside-metrics">
        <div class="aside-metric-item">
          <span class="aside-metric-val">{len(doc.learning_points_preview):02d}</span>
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
        description=doc.tldr or f"Transcript summary and learning points for {doc.title}.",
        prefix=prefix,
        main_html=main_html,
        repo_url=repo_url,
        channel_url=channel_url,
        generated_at=generated_at,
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
  <title>AI Engineer Digest — Weekly YouTube Summaries</title>
  <subtitle>Weekly transcript learning points from @aiDotEngineer powered by Gemini API.</subtitle>
  <id>{_esc(base)}/feed.xml</id>
  <link href="{_esc(base)}/feed.xml" rel="self"/>
  <link href="{_esc(base)}/"/>
  <updated>{_esc(generated_iso)}</updated>
{chr(10).join(entries)}
</feed>
"""


def build_site(
    repo_root: Path,
    output_dir: Path,
    *,
    repo_url: str = DEFAULT_REPO_URL,
    site_url: str = "https://eitri-edd.github.io/ai-engineer",
    channel_url: str = DEFAULT_CHANNEL_URL,
    update_index_md: bool = True,
) -> list[SummaryDocument]:
    """Compile all /<date>/<video>.md files into a static GitHub Pages bundle in `output_dir`."""
    docs = load_all_summaries(repo_root)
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

    # Main overview page
    index_html = _render_index_html(
        docs,
        repo_url=repo_url,
        channel_url=channel_url,
        generated_at=generated_at,
    )
    (output_dir / "index.html").write_text(index_html, encoding="utf-8")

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
            generated_at=generated_at,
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
    (output_dir / "summaries.json").write_text(
        json.dumps({"generated_at": generated_iso, "count": len(docs), "summaries": catalog}, indent=2),
        encoding="utf-8",
    )
    (output_dir / "feed.xml").write_text(
        _render_atom_feed(docs, site_url=site_url, generated_iso=generated_iso),
        encoding="utf-8",
    )

    return docs
