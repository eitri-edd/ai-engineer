"""Unit and integration tests for YouTube discovery, Gemini summarization, storage, and GitHub Pages build."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from ai_engineer_summarizer.models import (
    DiscoveredVideoSchema,
    LearningPoint,
    TimestampHighlight,
    VideoDiscoveryResponse,
    VideoItem,
    VideoSummary,
)
from ai_engineer_summarizer.site_builder import build_site
from ai_engineer_summarizer.storage import (
    find_existing_video_files,
    load_all_summaries,
    write_overview_index_md,
    write_summary_file,
)
from ai_engineer_summarizer.summarizer import (
    DEFAULT_MODEL,
    discover_recent_videos,
    discover_videos_via_gemini,
    summarize_video,
)
from ai_engineer_summarizer.youtube import (
    DEFAULT_CHANNEL_ID,
    extract_video_id,
    parse_rss_feed,
    resolve_channel_id,
    slugify_title,
)

SAMPLE_ATOM_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns:yt="http://www.youtube.com/xml/schemas/2015"
      xmlns:media="http://search.yahoo.com/mrss/"
      xmlns="http://www.w3.org/2005/Atom">
  <title>AI Engineer</title>
  <entry>
    <yt:videoId>DMhL3UD7x5I</yt:videoId>
    <title>When Coding Agents Became an Everyday Tool</title>
    <published>2026-12-27T03:00:30+00:00</published>
    <media:group>
      <media:description>Simon Willison discusses the November 2025 inflection point for coding agents.</media:description>
      <media:thumbnail url="https://i1.ytimg.com/vi/DMhL3UD7x5I/hqdefault.jpg"/>
    </media:group>
  </entry>
  <entry>
    <yt:videoId>CFDid-L4ZOE</yt:videoId>
    <title>Eight Claude Code Sessions, One Conversation</title>
    <published>2026-12-26T15:00:23+00:00</published>
    <media:group>
      <media:description>Lydia Hallie demonstrates orchestrating parallel agent sessions.</media:description>
      <media:thumbnail url="https://i4.ytimg.com/vi/CFDid-L4ZOE/hqdefault.jpg"/>
    </media:group>
  </entry>
  <entry>
    <yt:videoId>ENfIOhcxbWg</yt:videoId>
    <title>Build a Personal Agent with Exa Search</title>
    <published>2026-12-17T14:00:23+00:00</published>
    <media:group>
      <media:description>Older talk outside the 7-day window.</media:description>
      <media:thumbnail url="https://i2.ytimg.com/vi/ENfIOhcxbWg/hqdefault.jpg"/>
    </media:group>
  </entry>
</feed>
"""


def _make_sample_summary() -> VideoSummary:
    return VideoSummary(
        speakers=["Simon Willison (Datasette)"],
        tldr=(
            "Explains why late-2025 frontier coding models crossed the reliability threshold "
            "from autocomplete assistants into everyday autonomous coding agents."
        ),
        learning_points=[
            LearningPoint(
                heading="Verification loops unlock reliable long-horizon coding",
                explanation=(
                    "When coding agents can execute tests, linters, and browser assertions in a tight loop, "
                    "compounding error rates drop sharply compared to single-shot code generation."
                ),
                evidence_timestamp="01:15",
            ),
            LearningPoint(
                heading="Small well-scoped specifications beat sprawling prompts",
                explanation=(
                    "Breaking features into concrete acceptance criteria and explicit file boundaries "
                    "lets agents iterate cleanly without drifting across unrelated modules."
                ),
                evidence_timestamp="04:40",
            ),
            LearningPoint(
                heading="Sandboxed execution makes parallel exploration cheap",
                explanation=(
                    "Running isolated worktrees or disposable containers lets engineers prototype "
                    "multiple implementations concurrently and merge only verified diffs."
                ),
                evidence_timestamp="08:20",
            ),
        ],
        concepts_and_tools=["Coding Agents", "Test-Driven Agent Loops", "Git Worktrees", "LLM Evals"],
        timestamps=[
            TimestampHighlight(
                timestamp="00:00",
                topic="Inflection Point",
                detail="Why November 2025 changed day-to-day software engineering workflows.",
            ),
            TimestampHighlight(
                timestamp="04:40",
                topic="Prompting & Verification",
                detail="Structuring specs and automated test harnesses for coding agents.",
            ),
        ],
        actionable_takeaways=[
            "Pair every agent task with a fast deterministic test or typecheck command.",
            "Keep context focused by scoping tasks to small, reviewable pull requests.",
            "Use isolated branches or sandboxes when running multiple coding sessions in parallel.",
        ],
        tags=["coding-agents", "Developer-Workflow", "evals"],
        transcript_notes="Lightning talk clip from AI Engineer Code Summit.",
    )


