#!/usr/bin/env python3
"""Create a non-destructive Bible-study project scaffold."""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path


DEFAULT_ROOT = Path.cwd() / "bible-study-projects"


def safe_name(value: str) -> str:
    """Return a readable Windows-safe folder name."""
    value = re.sub(r"[<>:\"/\\|?*]", " ", value)
    value = re.sub(r"\s+", " ", value).strip(" .")
    if not value:
        raise ValueError("The passage or theme must contain a usable folder name.")
    return value[:100]


def write_new(path: Path, content: str) -> None:
    """Write only when the target does not already exist."""
    if not path.exists():
        path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create folders and starter files for a biblical interpretation project."
    )
    parser.add_argument("--passage", required=True, help="Passage, for example John 15:1-8")
    parser.add_argument("--theme", help="Optional short project theme")
    parser.add_argument("--translation", default="KJV")
    parser.add_argument("--author", default="Presenter")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_ROOT)
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Use an existing project folder without replacing any file",
    )
    args = parser.parse_args()

    label = args.passage if not args.theme else f"{args.passage} - {args.theme}"
    project = args.output_root.expanduser().resolve() / safe_name(label)

    if project.exists() and not args.resume:
        parser.error(
            f"Project already exists: {project}. Use --resume to preserve and continue it."
        )

    folders = [
        "01-source-and-research",
        "02-paper",
        "03-inductive-study",
        "04-presentation",
        "05-heygen/video",
        "images",
        "qa",
    ]
    project.mkdir(parents=True, exist_ok=True)
    for folder in folders:
        (project / folder).mkdir(parents=True, exist_ok=True)

    created = date.today().isoformat()
    theme = args.theme or "To be developed from the passage"
    write_new(
        project / "project-brief.md",
        f"""# Project Brief

- Passage: {args.passage}
- Translation: {args.translation}
- Theme: {theme}
- Author/presenter: {args.author}
- Created: {created}
- Paper approval status: Draft

## Audience and duration

To be confirmed. Default presentation duration: 10 minutes.

## Personal life application

Record the author's authentic reflection, action, and desired closing truth here before finalizing the paper.

## Deliverables

- Biblical interpretation paper (.docx)
- Inductive Bible study (.docx)
- PowerPoint with speaker notes (.pptx)
- HeyGen script (.txt and .docx; 5,000 characters maximum)
- YouTube description (.txt), only when requested
""",
    )
    write_new(
        project / "sources.md",
        """# Sources

Record full bibliographic details, links, access dates, and the claims each source supports.

## Scripture

## Lexicons and dictionaries

## Historical, geographical, and cultural sources

## Commentaries and study resources

## Cross-references
""",
    )
    write_new(
        project / "manifest.md",
        f"""# Project Manifest

Canonical source: the approved biblical interpretation paper.

| Artifact | Location | Status |
|---|---|---|
| Research notes | 01-source-and-research | Not started |
| Interpretation paper | 02-paper | Not started |
| Inductive study | 03-inductive-study | Not started |
| PowerPoint | 04-presentation | Not started |
| HeyGen script | 05-heygen | Not started |
| Final video | 05-heygen/video | Not started |
| Images | images | Not started |
| Rendered QA files | qa | Not started |

Project created: {created}
""",
    )

    print(project)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
