"""Markdown persistence for /<date>/<video>.md summaries and repository INDEX.md."""

from __future__ import annotations

import math
import re
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

from .models import SummaryDocument, VideoItem, VideoSummary
from .youtube import slugify_title

DATE_DIR_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n(.*)$", re.DOTALL)


def _estimate_reading_time(text: str) -> int:
    words = len(text.split())
    return max(1, math.ceil(words / 220))


def render_summary_markdown(
    video: VideoItem,
    summary: VideoSummary,
    *,
    model: str,
    method: str,
    summarized_at: datetime | None = None,
) -> str:
    """Format a structured VideoSummary as YAML-frontmatter Markdown for /<date>/<video>.md."""
    ts = (summarized_at or datetime.now(timezone.utc)).astimezone(timezone.utc)
    clean_tags = sorted({slugify_title(tag, fallback="ai-engineering", max_length=32) for tag in summary.tags if tag.strip()})

    lines: list[str] = [
        f"# {video.title}",
        "",
        f"> **Watch on YouTube:** [{video.url}]({video.url})  ",
        f"> **Channel:** [{video.channel_name}](https://www.youtube.com/{video.channel_handle})  ",
        f"> **Published:** {video.published_date}",
    ]
    if summary.speakers:
        lines.append(f"> **Speakers:** {', '.join(summary.speakers)}")
    lines.extend(["", "## TL;DR", "", summary.tldr.strip(), ""])

    lines.extend(["## Key Learning Points", ""])
    for idx, point in enumerate(summary.learning_points, start=1):
        ts_suffix = f" `[{point.evidence_timestamp}]`" if point.evidence_timestamp else ""
        lines.append(f"### {idx}. {point.heading.strip()}{ts_suffix}")
        lines.append("")
        lines.append(point.explanation.strip())
        lines.append("")

    if summary.concepts_and_tools:
        lines.extend(["## Technical Concepts & Tools Mentioned", ""])
        for item in summary.concepts_and_tools:
            lines.append(f"- {item.strip()}")
        lines.append("")

    if summary.timestamps:
        lines.extend(["## Key Timestamps", "", "| Timestamp | Topic | Summary |", "| --- | --- | --- |"])
        for moment in summary.timestamps:
            topic = moment.topic.replace("|", "\\|").strip()
            detail = moment.detail.replace("|", "\\|").strip()
            lines.append(f"| `{moment.timestamp.strip()}` | **{topic}** | {detail} |")
        lines.append("")

    if summary.actionable_takeaways:
        lines.extend(["## Actionable Takeaways for AI Engineers", ""])
        for takeaway in summary.actionable_takeaways:
            lines.append(f"- {takeaway.strip()}")
        lines.append("")

    if summary.transcript_notes:
        lines.extend(["## Transcript Review Notes", "", summary.transcript_notes.strip(), ""])

    body = "\n".join(lines).rstrip() + "\n"
    reading_time = _estimate_reading_time(body)

    frontmatter: dict[str, Any] = {
        "title": video.title,
        "video_id": video.video_id,
        "url": video.url,
        "published_at": video.published_at.isoformat(),
        "published_date": video.published_date,
        "channel": video.channel_name,
        "channel_handle": video.channel_handle,
        "speakers": summary.speakers,
        "tags": clean_tags,
        "tldr": summary.tldr.strip(),
        "learning_points_preview": [p.heading.strip() for p in summary.learning_points[:4]],
        "concepts_and_tools": [c.strip() for c in summary.concepts_and_tools[:12]],
        "thumbnail": video.effective_thumbnail_url,
        "reading_time_minutes": reading_time,
        "model": model,
        "method": method,
        "summarized_at": ts.isoformat(),
    }

    yaml_block = yaml.safe_dump(
        frontmatter,
        sort_keys=False,
        allow_unicode=True,
        width=100,
    ).strip()
    return f"---\n{yaml_block}\n---\n\n{body}"


def find_existing_video_files(repo_root: Path) -> dict[str, Path]:
    """Return mapping of video_id -> existing /<date>/<video>.md Path across the repo."""
    existing: dict[str, Path] = {}
    for doc in load_all_summaries(repo_root):
        if doc.video_id:
            existing[doc.video_id] = doc.path
    return existing


def write_summary_file(
    repo_root: Path,
    video: VideoItem,
    summary: VideoSummary,
    *,
    model: str,
    method: str,
    summarized_at: datetime | None = None,
    existing_path: Path | None = None,
) -> Path:
    """Write a video summary to <repo_root>/<YYYY-MM-DD>/<video-slug>.md."""
    content = render_summary_markdown(
        video,
        summary,
        model=model,
        method=method,
        summarized_at=summarized_at,
    )

    if existing_path is not None:
        target = existing_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return target

    date_dir = repo_root / video.published_date
    date_dir.mkdir(parents=True, exist_ok=True)

    base_slug = slugify_title(video.title, fallback=video.video_id.lower())
    target = date_dir / f"{base_slug}.md"

    # Prevent filename collision if two distinct videos share an identical slug on the same date
    if target.exists():
        existing_doc = parse_summary_file(target, repo_root)
        if existing_doc is not None and existing_doc.video_id != video.video_id:
            target = date_dir / f"{base_slug}-{video.video_id[:6].lower()}.md"

    target.write_text(content, encoding="utf-8")
    return target