class _FakeInteractions:
    def __init__(self, responses: list[object]) -> None:
        self._responses = list(responses)
        self.calls: list[dict[str, object]] = []

    def create(self, **kwargs: object) -> object:
        self.calls.append(kwargs)
        nxt = self._responses.pop(0)
        if isinstance(nxt, Exception):
            raise nxt
        return nxt


class _FakeClient:
    def __init__(self, responses: list[object]) -> None:
        self.interactions = _FakeInteractions(responses)


def test_parse_rss_feed_filters_last_7_days() -> None:
    now = datetime(2026, 12, 27, 12, 0, 0, tzinfo=timezone.utc)
    videos = parse_rss_feed(SAMPLE_ATOM_XML, days=7, now=now)
    assert [v.video_id for v in videos] == ["DMhL3UD7x5I", "CFDid-L4ZOE"]
    assert videos[0].published_date == "2026-12-27"
    assert videos[1].published_date == "2026-12-26"
    assert videos[0].url == "https://www.youtube.com/watch?v=DMhL3UD7x5I"


def test_channel_id_and_video_id_helpers() -> None:
    assert resolve_channel_id("https://www.youtube.com/@aiDotEngineer") == DEFAULT_CHANNEL_ID
    assert resolve_channel_id("@aiDotEngineer") == DEFAULT_CHANNEL_ID
    assert extract_video_id("https://www.youtube.com/watch?v=DMhL3UD7x5I") == "DMhL3UD7x5I"
    assert extract_video_id("https://youtu.be/CFDid-L4ZOE") == "CFDid-L4ZOE"
    assert extract_video_id("not-a-valid-id") is None
    assert slugify_title("When Coding Agents Became an Everyday Tool!") == (
        "when-coding-agents-became-an-everyday-tool"
    )


def test_gemini_discovery_uses_google_search_and_filters_window() -> None:
    now = datetime(2026, 12, 27, 12, 0, 0, tzinfo=timezone.utc)
    payload = VideoDiscoveryResponse(
        videos=[
            DiscoveredVideoSchema(
                video_id="DMhL3UD7x5I",
                title="When Coding Agents Became an Everyday Tool",
                published_date="2026-12-27",
                url="https://www.youtube.com/watch?v=DMhL3UD7x5I",
            ),
            DiscoveredVideoSchema(
                video_id="ENfIOhcxbWg",
                title="Too Old Video",
                published_date="2026-12-10",
                url="https://www.youtube.com/watch?v=ENfIOhcxbWg",
            ),
            DiscoveredVideoSchema(
                video_id="invalid",
                title="Hallucinated ID",
                published_date="2026-12-26",
                url="https://example.com/nope",
            ),
        ]
    )
    client = _FakeClient([SimpleNamespace(output_text=payload.model_dump_json())])
    discovered = discover_videos_via_gemini(client, days=7, model=DEFAULT_MODEL, now=now)

    assert len(discovered) == 1
    assert discovered[0].video_id == "DMhL3UD7x5I"
    assert client.interactions.calls[0]["tools"] == [{"type": "google_search"}]
    assert client.interactions.calls[0]["model"] == DEFAULT_MODEL


