"""Static site generator compiling /<date>/<video>.md summaries into GitHub Pages."""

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
  html {
    box-sizing: border-box;
    -webkit-text-size-adjust: 100%;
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
    --font-serif: "Newsreader", Georgia, "Times New Roman", serif;
    --font-sans: "Inter", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;

    --bg-canvas: light-dark(#faf9f6, #121316);
    --bg-surface: light-dark(#ffffff, #191b20);
    --bg-surface-subtle: light-dark(#f3f1eb, #20232a);
    --bg-surface-hover: light-dark(#f7f5ef, #23262f);

    --ink-primary: light-dark(#181816, #eceae4);
    --ink-secondary: light-dark(#52504a, #a09f98);
    --ink-muted: light-dark(#76736b, #7c7b75);

    --border-subtle: light-dark(#e5e1d7, #2a2d36);
    --border-strong: light-dark(#cfc9bc, #3c404d);

    --accent: light-dark(#b94715, #f08a4b);
    --accent-hover: light-dark(#96360c, #f6a470);
    --accent-soft: light-dark(#fdf0e8, #2d2019);
    --accent-border: light-dark(#f2ccb7, #5c3824);

    --shadow-card: light-dark(
      0 1px 2px rgba(24, 24, 22, 0.04), 0 8px 24px rgba(24, 24, 22, 0.04),
      0 1px 2px rgba(0, 0, 0, 0.28), 0 10px 28px rgba(0, 0, 0, 0.24)
    );
    --shadow-card-hover: light-dark(
      0 2px 6px rgba(24, 24, 22, 0.06), 0 16px 34px rgba(24, 24, 22, 0.08),
      0 4px 10px rgba(0, 0, 0, 0.36), 0 18px 38px rgba(0, 0, 0, 0.34)
    );

    --radius-sm: 6px;
    --radius-md: 12px;
    --radius-lg: 16px;
    --radius-pill: 999px;

    --max-width: 72rem;
    --reading-width: 46rem;
    --transition-fast: 160ms cubic-bezier(0.2, 0.6, 0.2, 1);
  }
}

@layer base {
  body {
    font-family: var(--font-sans);
    font-size: 1rem;
    line-height: 1.65;
    color: var(--ink-primary);
    background-color: var(--bg-canvas);
    min-block-size: 100dvh;
    display: flex;
    flex-direction: column;
    font-feature-settings: "cv02", "cv03", "cv04", "cv11";
  }

  a {
    color: var(--accent);
    text-decoration-thickness: 1px;
    text-underline-offset: 0.2em;
    transition: color var(--transition-fast);

    &:hover {
      color: var(--accent-hover);
    }
  }

  :where(a, button, input, select, summary):focus-visible {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
    border-radius: 4px;
  }

  code {
    font-family: var(--font-mono);
    font-size: 0.875em;
    background: var(--bg-surface-subtle);
    padding-inline: 0.35em;
    padding-block: 0.12em;
    border-radius: 4px;
  }

  pre {
    font-family: var(--font-mono);
    font-size: 0.875rem;
    line-height: 1.55;
    background: var(--bg-surface-subtle);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 1rem 1.15rem;
    overflow-x: auto;

    code {
      background: transparent;
      padding: 0;
    }
  }
}

@layer layout {
  .container {
    width: min(100% - 2rem, var(--max-width));
    margin-inline: auto;
  }

  .site-header {
    border-block-end: 1px solid var(--border-subtle);
    background: var(--bg-canvas);
    position: sticky;
    inset-block-start: 0;
    z-index: 20;
    backdrop-filter: blur(10px);
  }

  .header-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding-block: 0.9rem;
  }

  .brand {
    display: inline-flex;
    align-items: baseline;
    gap: 0.6rem;
    text-decoration: none;
    color: var(--ink-primary);

    &:hover {
      color: var(--ink-primary);
    }
  }

  .brand-title {
    font-family: var(--font-serif);
    font-size: 1.25rem;
    font-weight: 600;
    letter-spacing: -0.02em;
  }

  .brand-sub {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    color: var(--ink-muted);
  }

  .header-nav {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    flex-wrap: wrap;
  }

  .nav-link {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding-inline: 0.65rem;
    padding-block: 0.4rem;
    font-size: 0.875rem;
    font-weight: 500;
    color: var(--ink-secondary);
    text-decoration: none;
    border-radius: var(--radius-sm);
    transition: background-color var(--transition-fast), color var(--transition-fast);

    &:hover {
      background: var(--bg-surface-subtle);
      color: var(--ink-primary);
    }
  }

  main {
    flex: 1;
    padding-block: 2.5rem 4.5rem;
  }

  .site-footer {
    border-block-start: 1px solid var(--border-subtle);
    padding-block: 1.75rem;
    color: var(--ink-muted);
    font-size: 0.85rem;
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
  .theme-toggle {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    padding-inline: 0.65rem;
    padding-block: 0.42rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-sm);
    background: var(--bg-surface);
    color: var(--ink-secondary);
    cursor: pointer;
    font-size: 0.825rem;
    font-weight: 500;
    transition: border-color var(--transition-fast), color var(--transition-fast), background-color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      color: var(--ink-primary);
      background: var(--bg-surface-hover);
    }

    svg {
      inline-size: 1rem;
      block-size: 1rem;
    }
  }

  /* Show light/dark toggle option strictly via CSS scheme state (no JS class drift) */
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

  /* Masthead */
  .masthead {
    padding-block-end: 2rem;
    margin-block-end: 2rem;
    border-block-end: 1px solid var(--border-subtle);
    display: grid;
    gap: 1.25rem;
  }

  .masthead-eyebrow {
    font-family: var(--font-mono);
    font-size: 0.78rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: var(--accent);
    font-weight: 600;
  }

  .masthead h1 {
    font-family: var(--font-serif);
    font-size: clamp(2rem, 4.2vw, 3.1rem);
    line-height: 1.1;
    letter-spacing: -0.025em;
    font-weight: 600;
    max-inline-size: 26ch;
  }

  .masthead-lead {
    color: var(--ink-secondary);
    font-size: 1.08rem;
    max-inline-size: 62ch;
    line-height: 1.65;
  }

  .masthead-stats {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem 1.75rem;
    padding-block-start: 0.25rem;
    font-size: 0.875rem;
    color: var(--ink-secondary);
  }

  .stat-item {
    display: inline-flex;
    align-items: baseline;
    gap: 0.4rem;
  }

  .stat-value {
    font-family: var(--font-mono);
    font-weight: 600;
    color: var(--ink-primary);
  }

  /* Filter Toolbar */
  .toolbar {
    display: grid;
    gap: 1rem;
    margin-block-end: 2.25rem;
  }

  .toolbar-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 0.75rem;
    align-items: center;
  }

  .search-field {
    position: relative;
    flex: 1 1 18rem;
  }

  .search-icon {
    position: absolute;
    inset-inline-start: 0.85rem;
    inset-block-start: 50%;
    transform: translateY(-50%);
    inline-size: 1rem;
    block-size: 1rem;
    color: var(--ink-muted);
    pointer-events: none;
  }

  .search-input {
    inline-size: 100%;
    box-sizing: border-box;
    padding-inline: 2.5rem 1rem;
    padding-block: 0.65rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: var(--bg-surface);
    color: var(--ink-primary);
    font-size: 0.94rem;
    transition: border-color var(--transition-fast), box-shadow var(--transition-fast);

    &::placeholder {
      color: var(--ink-muted);
    }

    &:hover {
      border-color: var(--border-strong);
    }
  }

  .week-select {
    padding-inline: 0.85rem 2rem;
    padding-block: 0.65rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    background: var(--bg-surface);
    color: var(--ink-primary);
    font-size: 0.9rem;
    cursor: pointer;

    &:hover {
      border-color: var(--border-strong);
    }
  }

  .tag-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    align-items: center;
  }

  .tag-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding-inline: 0.72rem;
    padding-block: 0.3rem;
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-pill);
    background: var(--bg-surface);
    color: var(--ink-secondary);
    font-family: var(--font-mono);
    font-size: 0.76rem;
    cursor: pointer;
    transition: all var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      color: var(--ink-primary);
    }

    &[aria-pressed="true"] {
      background: var(--accent-soft);
      border-color: var(--accent-border);
      color: var(--accent);
      font-weight: 600;
    }
  }

  .results-meta {
    font-size: 0.85rem;
    color: var(--ink-muted);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
  }

  .clear-btn {
    border: none;
    background: transparent;
    color: var(--accent);
    cursor: pointer;
    font-size: 0.85rem;
    font-weight: 500;
    padding: 0;
    text-decoration: underline;
    text-underline-offset: 0.2em;
  }

  /* Weekly Group */
  .week-section {
    margin-block-end: 3rem;

    &[hidden] {
      display: none;
    }
  }

  .week-header {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 1rem;
    padding-block-end: 0.75rem;
    margin-block-end: 1.35rem;
    border-block-end: 1px solid var(--border-subtle);
  }

  .week-title {
    font-family: var(--font-serif);
    font-size: 1.45rem;
    font-weight: 600;
    letter-spacing: -0.015em;
  }

  .week-code {
    font-family: var(--font-mono);
    font-size: 0.78rem;
    color: var(--ink-muted);
  }

  .cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(min(100%, 21.5rem), 1fr));
    gap: 1.35rem;
  }

  .talk-card {
    display: flex;
    flex-direction: column;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    corner-shape: squircle;
    overflow: hidden;
    box-shadow: var(--shadow-card);
    transition: transform var(--transition-fast), box-shadow var(--transition-fast), border-color var(--transition-fast);

    &:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-card-hover);
      border-color: var(--border-strong);
    }

    &[hidden] {
      display: none;
    }
  }

  .card-thumb-link {
    display: block;
    position: relative;
    aspect-ratio: 16 / 9;
    background: var(--bg-surface-subtle);
    overflow: hidden;
  }

  .card-thumb {
    inline-size: 100%;
    block-size: 100%;
    object-fit: cover;
    transition: transform 280ms ease;
  }

  .talk-card:hover .card-thumb {
    transform: scale(1.025);
  }

  .card-date-badge {
    position: absolute;
    inset-block-end: 0.65rem;
    inset-inline-start: 0.65rem;
    padding-inline: 0.55rem;
    padding-block: 0.22rem;
    border-radius: var(--radius-sm);
    background: rgba(18, 19, 22, 0.82);
    color: #f6f4ee;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 500;
    backdrop-filter: blur(6px);
  }

  .card-body {
    padding: 1.2rem 1.25rem 1.15rem;
    display: flex;
    flex-direction: column;
    gap: 0.7rem;
    flex: 1;
  }

  .card-meta-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    font-size: 0.78rem;
    color: var(--ink-muted);
    font-family: var(--font-mono);
  }

  .card-title {
    font-family: var(--font-serif);
    font-size: 1.22rem;
    line-height: 1.28;
    letter-spacing: -0.015em;
    font-weight: 600;

    a {
      color: var(--ink-primary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
      }
    }
  }

  .card-speakers {
    font-size: 0.86rem;
    color: var(--ink-secondary);
    font-weight: 500;
  }

  .card-tldr {
    font-size: 0.91rem;
    color: var(--ink-secondary);
    line-height: 1.55;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  .card-points {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.32rem;
    border-block-start: 1px solid var(--border-subtle);
    padding-block-start: 0.7rem;
    font-size: 0.83rem;
    color: var(--ink-secondary);

    li {
      position: relative;
      padding-inline-start: 0.95rem;
      line-height: 1.4;

      &::before {
        content: "→";
        position: absolute;
        inset-inline-start: 0;
        color: var(--accent);
        font-family: var(--font-mono);
        font-size: 0.78rem;
      }
    }
  }

  .card-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    margin-block-start: auto;
    padding-block-start: 0.35rem;
  }

  .mini-tag {
    font-family: var(--font-mono);
    font-size: 0.71rem;
    padding-inline: 0.5rem;
    padding-block: 0.16rem;
    border-radius: var(--radius-sm);
    background: var(--bg-surface-subtle);
    color: var(--ink-secondary);
  }

  .card-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding: 0.8rem 1.25rem;
    border-block-start: 1px solid var(--border-subtle);
    background: var(--bg-surface-subtle);
    font-size: 0.84rem;
    font-weight: 500;
  }

  .card-read-link {
    color: var(--ink-primary);
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;

    &:hover {
      color: var(--accent);
    }
  }

  .card-yt-link {
    color: var(--ink-muted);
    text-decoration: none;
    font-size: 0.8rem;

    &:hover {
      color: var(--accent);
    }
  }

  /* Empty state */
  .empty-state {
    padding: 3.5rem 2rem;
    text-align: center;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-lg);
    max-inline-size: 40rem;
    margin-inline: auto;

    h2 {
      font-family: var(--font-serif);
      font-size: 1.6rem;
      margin-block-end: 0.65rem;
    }

    p {
      color: var(--ink-secondary);
      margin-block-end: 1rem;
    }
  }

  /* Article / Detail Page */
  .article-shell {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: 2.5rem;
    align-items: start;
  }

  @media (min-width: 64rem) {
    .article-shell {
      grid-template-columns: minmax(0, var(--reading-width)) minmax(13rem, 16rem);
      justify-content: space-between;
    }
  }

  .breadcrumb {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.85rem;
    color: var(--ink-muted);
    margin-block-end: 1.5rem;

    a {
      color: var(--ink-secondary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
      }
    }
  }

  .article-header {
    display: grid;
    gap: 1rem;
    padding-block-end: 1.75rem;
    margin-block-end: 2rem;
    border-block-end: 1px solid var(--border-subtle);

    h1 {
      font-family: var(--font-serif);
      font-size: clamp(1.85rem, 3.4vw, 2.65rem);
      line-height: 1.15;
      letter-spacing: -0.025em;
      font-weight: 600;
    }
  }

  .article-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem 1.25rem;
    font-size: 0.875rem;
    color: var(--ink-secondary);
    font-family: var(--font-mono);
  }

  .article-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    padding-block-start: 0.25rem;
  }

  .btn {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding-inline: 1rem;
    padding-block: 0.55rem;
    border-radius: var(--radius-sm);
    font-size: 0.875rem;
    font-weight: 600;
    text-decoration: none;
    border: 1px solid transparent;
    cursor: pointer;
    transition: all var(--transition-fast);
  }

  .btn-primary {
    background: var(--accent);
    color: #ffffff;

    &:hover {
      background: var(--accent-hover);
      color: #ffffff;
    }
  }

  .btn-secondary {
    background: var(--bg-surface);
    border-color: var(--border-subtle);
    color: var(--ink-primary);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      color: var(--ink-primary);
    }
  }

  .video-hero {
    display: block;
    position: relative;
    aspect-ratio: 16 / 9;
    border-radius: var(--radius-md);
    overflow: hidden;
    border: 1px solid var(--border-subtle);
    margin-block-end: 2rem;
    background: var(--bg-surface-subtle);

    img {
      inline-size: 100%;
      block-size: 100%;
      object-fit: cover;
    }
  }

  .play-pill {
    position: absolute;
    inset-block-end: 1rem;
    inset-inline-start: 1rem;
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding-inline: 0.9rem;
    padding-block: 0.45rem;
    border-radius: var(--radius-pill);
    background: rgba(18, 19, 22, 0.86);
    color: #ffffff;
    font-size: 0.85rem;
    font-weight: 600;
    backdrop-filter: blur(8px);
  }

  .prose {
    font-size: 1.03rem;
    line-height: 1.75;
    color: var(--ink-primary);

    h2 {
      font-family: var(--font-serif);
      font-size: 1.6rem;
      line-height: 1.25;
      letter-spacing: -0.015em;
      margin-block: 2.25rem 0.85rem;
      padding-block-end: 0.45rem;
      border-block-end: 1px solid var(--border-subtle);
      scroll-margin-block-start: 5rem;
    }

    h3 {
      font-size: 1.12rem;
      line-height: 1.35;
      font-weight: 650;
      margin-block: 1.5rem 0.5rem;
      scroll-margin-block-start: 5rem;
    }

    p {
      margin-block-end: 1rem;
      color: var(--ink-primary);
    }

    ul, ol {
      padding-inline-start: 1.4rem;
      margin-block-end: 1.15rem;
      display: grid;
      gap: 0.45rem;
    }

    blockquote {
      padding-inline: 1.15rem;
      padding-block: 0.85rem;
      margin-block: 1.25rem;
      border-inline-start: 3px solid var(--accent);
      background: var(--bg-surface-subtle);
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      color: var(--ink-secondary);
      font-size: 0.94rem;

      p:last-child {
        margin-block-end: 0;
      }
    }

    table {
      inline-size: 100%;
      border-collapse: collapse;
      margin-block: 1.25rem 1.75rem;
      font-size: 0.92rem;
      display: block;
      overflow-x: auto;
    }

    th, td {
      text-align: start;
      padding: 0.65rem 0.8rem;
      border-block-end: 1px solid var(--border-subtle);
      vertical-align: top;
    }

    th {
      font-family: var(--font-mono);
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--ink-muted);
      background: var(--bg-surface-subtle);
    }
  }

  .article-aside {
    position: sticky;
    inset-block-start: 5.2rem;
    display: grid;
    gap: 1.25rem;
  }

  .aside-card {
    padding: 1.1rem 1.15rem;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);

    h2 {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--ink-muted);
      margin-block-end: 0.75rem;
    }
  }

  .toc-list {
    list-style: none;
    padding: 0;
    display: grid;
    gap: 0.45rem;
    font-size: 0.86rem;

    a {
      color: var(--ink-secondary);
      text-decoration: none;

      &:hover {
        color: var(--accent);
      }
    }
  }

  .pager {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr));
    gap: 1rem;
    margin-block-start: 3rem;
    padding-block-start: 1.75rem;
    border-block-start: 1px solid var(--border-subtle);
  }

  .pager-link {
    display: grid;
    gap: 0.25rem;
    padding: 1rem 1.1rem;
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    text-decoration: none;
    color: var(--ink-primary);
    transition: border-color var(--transition-fast), background-color var(--transition-fast);

    &:hover {
      border-color: var(--border-strong);
      background: var(--bg-surface-hover);
      color: var(--ink-primary);
    }
  }

  .pager-label {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    color: var(--ink-muted);
  }

  .pager-title {
    font-family: var(--font-serif);
    font-size: 1.05rem;
    font-weight: 600;
  }
}

