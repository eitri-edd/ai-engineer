"""Markdown persistence for /<date>/<video>.md summaries and repository INDEX.md."""

from __future__ import annotations

import math
import re
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

from .models import (
    MonthlyReflectionDocument,
    MonthlyReflectionSchema,
    SummaryDocument,
    VideoItem,
    VideoSummary,
)
from .youtube import slugify_title

DATE_DIR_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONTH_KEY_RE = re.compile(r"^\d{4}-\d{2}$")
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


def format_month_label(month_key: str) -> str:
    """Format a YYYY-MM month key into a human-readable month label (e.g. 'December 2026')."""
    d = date.fromisoformat(f"{month_key[:7]}-01")
    return d.strftime("%B %Y")


def load_summaries_for_month(repo_root: Path, month_key: str) -> list[SummaryDocument]:
    """Load all talk summaries whose published_date falls in the given YYYY-MM month."""
    if not MONTH_KEY_RE.match(month_key):
        raise ValueError(f"Expected month in YYYY-MM format, got: {month_key!r}")
    return [doc for doc in load_all_summaries(repo_root) if doc.published_date.startswith(f"{month_key}-")]


def render_reflection_markdown(
    month_key: str,
    reflection: MonthlyReflectionSchema,
    docs_in_month: list[SummaryDocument],
    *,
    model: str = "gemini-helium",
    generated_at: datetime | None = None,
) -> str:
    """Render a MonthlyReflectionSchema as YAML-frontmatter Markdown for reflections/<YYYY-MM>.md."""
    if not MONTH_KEY_RE.match(month_key):
        raise ValueError(f"Expected month in YYYY-MM format, got: {month_key!r}")

    ts = (generated_at or datetime.now(timezone.utc)).astimezone(timezone.utc)
    month_label = format_month_label(month_key)
    docs_by_id = {d.video_id: d for d in docs_in_month if d.video_id}
    total_insights = sum(len(d.learning_points_preview) for d in docs_in_month)

    groups_data: list[dict[str, Any]] = []
    product_items: set[str] = set()
    for group in reflection.groups:
        gid = slugify_title(group.id or group.name, fallback="theme", max_length=40)
        talks_data: list[dict[str, str]] = []
        for talk in group.talks:
            matched = docs_by_id.get(talk.video_id)
            page_path = talk.page_path or (
                f"{matched.date_folder}/{matched.slug}/index.html" if matched else ""
            )
            published_date = talk.published_date or (matched.published_date if matched else f"{month_key}-01")
            speakers = talk.speakers or (", ".join(matched.speakers) if matched and matched.speakers else "")
            talks_data.append(
                {
                    "video_id": talk.video_id,
                    "title": talk.title.strip(),
                    "published_date": published_date,
                    "speakers": speakers.strip(),
                    "key_learning": talk.key_learning.strip(),
                    "highlight_tag": talk.highlight_tag.strip(),
                    "page_path": page_path,
                }
            )
        if "product" in gid or "launch" in gid:
            if group.spotlight_items:
                product_items.update(s.strip() for s in group.spotlight_items if s.strip())
            else:
                product_items.update(t["highlight_tag"] for t in talks_data if t["highlight_tag"])
        groups_data.append(
            {
                "id": gid,
                "name": group.name.strip(),
                "tagline": group.tagline.strip(),
                "key_takeaways": [t.strip() for t in group.key_takeaways if t.strip()],
                "metrics": [
                    {
                        "value": m.value.strip(),
                        "label": m.label.strip(),
                        "source": m.source.strip(),
                    }
                    for m in group.metrics
                ],
                "spotlight_items": [s.strip() for s in group.spotlight_items if s.strip()],
                "talks": talks_data,
            }
        )

    all_spotlights = {
        s.strip()
        for g in groups_data
        for s in g.get("spotlight_items", [])
        if str(s).strip()
    }
    product_count = len(product_items) or len(all_spotlights)

    frontmatter: dict[str, Any] = {
        "month": month_key,
        "month_label": month_label,
        "headline": reflection.headline.strip(),
        "subtitle": reflection.subtitle.strip(),
        "talk_count": len(docs_in_month) or sum(len(g["talks"]) for g in groups_data),
        "insight_count": total_insights,
        "product_count": product_count,
        "model": model,
        "generated_at": ts.isoformat(),
        "macro_shifts": [
            {"title": s.title.strip(), "detail": s.detail.strip()} for s in reflection.macro_shifts
        ],
        "groups": groups_data,
        "playbook": [
            {
                "title": p.title.strip(),
                "detail": p.detail.strip(),
                "category": p.category.strip(),
            }
            for p in reflection.playbook
        ],
    }

    lines: list[str] = [
        f"# Monthly Reflection: {month_label} — {reflection.headline.strip()}",
        "",
        f"> **{month_label}** · **{frontmatter['talk_count']} talks** across **{len(groups_data)} thematic clusters**",
        "",
        reflection.subtitle.strip(),
        "",
        "## Macro Shifts",
        "",
    ]
    for shift in frontmatter["macro_shifts"]:
        lines.append(f"- **{shift['title']}:** {shift['detail']}")
    lines.append("")

    for group in groups_data:
        lines.append(f"## {group['name']} ({len(group['talks'])} talks)")
        lines.append("")
        lines.append(f"*{group['tagline']}*")
        lines.append("")
        if group["key_takeaways"]:
            lines.append("### Key Takeaways")
            lines.append("")
            for item in group["key_takeaways"]:
                lines.append(f"- {item}")
            lines.append("")
        if group["spotlight_items"]:
            lines.append("### Spotlight")
            lines.append("")
            lines.append(", ".join(f"`{s}`" for s in group["spotlight_items"]))
            lines.append("")
        lines.append("### Talks in This Group")
        lines.append("")
        lines.append("| Date | Talk | Key Learning |")
        lines.append("| --- | --- | --- |")
        for talk in group["talks"]:
            matched = docs_by_id.get(talk["video_id"])
            title_esc = talk["title"].replace("|", "\\|")
            learning_esc = talk["key_learning"].replace("|", "\\|")
            link = f"[{title_esc}](../{matched.relative_path})" if matched else title_esc
            lines.append(f"| `{talk['published_date']}` | {link} | {learning_esc} |")
        lines.append("")

    lines.extend(["## Engineering Playbook", ""])
    for idx, action in enumerate(frontmatter["playbook"], start=1):
        cat = f" *({action['category']})*" if action["category"] else ""
        lines.append(f"{idx}. **{action['title']}**{cat} — {action['detail']}")
    lines.append("")

    yaml_block = yaml.safe_dump(
        frontmatter,
        sort_keys=False,
        allow_unicode=True,
        width=110,
    ).strip()
    body = "\n".join(lines).rstrip() + "\n"
    return f"---\n{yaml_block}\n---\n\n{body}"


