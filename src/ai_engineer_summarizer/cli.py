"""Command-line interface for discovering, summarizing, and building GitHub Pages."""

from __future__ import annotations

import argparse
import logging
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from .site_builder import DEFAULT_CHANNEL_URL, DEFAULT_REPO_URL, build_site
from .storage import (
    find_existing_video_files,
    load_all_summaries,
    load_summaries_for_month,
    write_overview_index_md,
    write_reflection_file,
    write_summary_file,
)
from .summarizer import (
    DEFAULT_MODEL,
    create_gemini_client,
    discover_recent_videos,
    generate_monthly_reflection,
    summarize_video,
)


def _previous_calendar_month(now: datetime | None = None) -> str:
    ref = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    if ref.month == 1:
        return f"{ref.year - 1:04d}-12"
    return f"{ref.year:04d}-{ref.month - 1:02d}"


def _configure_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


def _cmd_run(args: argparse.Namespace) -> int:
    logger = logging.getLogger("cli.run")
    repo_root = Path(args.repo_root).resolve()
    model = args.model or os.environ.get("GEMINI_MODEL") or DEFAULT_MODEL

    client = None if args.dry_run and args.discovery_mode == "rss" else create_gemini_client()

    videos = discover_recent_videos(
        channel=args.channel,
        channel_id=args.channel_id,
        days=args.days,
        discovery_mode=args.discovery_mode,
        client=client,
        model=model,
    )

    if not videos:
        logger.info("No videos found for %s in the last %d days.", args.channel, args.days)
        docs = load_all_summaries(repo_root)
        write_overview_index_md(repo_root, docs)
        if not args.no_build_site:
            build_site(
                repo_root,
                Path(args.site_dir).resolve(),
                repo_url=args.repo_url,
                site_url=args.site_url,
                channel_url=args.channel,
                update_index_md=False,
            )
        return 0

    existing = find_existing_video_files(repo_root)
    logger.info("Found %d video(s) in the last %d days (%d already archived).", len(videos), args.days, len(existing))

    created = 0
    skipped = 0
    failed = 0

    for video in videos:
        existing_path = existing.get(video.video_id)
        if existing_path is not None and not args.force:
            logger.info("Skipping already summarized video %s -> %s", video.video_id, existing_path.relative_to(repo_root))
            skipped += 1
            continue

        if args.dry_run:
            logger.info("[dry-run] Would summarize %s (%s) published %s", video.video_id, video.title, video.published_date)
            continue

        assert client is not None
        try:
            summary, method = summarize_video(client, video, model=model)
            out_path = write_summary_file(
                repo_root,
                video,
                summary,
                model=model,
                method=method,
                existing_path=existing_path,
            )
            logger.info("Wrote summary (%s): %s", method, out_path.relative_to(repo_root))
            created += 1
        except Exception as exc:
            logger.error("Failed to summarize %s (%s): %s", video.video_id, video.title, exc)
            failed += 1

    docs = load_all_summaries(repo_root)
    write_overview_index_md(repo_root, docs)

    if not args.no_build_site and not args.dry_run:
        build_site(
            repo_root,
            Path(args.site_dir).resolve(),
            repo_url=args.repo_url,
            site_url=args.site_url,
            channel_url=args.channel,
            update_index_md=False,
        )

    logger.info(
        "Run complete: %d summarized, %d skipped, %d failed (total archive: %d).",
        created,
        skipped,
        failed,
        len(docs),
    )
    return 1 if failed > 0 and created == 0 else 0


def _cmd_reflect(args: argparse.Namespace) -> int:
    logger = logging.getLogger("cli.reflect")
    repo_root = Path(args.repo_root).resolve()
    month_key = args.month or _previous_calendar_month()
    model = args.model or os.environ.get("GEMINI_MODEL") or DEFAULT_MODEL

    docs_in_month = load_summaries_for_month(repo_root, month_key)
    if not docs_in_month:
        logger.warning("No archived talk summaries found for month %s.", month_key)
        return 1

    target = repo_root / "reflections" / f"{month_key}.md"
    if target.exists() and not args.force:
        logger.info("Reflection already exists at %s (pass --force to regenerate).", target.relative_to(repo_root))
    else:
        if args.dry_run:
            logger.info("[dry-run] Would generate monthly reflection for %s from %d talk(s).", month_key, len(docs_in_month))
            return 0
        client = create_gemini_client()
        reflection = generate_monthly_reflection(client, month_key, docs_in_month, model=model)
        out_path = write_reflection_file(
            repo_root,
            month_key,
            reflection,
            docs_in_month,
            model=model,
        )
        logger.info("Wrote monthly reflection: %s (%d talks across %d groups).", out_path.relative_to(repo_root), len(docs_in_month), len(reflection.groups))

    all_docs = load_all_summaries(repo_root)
    write_overview_index_md(repo_root, all_docs)

    if not args.no_build_site:
        build_site(
            repo_root,
            Path(args.site_dir).resolve(),
            repo_url=args.repo_url,
            site_url=args.site_url,
            channel_url=args.channel,
            update_index_md=False,
        )
    return 0


