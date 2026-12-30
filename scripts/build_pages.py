#!/usr/bin/env python3
"""Build 8-page conversational, strictly tier-separated static site + legacy redirect stubs."""
import os
import re
import shutil
from site_theme import render_page_shell
from site_pages_v2_a import get_pages_a
from site_pages_v2_b import get_pages_b

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, ".dist_gh_pages")

LEGACY_REDIRECTS = {
    "when-to-pitch/": "../triage/",
    "positioning/": "../tiers/",
    "jargon-dictionary/": "../jargon-and-redlines/",
    "large-ep/": "../jargon-and-redlines/#jr-ep",
    "anti-hype-premises/": "../jargon-and-redlines/#jr-red",
    "safe-phrasing/": "../jargon-and-redlines/#jr-red",
    "chat-new-site/": "../chat-scripts/",
    "chat-existing-site/": "../chat-scripts/#tab-old",
    "customer-cadence/": "../chat-scripts/#tab-cust",
    "proxy-vs-coordinator/": "../proxy-replace/",
    "case-minimax-4p4d/": "../cases/#case-minimax",
    "case-dsv4-1p1d/": "../cases/#case-dsv4",
    "qa-architecture/": "../faq/",
    "qa-performance/": "../faq/",
    "qa-reliability/": "../faq/",
    "qa-ops/": "../faq/",
    "precall-checklist/": "../faq/#checklist",
}


def build():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    all_pages = get_pages_a() + get_pages_b()

    search_index = []
    for slug, title, _tab, toc, body in all_pages:
        plain = re.sub(r"<script[\s\S]*?</script>", " ", body)
        plain = re.sub(r"<svg[\s\S]*?</svg>", " ", plain)
        plain = re.sub(r"<[^>]+>", " ", plain)
        plain = re.sub(r"\s+", " ", plain).strip()
        search_index.append({"t": title, "s": plain[:140] + "...", "u": slug})
        for tid, tlabel in toc:
            search_index.append({"t": f"{title} · {tlabel}", "s": tlabel, "u": f"{slug}#{tid}"})

    for slug, title, top_tab, toc, body in all_pages:
        out_dir = os.path.join(DIST, slug) if slug else DIST
        os.makedirs(out_dir, exist_ok=True)
        html_str = render_page_shell(slug, title, top_tab, toc, body, search_index)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html_str)

    for old_slug, target_url in LEGACY_REDIRECTS.items():
        rdir = os.path.join(DIST, old_slug)
        os.makedirs(rdir, exist_ok=True)
        with open(os.path.join(rdir, "index.html"), "w", encoding="utf-8") as f:
            f.write(
                f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"/>'
                f'<meta http-equiv="refresh" content="0; url={target_url}"/>'
                f'<title>跳转中…</title></head>'
                f'<body style="font-family:sans-serif;padding:24px">'
                f'页面已精简升级，正在跳转至新版：<a href="{target_url}">点击立即前往</a>'
                f'<script>location.replace("{target_url}");</script></body></html>'
            )

    with open(os.path.join(DIST, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    print(
        f"Built {len(all_pages)} clean pages + {len(LEGACY_REDIRECTS)} legacy redirects in {DIST} "
        f"({len(search_index)} search entries)."
    )


if __name__ == "__main__":
    build()
