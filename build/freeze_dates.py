# -*- coding: utf-8 -*-
"""
ONE-TIME helper: write each article's current publish/modified dates into its
front matter, so the dates stay fixed when articles are added or removed.
(Before this, dates were computed from each file's position in the folder.)

Usage:  python build/freeze_dates.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
files = sorted((ROOT / "content" / "articles").glob("*.md"))
changed = 0
for idx, f in enumerate(files):
    text = f.read_text(encoding="utf-8")
    if re.search(r"^date_published:", text, re.M):
        continue
    d = build.article_dates(idx)
    head, sep, rest = text.partition("\n---\n")
    if not text.startswith("---\n") or not sep:
        continue
    head += f"\ndate_published: {d['date_published_iso']}\ndate_modified: {d['date_modified_iso']}"
    f.write_text(head + sep + rest, encoding="utf-8", newline="\n")
    changed += 1
print(f"Added dates to {changed} articles")