def test_summarize_video_tier1_transcript_layer_and_tier2_fallback() -> None:
    video = VideoItem(
        video_id="DMhL3UD7x5I",
        title="When Coding Agents Became an Everyday Tool",
        url="https://www.youtube.com/watch?v=DMhL3UD7x5I",
        published_at=datetime(2026, 12, 27, 3, 0, 30, tzinfo=timezone.utc),
    )
    sample = _make_sample_summary()

    # Tier 1 succeeds immediately
    client1 = _FakeClient([SimpleNamespace(output_text=sample.model_dump_json())])
    res1, method1 = summarize_video(client1, video, model="gemini-helium")
    assert method1 == "gemini-youtube-transcript"
    assert res1.tldr == sample.tldr
    first_input = client1.interactions.calls[0]["input"]
    assert isinstance(first_input, list)
    assert first_input[0]["processing"] == {"type": "static", "content_layers": ["transcript"]}

    # Tier 1 fails -> Tier 2 standard YouTube URI succeeds
    client2 = _FakeClient(
        [
            ValueError("content_layers unsupported for YouTube URI"),
            SimpleNamespace(output_text=sample.model_dump_json()),
        ]
    )
    res2, method2 = summarize_video(client2, video, model="gemini-helium")
    assert method2 == "gemini-youtube-video"
    assert len(res2.learning_points) == 3
    second_input = client2.interactions.calls[1]["input"]
    assert second_input[0] == {"type": "video", "uri": video.url}

    # Tier 1 & Tier 2 fail -> Tier 3 local transcript fallback succeeds
    client3 = _FakeClient(
        [
            RuntimeError("tier1 error"),
            RuntimeError("tier2 error"),
            SimpleNamespace(output_text=sample.model_dump_json()),
        ]
    )
    res3, method3 = summarize_video(
        client3,
        video,
        model="gemini-helium",
        transcript="[00:00] Welcome to AI Engineer Code Summit...",
    )
    assert method3 == "transcript-text-fallback"
    assert "[00:00] Welcome" in str(client3.interactions.calls[2]["input"])


def test_storage_and_site_builder_end_to_end(tmp_path: Path) -> None:
    video1 = VideoItem(
        video_id="DMhL3UD7x5I",
        title="When Coding Agents Became an Everyday Tool",
        url="https://www.youtube.com/watch?v=DMhL3UD7x5I",
        published_at=datetime(2026, 12, 27, 3, 0, 30, tzinfo=timezone.utc),
    )
    video2 = VideoItem(
        video_id="CFDid-L4ZOE",
        title="Eight Claude Code Sessions, One Conversation",
        url="https://www.youtube.com/watch?v=CFDid-L4ZOE",
        published_at=datetime(2026, 12, 26, 15, 0, 23, tzinfo=timezone.utc),
    )
    summary = _make_sample_summary()

    p1 = write_summary_file(tmp_path, video1, summary, model="gemini-helium", method="gemini-youtube-transcript")
    p2 = write_summary_file(tmp_path, video2, summary, model="gemini-helium", method="gemini-youtube-video")

    assert p1 == tmp_path / "2026-12-27" / "when-coding-agents-became-an-everyday-tool.md"
    assert p2 == tmp_path / "2026-12-26" / "eight-claude-code-sessions-one-conversation.md"

    existing = find_existing_video_files(tmp_path)
    assert set(existing.keys()) == {"DMhL3UD7x5I", "CFDid-L4ZOE"}

    docs = load_all_summaries(tmp_path)
    assert len(docs) == 2
    assert docs[0].video_id == "DMhL3UD7x5I"
    assert "developer-workflow" in docs[0].tags

    index_md = write_overview_index_md(tmp_path, docs)
    index_md_text = index_md.read_text(encoding="utf-8")
    assert "2026-12-27/when-coding-agents-became-an-everyday-tool.md" in index_md_text
    assert "2026-12-26/eight-claude-code-sessions-one-conversation.md" in index_md_text

    site_dir = tmp_path / "_site"
    built_docs = build_site(tmp_path, site_dir)
    assert len(built_docs) == 2

    index_html = (site_dir / "index.html").read_text(encoding="utf-8")
    assert "When Coding Agents Became an Everyday Tool" in index_html
    assert "./2026-12-27/when-coding-agents-became-an-everyday-tool/index.html" in index_html
    assert 'meta name="color-scheme" content="light dark"' in index_html

    detail_html = (
        site_dir / "2026-12-27" / "when-coding-agents-became-an-everyday-tool" / "index.html"
    ).read_text(encoding="utf-8")
    assert "Verification loops unlock reliable long-horizon coding" in detail_html
    assert "../../index.html" in detail_html
    assert "&amp;amp;" not in detail_html
    assert (site_dir / "2026-12-27" / "when-coding-agents-became-an-everyday-tool.md").exists()

    assert (site_dir / "assets" / "hero-prism.webp").exists()
    assert (site_dir / "assets" / "optical-core.webp").exists()
    assert "hero-bento" in index_html
    assert "talk-card--navy" in index_html
    assert "talk-card--ice" in index_html
    assert 'fetchpriority="high"' in index_html
    assert 'href="#main-content"' in index_html

    # Main page and detail pages stay focused strictly on derived AI Engineer talk content
    assert "./how-it-works/index.html" in index_html
    assert 'aria-current="page"' in index_html
    for distraction in (
        "Gemini Interactions",
        "3-Tier Synthesis",
        "synthesized every week with Gemini",
        "Optical Index",
        "Sun 09:00 SGT",
        "Built 202",
    ):
        assert distraction not in index_html, f"Unexpected pipeline metadata on main page: {distraction}"

    assert "../../how-it-works/index.html" in detail_html
    assert "Model ·" not in detail_html
    assert "Pipeline ·" not in detail_html
    assert "Gemini Interactions" not in detail_html

    # Dedicated How It Works page holds the visual architecture diagram and extracted provenance metadata
    how_page = site_dir / "how-it-works" / "index.html"
    assert how_page.exists()
    how_html = how_page.read_text(encoding="utf-8")
    assert 'role="img"' in how_html
    assert "AI Engineer Digest Content Derivation Pipeline" in how_html
    assert "YouTube Atom RSS" in how_html
    assert "Gemini Google Search" in how_html
    assert "3-Tier" in how_html
    assert "gemini-youtube-transcript" in how_html
    assert "gemini-youtube-video" in how_html
    assert "gemini-helium" in how_html
    assert "Sun 09:00 SGT" in how_html
    assert "../index.html" in how_html

    catalog = json.loads((site_dir / "summaries.json").read_text(encoding="utf-8"))
    assert catalog["count"] == 2

    feed_root = ET.fromstring((site_dir / "feed.xml").read_text(encoding="utf-8"))
    assert feed_root.tag.endswith("feed")
    assert (site_dir / ".nojekyll").exists()