def parse_summary_file(path: Path, repo_root: Path) -> SummaryDocument | None:
    """Parse a single /<date>/<video>.md file into a SummaryDocument."""
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(raw)
    if not match:
        return None

    meta_raw, body = match.group(1), match.group(2)
    meta = yaml.safe_load(meta_raw) or {}
    if not isinstance(meta, dict):
        return None

    rel = path.relative_to(repo_root).as_posix()
    date_folder = path.parent.name
    slug = path.stem

    published_date = str(meta.get("published_date") or date_folder)
    published_at = str(meta.get("published_at") or f"{published_date}T00:00:00+00:00")
    video_id = str(meta.get("video_id") or "")
    url = str(meta.get("url") or (f"https://www.youtube.com/watch?v={video_id}" if video_id else ""))
    thumbnail = str(
        meta.get("thumbnail")
        or (f"https://i.ytimg.com/vi/{video_id}/hqdefault.jpg" if video_id else "")
    )

    return SummaryDocument(
        path=path,
        relative_path=rel,
        date_folder=date_folder,
        slug=slug,
        video_id=video_id,
        title=str(meta.get("title") or slug.replace("-", " ").title()),
        url=url,
        published_at=published_at,
        published_date=published_date,
        channel=str(meta.get("channel") or "AI Engineer"),
        speakers=[str(s) for s in (meta.get("speakers") or [])],
        tags=[str(t) for t in (meta.get("tags") or [])],
        tldr=str(meta.get("tldr") or ""),
        learning_points_preview=[str(p) for p in (meta.get("learning_points_preview") or [])],
        concepts_and_tools=[str(c) for c in (meta.get("concepts_and_tools") or [])],
        thumbnail_url=thumbnail,
        model=str(meta.get("model") or ""),
        method=str(meta.get("method") or ""),
        summarized_at=str(meta.get("summarized_at") or ""),
        reading_time_minutes=int(meta.get("reading_time_minutes") or _estimate_reading_time(body)),
        body_markdown=body.strip(),
    )


def load_all_summaries(repo_root: Path) -> list[SummaryDocument]:
    """Scan all /YYYY-MM-DD/*.md summary files in the repository, sorted newest first."""
    docs: list[SummaryDocument] = []
    if not repo_root.exists():
        return docs

    for child in sorted(repo_root.iterdir(), reverse=True):
        if not child.is_dir() or not DATE_DIR_RE.match(child.name):
            continue
        for md_file in sorted(child.glob("*.md")):
            doc = parse_summary_file(md_file, repo_root)
            if doc is not None:
                docs.append(doc)

    docs.sort(key=lambda d: (d.published_at, d.slug), reverse=True)
    return docs


def week_bucket(date_str: str) -> tuple[str, str]:
    """Return (iso_week_key, human_label) for a YYYY-MM-DD date string (Monday-Sunday week)."""
    d = date.fromisoformat(date_str[:10])
    monday = d - timedelta(days=d.weekday())
    sunday = monday + timedelta(days=6)
    iso_year, iso_week, _ = d.isocalendar()
    key = f"{iso_year}-W{iso_week:02d}"
    label = f"Week of {monday.strftime('%b %d')} – {sunday.strftime('%b %d, %Y')}"
    return key, label


def write_overview_index_md(repo_root: Path, docs: list[SummaryDocument]) -> Path:
    """Compile a clean Markdown overview listing at INDEX.md grouped by week."""
    lines: list[str] = [
        "# AI Engineer YouTube Summaries",
        "",
        "Weekly automated transcript summaries & engineering learning points from "
        "[AI Engineer (@aiDotEngineer)](https://www.youtube.com/@aiDotEngineer), "
        "powered by the Gemini API.",
        "",
    ]

    if not docs:
        lines.extend(
            [
                "_No video summaries have been generated yet. Run the weekly **Antigravity Automation** "
                "(every Sunday at 09:00 SGT) or execute `ai-engineer-summarizer run` with `$GEMINI_API_KEY`._",
                "",
            ]
        )
    else:
        lines.append(f"**Total summaries indexed:** {len(docs)}")
        lines.append("")
        grouped: dict[tuple[str, str], list[SummaryDocument]] = defaultdict(list)
        for doc in docs:
            grouped[week_bucket(doc.published_date)].append(doc)

        for (week_key, week_label), items in sorted(grouped.items(), key=lambda x: x[0][0], reverse=True):
            lines.append(f"## {week_label} (`{week_key}`)")
            lines.append("")
            lines.append("| Date | Talk & Summary | Speakers | Tags | Video |")
            lines.append("| --- | --- | --- | --- | --- |")
            for item in items:
                title_escaped = item.title.replace("|", "\\|")
                speakers = ", ".join(item.speakers).replace("|", "\\|") if item.speakers else "—"
                tags = " ".join(f"`{t}`" for t in item.tags[:4]) if item.tags else "—"
                lines.append(
                    f"| `{item.published_date}` | [{title_escaped}](./{item.relative_path}) | "
                    f"{speakers} | {tags} | [YouTube]({item.url}) |"
                )
            lines.append("")

    target = repo_root / "INDEX.md"
    target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return target
