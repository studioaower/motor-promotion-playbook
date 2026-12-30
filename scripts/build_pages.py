#!/usr/bin/env python3
"""Build multi-page ascend-kv-hub-styled static site into dist/ for gh-pages deployment."""
import os
import re
import shutil
from site_theme import render_page_shell
from site_pages_1 import get_pages_1
from site_pages_2 import get_pages_2
from site_pages_cases import get_pages_cases

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, ".dist_gh_pages")


def build():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    all_pages = get_pages_1() + get_pages_2() + get_pages_cases()

    # Build rich search index across all 14 pages & sub-headings
    search_index = []
    for slug, title, _tab, toc, body in all_pages:
        plain = re.sub(r"<script[\s\S]*?</script>", " ", body)
        plain = re.sub(r"<svg[\s\S]*?</svg>", " ", plain)
        plain = re.sub(r"<[^>]+>", " ", plain)
        plain = re.sub(r"\s+", " ", plain).strip()
        search_index.append({
            "t": title,
            "s": plain[:140] + "...",
            "u": slug,
        })
        for tid, tlabel in toc:
            search_index.append({
                "t": f"{title} · {tlabel}",
                "s": tlabel,
                "u": f"{slug}#{tid}",
            })

    for slug, title, top_tab, toc, body in all_pages:
        out_dir = os.path.join(DIST, slug) if slug else DIST
        os.makedirs(out_dir, exist_ok=True)
        html_str = render_page_shell(slug, title, top_tab, toc, body, search_index)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html_str)

    with open(os.path.join(DIST, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    print(f"Successfully generated {len(all_pages)} multi-page chapters in {DIST} ({len(search_index)} search entries).")


if __name__ == "__main__":
    build()