def test_discover_recent_videos_hybrid_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    now = datetime(2026, 12, 27, 12, 0, 0, tzinfo=timezone.utc)

    def _boom(**kwargs: object) -> list[VideoItem]:
        raise ConnectionError("RSS down")

    monkeypatch.setattr("ai_engineer_summarizer.summarizer.fetch_rss_videos", _boom)

    payload = VideoDiscoveryResponse(
        videos=[
            DiscoveredVideoSchema(
                video_id="CFDid-L4ZOE",
                title="Eight Claude Code Sessions, One Conversation",
                published_date="2026-12-26",
                url="https://www.youtube.com/watch?v=CFDid-L4ZOE",
            )
        ]
    )
    client = _FakeClient([SimpleNamespace(output_text=payload.model_dump_json())])
    videos = discover_recent_videos(days=7, discovery_mode="hybrid", client=client, now=now)
    assert [v.video_id for v in videos] == ["CFDid-L4ZOE"]


def test_cli_defaults_build_into_docs_dir() -> None:
    from ai_engineer_summarizer.cli import build_parser

    parser = build_parser()
    run_args = parser.parse_args(["run"])
    assert run_args.site_dir == "docs"
    assert run_args.no_build_site is False

    build_args = parser.parse_args(["build-site"])
    assert build_args.output_dir == "docs"


def test_api_key_invalid_raises_header_hint() -> None:
    from ai_engineer_summarizer.summarizer import _call_with_retries

    with pytest.raises(RuntimeError, match="x-goog-api-key"):
        _call_with_retries(lambda: (_ for _ in ()).throw(ValueError("API_KEY_INVALID")))


def test_bento_week_layout_packs_complete_12_col_rows() -> None:
    from ai_engineer_summarizer.site_builder import _bento_week_layout

    span_map = {
        "bento-span-12": 12,
        "bento-span-7": 7,
        "bento-span-6": 6,
        "bento-span-5": 5,
        "bento-span-4": 4,
    }
    for total in range(1, 21):
        layout = _bento_week_layout(total)
        assert len(layout) == total
        # Verify every row sums to exactly 12 columns (zero orphan gaps)
        row_sum = 0
        navy_cols = 0
        total_cols = 0
        for span_cls, variant in layout:
            cols = span_map[span_cls]
            row_sum += cols
            total_cols += cols
            if variant == "talk-card--navy":
                navy_cols += cols
            assert row_sum <= 12, f"Row overflow for total={total}: {layout}"
            if row_sum == 12:
                row_sum = 0
        assert row_sum == 0, f"Incomplete final row for total={total}: {layout}"
        if total >= 3:
            ratio = navy_cols / total_cols
            assert 0.25 <= ratio <= 0.38, f"Unexpected navy ratio {ratio:.2f} for total={total}"