def _cmd_build_site(args: argparse.Namespace) -> int:
    logger = logging.getLogger("cli.build-site")
    repo_root = Path(args.repo_root).resolve()
    output_dir = Path(args.output_dir).resolve()
    docs = build_site(
        repo_root,
        output_dir,
        repo_url=args.repo_url,
        site_url=args.site_url,
        channel_url=args.channel,
        update_index_md=not args.no_index_md,
    )
    logger.info("Built GitHub Pages site at %s with %d summary page(s).", output_dir, len(docs))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-engineer-summarizer",
        description="Weekly YouTube transcript summarizer & monthly reflection deck builder for @aiDotEngineer powered by Gemini API.",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_p = subparsers.add_parser("run", help="Discover recent videos, generate /<date>/<video>.md summaries, and build GitHub Pages in docs/.")
    run_p.add_argument("--channel", default=DEFAULT_CHANNEL_URL, help="YouTube channel URL or @handle.")
    run_p.add_argument("--channel-id", default=None, help="Optional explicit YouTube UC... channel ID.")
    run_p.add_argument("--days", type=int, default=7, help="Lookback window in days (default: 7).")
    run_p.add_argument(
        "--discovery-mode",
        choices=("hybrid", "rss", "gemini"),
        default="hybrid",
        help="How to retrieve recent channel listings (default: hybrid).",
    )
    run_p.add_argument("--model", default=None, help=f"Gemini model ID (default: {DEFAULT_MODEL}).")
    run_p.add_argument("--repo-root", default=".", help="Repository root where /<date>/<video>.md files are written.")
    run_p.add_argument("--force", action="store_true", help="Re-summarize videos even if already archived.")
    run_p.add_argument("--dry-run", action="store_true", help="List matching videos without calling Gemini to summarize.")
    run_p.add_argument("--no-build-site", action="store_true", help="Skip compiling the GitHub Pages site in docs/ after summarizing.")
    run_p.add_argument("--site-dir", default="docs", help="Output directory for the built GitHub Pages site (default: docs).")
    run_p.add_argument("--repo-url", default=DEFAULT_REPO_URL, help="GitHub repository URL for source links.")
    run_p.add_argument("--site-url", default="https://eitri-edd.github.io/ai-engineer", help="Canonical GitHub Pages URL.")
    run_p.set_defaults(func=_cmd_run)

    reflect_p = subparsers.add_parser(
        "reflect",
        help="Synthesize a monthly reflection slide deck (reflections/<YYYY-MM>.md) from archived talks and rebuild docs/.",
    )
    reflect_p.add_argument(
        "--month",
        default=None,
        help="Target month in YYYY-MM format (defaults to previous calendar month in UTC).",
    )
    reflect_p.add_argument("--model", default=None, help=f"Gemini model ID (default: {DEFAULT_MODEL}).")
    reflect_p.add_argument("--repo-root", default=".", help="Repository root containing /<date>/<video>.md folders.")
    reflect_p.add_argument("--force", action="store_true", help="Overwrite an existing reflections/<YYYY-MM>.md file.")
    reflect_p.add_argument("--dry-run", action="store_true", help="Check talk count without calling Gemini.")
    reflect_p.add_argument("--no-build-site", action="store_true", help="Skip compiling docs/ after writing reflection.")
    reflect_p.add_argument("--site-dir", default="docs", help="Output directory for the built GitHub Pages site (default: docs).")
    reflect_p.add_argument("--repo-url", default=DEFAULT_REPO_URL, help="GitHub repository URL for source links.")
    reflect_p.add_argument("--site-url", default="https://eitri-edd.github.io/ai-engineer", help="Canonical GitHub Pages URL.")
    reflect_p.add_argument("--channel", default=DEFAULT_CHANNEL_URL, help="YouTube channel URL.")
    reflect_p.set_defaults(func=_cmd_reflect)

    build_p = subparsers.add_parser("build-site", help="Compile all /<date>/<video>.md summaries and reflections into GitHub Pages HTML.")
    build_p.add_argument("--repo-root", default=".", help="Repository root containing /<date>/<video>.md folders.")
    build_p.add_argument("--output-dir", default="docs", help="Output directory for generated HTML site (default: docs).")
    build_p.add_argument("--repo-url", default=DEFAULT_REPO_URL, help="GitHub repository URL for links.")
    build_p.add_argument("--site-url", default="https://eitri-edd.github.io/ai-engineer", help="Canonical GitHub Pages URL.")
    build_p.add_argument("--channel", default=DEFAULT_CHANNEL_URL, help="YouTube channel URL.")
    build_p.add_argument("--no-index-md", action="store_true", help="Skip regenerating root INDEX.md.")
    build_p.set_defaults(func=_cmd_build_site)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    _configure_logging(args.verbose)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