def write_reflection_file(
    repo_root: Path,
    month_key: str,
    reflection: MonthlyReflectionSchema,
    docs_in_month: list[SummaryDocument],
    *,
    model: str = "gemini-helium",
    generated_at: datetime | None = None,
) -> Path:
    """Persist a monthly reflection to <repo_root>/reflections/<YYYY-MM>.md."""
    content = render_reflection_markdown(
        month_key,
        reflection,
        docs_in_month,
        model=model,
        generated_at=generated_at,
    )
    reflections_dir = repo_root / "reflections"
    reflections_dir.mkdir(parents=True, exist_ok=True)
    target = reflections_dir / f"{month_key}.md"
    target.write_text(content, encoding="utf-8")
    return target


def parse_reflection_file(
    path: Path,
    repo_root: Path,
    docs_by_video_id: dict[str, SummaryDocument] | None = None,
) -> MonthlyReflectionDocument | None:
    """Parse a single reflections/<YYYY-MM>.md file into a MonthlyReflectionDocument."""
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(raw)
    if not match:
        return None
    meta_raw, body = match.group(1), match.group(2)
    meta = yaml.safe_load(meta_raw) or {}
    if not isinstance(meta, dict):
        return None

    month_key = str(meta.get("month") or path.stem)
    if not MONTH_KEY_RE.match(month_key):
        return None

    month_label = str(meta.get("month_label") or format_month_label(month_key))
    docs_lookup = docs_by_video_id or {}

    groups: list[dict[str, Any]] = []
    for raw_group in meta.get("groups") or []:
        if not isinstance(raw_group, dict):
            continue
        talks: list[dict[str, str]] = []
        for raw_talk in raw_group.get("talks") or []:
            if not isinstance(raw_talk, dict):
                continue
            vid = str(raw_talk.get("video_id") or "")
            matched = docs_lookup.get(vid)
            page_path = str(raw_talk.get("page_path") or "")
            if not page_path and matched is not None:
                page_path = f"{matched.date_folder}/{matched.slug}/index.html"
            talks.append(
                {
                    "video_id": vid,
                    "title": str(raw_talk.get("title") or (matched.title if matched else "")),
                    "published_date": str(
                        raw_talk.get("published_date") or (matched.published_date if matched else "")
                    ),
                    "speakers": str(
                        raw_talk.get("speakers")
                        or (", ".join(matched.speakers) if matched and matched.speakers else "")
                    ),
                    "key_learning": str(raw_talk.get("key_learning") or (matched.tldr if matched else "")),
                    "highlight_tag": str(raw_talk.get("highlight_tag") or ""),
                    "page_path": page_path,
                }
            )
        groups.append(
            {
                "id": str(raw_group.get("id") or slugify_title(str(raw_group.get("name") or "theme"))),
                "name": str(raw_group.get("name") or "Theme"),
                "tagline": str(raw_group.get("tagline") or ""),
                "key_takeaways": [str(t) for t in (raw_group.get("key_takeaways") or [])],
                "metrics": [
                    {
                        "value": str(m.get("value") or ""),
                        "label": str(m.get("label") or ""),
                        "source": str(m.get("source") or ""),
                    }
                    for m in (raw_group.get("metrics") or [])
                    if isinstance(m, dict)
                ],
                "spotlight_items": [str(s) for s in (raw_group.get("spotlight_items") or [])],
                "talks": talks,
            }
        )

    talk_count = int(meta.get("talk_count") or sum(len(g["talks"]) for g in groups))
    insight_count = int(meta.get("insight_count") or 0)
    if not insight_count and docs_lookup:
        insight_count = sum(
            len(docs_lookup[t["video_id"]].learning_points_preview)
            for g in groups
            for t in g["talks"]
            if t["video_id"] in docs_lookup
        )

    return MonthlyReflectionDocument(
        path=path,
        relative_path=path.relative_to(repo_root).as_posix(),
        month_key=month_key,
        month_label=month_label,
        headline=str(meta.get("headline") or f"{month_label} Reflection"),
        subtitle=str(meta.get("subtitle") or ""),
        talk_count=talk_count,
        insight_count=insight_count,
        product_count=int(meta.get("product_count") or 0),
        macro_shifts=[
            {"title": str(s.get("title") or ""), "detail": str(s.get("detail") or "")}
            for s in (meta.get("macro_shifts") or [])
            if isinstance(s, dict)
        ],
        groups=groups,
        playbook=[
            {
                "title": str(p.get("title") or ""),
                "detail": str(p.get("detail") or ""),
                "category": str(p.get("category") or ""),
            }
            for p in (meta.get("playbook") or [])
            if isinstance(p, dict)
        ],
        model=str(meta.get("model") or ""),
        generated_at=str(meta.get("generated_at") or ""),
        body_markdown=body.strip(),
    )