@layer utilities {
  .sr-only {
    position: absolute;
    inline-size: 1px;
    block-size: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }
}
"""

APP_JS = """(() => {
  const meta = document.querySelector('meta[name="color-scheme"]');
  const toggleBtn = document.getElementById("theme-toggle");

  function getSystemScheme() {
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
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
    toc_items: list[tuple[str, str]] = []
    for token in getattr(md, "toc_tokens", []):
        toc_items.append((str(token.get("id", "")), html.unescape(str(token.get("name", "")))))
    return rendered_html, toc_items


def _render_header(prefix: str, repo_url: str, channel_url: str) -> str:
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-title">AI Engineer Digest</span>
      <span class="brand-sub">@aiDotEngineer</span>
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
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  {FOUC_SCRIPT}
  <title>{_esc(title)}</title>
  <meta name="description" content="{_esc(description)}">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23b94715'/%3E%3Ctext x='16' y='22' text-anchor='middle' font-family='Georgia,serif' font-size='17' font-weight='600' fill='%23faf9f6'%3EA%3C/text%3E%3C/svg%3E">
  <link rel="alternate" type="application/atom+xml" title="AI Engineer Digest Atom Feed" href="{prefix}feed.xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/styles.css">
</head>
<body>
  {_render_header(prefix, repo_url, channel_url)}
  <main class="container">
    {main_html}
  </main>
  <footer class="site-footer">
    <div class="container footer-inner">
      <span>Compiled automatically from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">@aiDotEngineer</a> using the Gemini API.</span>
      <span>Last built {_esc(generated_at)} UTC · <a href="{_esc(repo_url)}" target="_blank" rel="noopener noreferrer">Source &amp; Markdown</a></span>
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
    for doc in docs:
        grouped[week_bucket(doc.published_date)].append(doc)
        for tag in doc.tags:
            tag_counter[tag] += 1

    sorted_weeks = sorted(grouped.items(), key=lambda x: x[0][0], reverse=True)
    top_tags = [tag for tag, _ in tag_counter.most_common(14)]
    latest_date = docs[0].published_date if docs else "—"

    masthead = f"""<section class="masthead">
  <span class="masthead-eyebrow">Weekly Transcript Intelligence</span>
  <h1>AI Engineer YouTube Learning Notes</h1>
  <p class="masthead-lead">
    Every week, new talks from <a href="{_esc(channel_url)}" target="_blank" rel="noopener noreferrer">AI Engineer (@aiDotEngineer)</a>
    are retrieved, reviewed from their transcripts with the Gemini API, and distilled into structured engineering learning points.
  </p>
  <div class="masthead-stats">
    <span class="stat-item"><span class="stat-value">{len(docs)}</span> talks summarized</span>
    <span class="stat-item"><span class="stat-value">{len(sorted_weeks)}</span> weekly editions</span>
    <span class="stat-item">Latest talk <span class="stat-value">{_esc(latest_date)}</span></span>
  </div>
</section>"""

    if not docs:
        body = masthead + """<section class="empty-state">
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

    toolbar = f"""<section class="toolbar" aria-label="Filter summaries">
  <div class="toolbar-controls">
    <div class="search-field">
      <svg class="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
      <label class="sr-only" for="search-input">Search talks, speakers, or learning points</label>
      <input id="search-input" class="search-input" type="search" placeholder="Search talks, speakers, tools, or learning points…" autocomplete="off">
    </div>
    <label class="sr-only" for="week-select">Filter by week</label>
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
        for item in items:
            detail_href = f"./{item.date_folder}/{item.slug}/index.html"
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

            cards_html.append(
                f"""<article class="talk-card" data-search="{_esc(search_blob)}" data-tags="{_esc(','.join(item.tags))}" data-week="{_esc(week_key)}">
  <a class="card-thumb-link" href="{_esc(detail_href)}">
    <img class="card-thumb" src="{_esc(item.thumbnail_url)}" alt="{_esc(item.title)}" width="480" height="270" loading="lazy" decoding="async">
    <span class="card-date-badge">{_esc(item.published_date)}</span>
  </a>
  <div class="card-body">
    <div class="card-meta-row">
      <span>{_esc(item.channel)}</span>
      <span>{item.reading_time_minutes} min read</span>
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
</article>"""
            )

        sections_html.append(
            f"""<section class="week-section" id="week-{_esc(week_key)}">
  <div class="week-header">
    <h2 class="week-title">{_esc(week_label)}</h2>
    <span class="week-code">{_esc(week_key)} · {len(items)} {"talk" if len(items) == 1 else "talks"}</span>
  </div>
  <div class="cards-grid">
    {"".join(cards_html)}
  </div>
</section>"""
        )

    no_matches = """<section id="no-matches" class="empty-state" hidden>
  <h2>No matching talks</h2>
  <p>Try broadening your search query or clearing the active topic/week filters.</p>
</section>"""

    return _render_page_shell(
        title="AI Engineer Digest — Weekly YouTube Learning Notes",
        description="Weekly Gemini-powered transcript summaries and engineering learning points from AI Engineer (@aiDotEngineer).",
        prefix="./",
        main_html=masthead + toolbar + "\n".join(sections_html) + no_matches,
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
    model_meta = f"<span>Model: {_esc(doc.model)}</span>" if doc.model else ""
    tags_html = "".join(f'<span class="mini-tag">#{_esc(t)}</span>' for t in doc.tags)

    toc_html = (
        "".join(f'<li><a href="#{_esc(anchor)}">{_esc(label)}</a></li>' for anchor, label in toc_items)
        if toc_items
        else '<li><a href="#top">Top of notes</a></li>'
    )

    tools_html = ""
    if doc.concepts_and_tools:
        tools_chips = "".join(
            f'<span class="mini-tag">{_esc(tool)}</span>' for tool in doc.concepts_and_tools[:10]
        )
        tools_html = f"""<div class="aside-card">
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

<div class="article-shell">
  <article>
    <header class="article-header">
      <h1>{_esc(doc.title)}</h1>
      <div class="article-meta">
        <span>{_esc(doc.published_date)}</span>
        <span>{doc.reading_time_minutes} min read</span>
        {speakers_meta}
        {model_meta}
      </div>
      {f'<div class="card-tags">{tags_html}</div>' if tags_html else ''}
      <div class="article-actions">
        <a class="btn btn-primary" href="{_esc(doc.url)}" target="_blank" rel="noopener noreferrer">Watch on YouTube ↗</a>
        <a class="btn btn-secondary" href="{_esc(raw_md_url)}" target="_blank" rel="noopener noreferrer">View Markdown ({_esc(doc.relative_path)})</a>
      </div>
    </header>

    <a class="video-hero" href="{_esc(doc.url)}" target="_blank" rel="noopener noreferrer">
      <img src="{_esc(doc.thumbnail_url)}" alt="{_esc(doc.title)}" width="960" height="540" decoding="async">
      <span class="play-pill">▶ Watch full talk on YouTube</span>
    </a>

    <div class="prose">
      {body_html}
    </div>

    {pager_html}
  </article>

  <aside class="article-aside" aria-label="Summary navigation">
    <nav class="aside-card" aria-label="On this page">
      <h2>On This Page</h2>
      <ul class="toc-list">
        {toc_html}
      </ul>
    </nav>
    {tools_html}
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
