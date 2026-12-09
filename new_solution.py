"""Scaffold a new topic-organized LeetCode solution without overwriting existing files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

VALID_TOPICS = [
    "Arrays",
    "Strings",
    "Hashing",
    "Binary-Search",
    "Linked-List",
    "Stack-Queue",
    "Trees",
    "Graphs",
    "Dynamic-Programming",
    "Greedy",
]

EXT_BY_LANG = {
    "python": "py",
    "c": "c",
}


def slugify(text: str) -> str:
    """Convert a problem title into a clean lowercase hyphenated slug."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return cleaned or "problem"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new LeetCode solution scaffold.")
    parser.add_argument("--topic", required=True, choices=VALID_TOPICS)
    parser.add_argument("--id", required=True, type=int, help="LeetCode problem number")
    parser.add_argument("--title", required=True, help="Problem title")
    parser.add_argument("--link", required=True, help="Full LeetCode problem URL")
    parser.add_argument("--lang", default="python", choices=sorted(EXT_BY_LANG))
    parser.add_argument("--difficulty", default="Easy", choices=["Easy", "Medium", "Hard"])
    args = parser.parse_args()

    folder_name = f"{args.id:04d}-{slugify(args.title)}"
    target_dir = Path(args.topic) / folder_name
    if target_dir.exists():
        print(f"ERROR: {target_dir} already exists. Refusing to overwrite.")
        return 1

    target_dir.mkdir(parents=True, exist_ok=False)
    ext = EXT_BY_LANG[args.lang]
    solution_file = target_dir / f"solution.{ext}"
    readme_file = target_dir / "README.md"

    if args.lang == "python":
        solution_file.write_text(
            f'"""LeetCode {args.id}: {args.title}\n{args.link}\n"""\n\n\n'
            "def solve():\n    pass\n",
            encoding="utf-8",
        )
    else:
        solution_file.write_text(
            f"/*\n * LeetCode {args.id}: {args.title}\n * {args.link}\n */\n\n"
            "#include <stdio.h>\n\nint main(void) {\n    return 0;\n}\n",
            encoding="utf-8",
        )

    readme_file.write_text(
        f"# {args.id}. {args.title}\n\n"
        f"- **Problem Link:** {args.link}\n"
        f"- **Difficulty:** {args.difficulty}\n"
        f"- **Topic:** {args.topic}\n"
        f"- **Language:** {args.lang.capitalize()}\n\n"
        "## Approach\n\n"
        "Explain your accepted approach here.\n\n"
        "## Complexity Analysis\n\n"
        "- **Time Complexity:** O(?)\n"
        "- **Space Complexity:** O(?)\n",
        encoding="utf-8",
    )

    print(f"Created {target_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