def test_monthly_reflection_generation_storage_and_slide_deck(tmp_path: Path) -> None:
    from ai_engineer_summarizer.cli import _previous_calendar_month, build_parser
    from ai_engineer_summarizer.models import (
        MonthlyReflectionSchema,
        PlaybookAction,
        ReflectionGroup,
        ReflectionMacroShift,
        ReflectionStat,
        ReflectionTalkItem,
    )
    from ai_engineer_summarizer.storage import (
        load_all_reflections,
        load_summaries_for_month,
        write_reflection_file,
    )
    from ai_engineer_summarizer.summarizer import generate_monthly_reflection

    video1 = VideoItem(
        video_id="DMhL3UD7x5I",
        title="When Coding Agents Became an Everyday Tool",
        url="https://www.youtube.com/watch?v=DMhL3UD7x5I",
        published_at=datetime(2026, 12, 27, 3, 0, 30, tzinfo=timezone.utc),
    )
    video2 = VideoItem(
        video_id="CFDid-L4ZOE",
        title="Eight Claude Code Sessions, One Conversation",
        url="https://www.youtube.com/watch?v=CFDid-L4ZOE",
        published_at=datetime(2026, 12, 26, 15, 0, 23, tzinfo=timezone.utc),
    )
    summary = _make_sample_summary()
    write_summary_file(tmp_path, video1, summary, model="gemini-helium", method="gemini-youtube-transcript")
    write_summary_file(tmp_path, video2, summary, model="gemini-helium", method="gemini-youtube-video")

    dec_docs = load_summaries_for_month(tmp_path, "2026-12")
    assert len(dec_docs) == 2

    # Simulate Gemini returning only video1 to verify deterministic 100% coverage backfill for video2
    payload = MonthlyReflectionSchema(
        headline="Coding Agents Enter Everyday Production",
        subtitle="December marked the shift from solo experiments to orchestrated coding agents.",
        macro_shifts=[
            ReflectionMacroShift(title="Reliability Threshold Crossed", detail="Small model improvements unlocked daily use."),
            ReflectionMacroShift(title="Single Orchestrators Win", detail="One orchestrator eliminates juggling parallel tabs."),
            ReflectionMacroShift(title="Verification Drives Quality", detail="Fast test loops reduce compounding errors."),
        ],
        groups=[
            ReflectionGroup(
                id="products",
                name="Products & Launches",
                tagline="New harnesses and tooling.",
                key_takeaways=["Harnesses matured rapidly.", "Verification built in."],
                metrics=[ReflectionStat(value="2", label="Talks reviewed", source="AI Engineer")],
                spotlight_items=["Claude Code", "Codex"],
                talks=[
                    ReflectionTalkItem(
                        video_id="DMhL3UD7x5I",
                        title="When Coding Agents Became an Everyday Tool",
                        published_date="2026-12-27",
                        speakers="Simon Willison",
                        key_learning="Incremental model gains flipped coding agents into daily drivers.",
                        highlight_tag="Inflection Point",
                    )
                ],
            ),
            ReflectionGroup(
                id="agentic-coding",
                name="Agentic Coding",
                tagline="Practical coding workflows.",
                key_takeaways=["Scoped specs beat giant prompts.", "Sandboxes enable parallelism."],
                talks=[
                    ReflectionTalkItem(
                        video_id="DMhL3UD7x5I",  # duplicate should be deduplicated
                        title="Duplicate Entry",
                        published_date="2026-12-27",
                        key_learning="Duplicate.",
                    )
                ],
            ),
            ReflectionGroup(
                id="agent-management",
                name="Agent Management",
                tagline="Coordinating multiple sessions.",
                key_takeaways=["Single conversation orchestrates workers.", "Automated verification closes loops."],
                talks=[
                    ReflectionTalkItem(
                        video_id="DMhL3UD7x5I",  # duplicate should be deduplicated; CFDid-L4ZOE backfilled here
                        title="Duplicate Entry 2",
                        published_date="2026-12-27",
                        key_learning="Duplicate 2.",
                    )
                ],
            ),
        ],
        playbook=[
            PlaybookAction(title="Pair Agents With Fast Tests", detail="Run deterministic tests in every loop.", category="Agentic Coding"),
            PlaybookAction(title="Use One Orchestrator", detail="Consolidate parallel sessions.", category="Agent Management"),
            PlaybookAction(title="Scope Specs Narrowly", detail="Define file boundaries upfront.", category="Agentic Coding"),
            PlaybookAction(title="Isolate Worktrees", detail="Run concurrent experiments safely.", category="Infrastructure"),
        ],
    )

    client = _FakeClient([SimpleNamespace(output_text=payload.model_dump_json())])
    generated = generate_monthly_reflection(client, "2026-12", dec_docs, model="gemini-helium")
    covered_ids = [t.video_id for g in generated.groups for t in g.talks]
    assert set(covered_ids) == {"DMhL3UD7x5I", "CFDid-L4ZOE"}
    assert len(covered_ids) == 2

    refl_path = write_reflection_file(tmp_path, "2026-12", generated, dec_docs, model="gemini-helium")
    assert refl_path == tmp_path / "reflections" / "2026-12.md"

    loaded_refls = load_all_reflections(tmp_path)
    assert len(loaded_refls) == 1
    assert loaded_refls[0].month_key == "2026-12"
    assert loaded_refls[0].month_label == "December 2026"

    site_dir = tmp_path / "_site"
    build_site(tmp_path, site_dir)

    index_html = (site_dir / "index.html").read_text(encoding="utf-8")
    assert "./reflections/index.html" in index_html
    assert "./reflections/2026-12/index.html" in index_html
    assert "Coding Agents Enter Everyday Production" in index_html
    assert "reflection-banner" in index_html

    deck_latest = site_dir / "reflections" / "index.html"
    deck_month = site_dir / "reflections" / "2026-12" / "index.html"
    assert deck_latest.exists()
    assert deck_month.exists()
    assert (site_dir / "reflections" / "2026-12.md").exists()

    deck_html = deck_month.read_text(encoding="utf-8")
    assert 'aria-roledescription="carousel"' in deck_html
    assert 'aria-roledescription="slide"' in deck_html
    assert 'id="deck-sorter"' in deck_html
    assert 'id="deck-status"' in deck_html
    assert "../../2026-12-27/when-coding-agents-became-an-everyday-tool/index.html" in deck_html
    assert "../../2026-12-26/eight-claude-code-sessions-one-conversation/index.html" in deck_html

    catalog = json.loads((site_dir / "summaries.json").read_text(encoding="utf-8"))
    assert len(catalog["reflections"]) == 1
    assert catalog["reflections"][0]["month"] == "2026-12"

    # CLI reflect subcommand defaults and previous month helper
    parser = build_parser()
    reflect_args = parser.parse_args(["reflect", "--month", "2026-12"])
    assert reflect_args.month == "2026-12"
    assert reflect_args.site_dir == "docs"
    assert _previous_calendar_month(datetime(2027, 1, 1, 9, 30, tzinfo=timezone.utc)) == "2026-12"
    assert _previous_calendar_month(datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc)) == "2026-11"


def test_december_2026_reflection_covers_all_archived_talks() -> None:
    from ai_engineer_summarizer.storage import load_all_reflections, load_summaries_for_month

    repo_root = Path(__file__).resolve().parent.parent
    dec_docs = load_summaries_for_month(repo_root, "2026-12")
    refls = [r for r in load_all_reflections(repo_root, docs=dec_docs) if r.month_key == "2026-12"]
    assert len(refls) == 1
    refl = refls[0]
    classified_ids = [str(t["video_id"]) for g in refl.groups for t in (g.get("talks") or [])]
    assert len(classified_ids) == len(set(classified_ids)), "Duplicate video_id in reflections/2026-12.md"
    assert set(classified_ids) == {d.video_id for d in dec_docs}
    assert len(refl.groups) >= 4