def load_all_reflections(
    repo_root: Path,
    docs: list[SummaryDocument] | None = None,
) -> list[MonthlyReflectionDocument]:
    """Load all persisted reflections/<YYYY-MM>.md files, sorted newest month first."""
    reflections_dir = repo_root / "reflections"
    if not reflections_dir.exists() or not reflections_dir.is_dir():
        return []

    all_docs = docs if docs is not None else load_all_summaries(repo_root)
    docs_by_id = {d.video_id: d for d in all_docs if d.video_id}

    reflections: list[MonthlyReflectionDocument] = []
    for md_file in sorted(reflections_dir.glob("*.md"), reverse=True):
        if not MONTH_KEY_RE.match(md_file.stem):
            continue
        parsed = parse_reflection_file(md_file, repo_root, docs_by_video_id=docs_by_id)
        if parsed is not None:
            reflections.append(parsed)

    reflections.sort(key=lambda r: r.month_key, reverse=True)
    return reflections


def write_overview_index_md(repo_root: Path, docs: list[SummaryDocument]) -> Path:
    """Compile a clean Markdown overview listing at INDEX.md grouped by week."""
    reflections = load_all_reflections(repo_root, docs=docs)
    lines: list[str] = [
        "# AI Engineer YouTube Summaries",
        "",
        "Weekly automated transcript summaries & engineering learning points from "
        "[AI Engineer (@aiDotEngineer)](https://www.youtube.com/@aiDotEngineer), "
        "powered by the Gemini API.",
        "",
    ]

    if reflections:
        lines.append("## Monthly Reflections")
        lines.append("")
        for refl in reflections:
            lines.append(
                f"- **[{refl.month_label}: {refl.headline}](./{refl.relative_path})** "
                f"— {refl.talk_count} talks grouped into {len(refl.groups)} themes "
                f"([Slide Deck](https://eitri-edd.github.io/ai-engineer/reflections/{refl.month_key}/))"
            )
        lines.append("")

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

