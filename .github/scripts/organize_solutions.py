"""Automatically move root-level LeetHub problem folders into topic directories."""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import sys
import urllib.error
import urllib.request

PROBLEM_DIR_RE = re.compile(r"^\d{4}-([a-z0-9-]+)$")

# Priority-ordered mapping from LeetCode topicTags to repository topic folders.
TAG_PRIORITY: list[tuple[str, str]] = [
    ("Dynamic Programming", "Dynamic-Programming"),
    ("Graph", "Graphs"),
    ("Topological Sort", "Graphs"),
    ("Union Find", "Graphs"),
    ("Shortest Path", "Graphs"),
    ("Tree", "Trees"),
    ("Binary Tree", "Trees"),
    ("Binary Search Tree", "Trees"),
    ("Trie", "Trees"),
    ("Linked List", "Linked-List"),
    ("Doubly-Linked List", "Linked-List"),
    ("Stack", "Stack-Queue"),
    ("Monotonic Stack", "Stack-Queue"),
    ("Queue", "Stack-Queue"),
    ("Heap (Priority Queue)", "Stack-Queue"),
    ("Binary Search", "Binary-Search"),
    ("Greedy", "Greedy"),
    ("Hash Table", "Hashing"),
    ("String", "Strings"),
    ("Array", "Arrays"),
    ("Two Pointers", "Arrays"),
    ("Sliding Window", "Arrays"),
    ("Sorting", "Arrays"),
    ("Matrix", "Arrays"),
]


def fetch_topic_tags(title_slug: str) -> list[str]:
    """Query LeetCode public GraphQL API for a problem's topic tags."""
    query = (
        "query getQuestionTags($titleSlug: String!) { "
        "question(titleSlug: $titleSlug) { topicTags { name } } }"
    )
    payload = json.dumps({"query": query, "variables": {"titleSlug": title_slug}}).encode("utf-8")
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "anapviraj-ai-leetcode-organizer",
            "Referer": "https://leetcode.com",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        tags = data.get("data", {}).get("question", {}).get("topicTags", [])
        return [t["name"] for t in tags if "name" in t]
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, TypeError) as exc:
        print(f"WARNING: Could not fetch tags for {title_slug}: {exc}", file=sys.stderr)
        return []


def pick_topic_folder(tags: list[str]) -> str | None:
    tag_set = set(tags)
    for lc_tag, folder in TAG_PRIORITY:
        if lc_tag in tag_set:
            return folder
    return "Arrays" if tags else None


def main() -> int:
    root = Path(".")
    moved = 0

    for item in sorted(root.iterdir()):
        if not item.is_dir():
            continue
        match = PROBLEM_DIR_RE.match(item.name)
        if not match:
            continue

        slug = match.group(1)
        tags = fetch_topic_tags(slug)
        topic_folder = pick_topic_folder(tags)
        if not topic_folder:
            print(f"Skipping {item.name}: could not determine topic.")
            continue

        dest_parent = root / topic_folder
        dest_parent.mkdir(parents=True, exist_ok=True)
        dest = dest_parent / item.name
        if dest.exists():
            print(f"Skipping {item.name}: {dest} already exists.")
            continue

        shutil.move(str(item), str(dest))
        print(f"Moved {item.name} -> {dest} (tags: {', '.join(tags)})")
        moved += 1

    print(f"Organized {moved} problem folder(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
