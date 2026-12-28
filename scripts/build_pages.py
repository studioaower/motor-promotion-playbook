#!/usr/bin/env python3
"""Build zero-CDN interactive GitHub Pages reader (index.html + .nojekyll) from docs/."""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV_GROUPS = [
    ("总览导航", [
        ("README.md", "首页 · 核心原则与总目录"),
    ]),
    ("01 · 核心概念与黑话词典", [
        ("docs/01-快速扫盲_人话词典/01-Motor到底是干嘛的.md", "01 · Motor 核心定位与三档装法"),
        ("docs/01-快速扫盲_人话词典/02-专业术语与追问解释词典.md", "02 · 专业黑话 & 追问二段式解释"),
        ("docs/01-快速扫盲_人话词典/03-大EP是什么_为什么需要Motor.md", "03 · 大 EP 拆解与切入痛点"),
    ]),
    ("02 · 预期管理与防吹牛红线", [
        ("docs/02-预期管理_防吹牛红线/01-各特性生效前提与零收益禁区.md", "01 · 真机生效前提与零收益禁区"),
        ("docs/02-预期管理_防吹牛红线/02-避坑话术对照表_别给自己挖坑.md", "02 · 挖坑满话 vs 留退路稳妥话"),
    ]),
    ("03 · 分轮次短句沟通剧本", [
        ("docs/03-分轮次沟通剧本/01-未部署局点_找一线5轮聊天法.md", "01 · 未部署局点：找一线 5 轮聊天"),
        ("docs/03-分轮次沟通剧本/02-已部署老局点_4轮回访法.md", "02 · 已部署老局点：4 轮回访增效"),
        ("docs/03-分轮次沟通剧本/03-直接面对客户_3次接触节奏.md", "03 · 直接面对客户：3 次接触节奏"),
    ]),
    ("04 · 客户常见疑问应答库", [
        ("docs/04-客户常见疑问_大白话答法/01-门槛篇_为什么要用_没K8s怎么办.md", "01 · 门槛篇：为啥要用 & 无 K8s"),
        ("docs/04-客户常见疑问_大白话答法/02-性能篇_什么场景真能快_怎么试.md", "02 · 性能篇：生效场景 & 旁路试测"),
        ("docs/04-客户常见疑问_大白话答法/03-稳定篇_坏卡怎么保活_会不会多单点.md", "03 · 稳定篇：大 EP 快恢 & 无单点"),
        ("docs/04-客户常见疑问_大白话答法/04-兼容与运维篇_引擎升级_网关与排障.md", "04 · 兼容运维篇：引擎解耦 & Trace"),
    ]),
    ("05 · 聊前 3 分钟准备单", [
        ("docs/05-聊前3分钟自检单/01-开聊前3分钟摸底核对单.md", "01 · 开聊前 3 分钟必核 4 件事"),
    ]),
]


def slugify(text: str) -> str:
    clean = re.sub(r"<[^>]+>", "", text)
    clean = re.sub(r"[`*_~]", "", clean).strip().lower()
    clean = re.sub(r"[^\w\u4e00-\u9fff\- ]+", "", clean)
    return re.sub(r"\s+", "-", clean)


def inline_md(text: str, current_dir: str) -> str:
    # Escape HTML first
    s = html.escape(text, quote=False)
    # Inline code
    code_spans = []
    def save_code(m):
        code_spans.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{len(code_spans)-1}\x00"
    s = re.sub(r"`([^`]+)`", save_code, s)

    # Links [label](href)
    def repl_link(m):
        label, href = m.group(1), m.group(2)
        if href.startswith(("http://", "https://")):
            return f'<a href="{html.escape(href, True)}" target="_blank" rel="noopener">{label}</a>'
        if href.startswith("#"):
            return f'<a href="{html.escape(href, True)}" class="anchor-link">{label}</a>'
        parts = href.split("#", 1)
        rel_target = os.path.normpath(os.path.join(current_dir, parts[0])).replace("\\", "/")
        anchor = f"#{parts[1]}" if len(parts) > 1 else ""
        return f'<a href="#doc/{rel_target}{anchor}" data-doc="{rel_target}">{label}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)
    # Bold & Italic
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)

    for idx, span in enumerate(code_spans):
        s = s.replace(f"\x00CODE{idx}\x00", span)
    return s


def render_md(md_text: str, rel_path: str):
    current_dir = os.path.dirname(rel_path)
    lines = md_text.splitlines()
    # Skip top/bottom breadcrumb lines in web mode (sidebar + bottom nav replaces them)
    out = []
    toc = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Skip breadcrumb nav bar lines & manual in-page TOC block in web reader
        if (stripped.startswith("🏠 [返回总目录]") or stripped.startswith("⬅️ [上一篇")):
            i += 1
            continue
        if stripped == "**本页目录**":
            i += 1
            while i < n and (lines[i].strip().startswith("- [") or not lines[i].strip()):
                i += 1
            continue

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # closing ```
            raw_code = "\n".join(code_lines)
            escaped_code = html.escape(raw_code)
            out.append(
                '<div class="script-card">'
                '<div class="script-card-bar">'
                '<span class="script-tag">可直接发送话术</span>'
                '<div class="script-actions">'
                '<button class="copy-btn primary" onclick="copyScript(this, true)">一键复制（连贯成段）</button>'
                '<button class="copy-btn" onclick="copyScript(this, false)">原样复制</button>'
                '</div></div>'
                f'<pre><code>{escaped_code}</code></pre>'
                '</div>'
            )
            continue

        # Heading
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            hid = slugify(raw_title)
            rendered_title = inline_md(raw_title, current_dir)
            out.append(f'<h{level} id="{hid}">{rendered_title}</h{level}>')
            if level in (2, 3):
                plain_t = re.sub(r"[`*_~]", "", raw_title)
                toc.append({"level": level, "id": hid, "title": plain_t})
            i += 1
            continue

        # Blockquote / Alert
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            alert_cls = "callout"
            alert_badge = ""
            if bq_lines and re.match(r"^\[!(WARNING|TIP|IMPORTANT|NOTE)\]", bq_lines[0]):
                kind = re.match(r"^\[!(WARNING|TIP|IMPORTANT|NOTE)\]", bq_lines[0]).group(1)
                bq_lines[0] = re.sub(r"^\[!(WARNING|TIP|IMPORTANT|NOTE)\]\s*", "", bq_lines[0])
                if not bq_lines[0]:
                    bq_lines.pop(0)
                labels = {"WARNING": "⚠️ 防翻车警告", "TIP": "💡 实战技巧", "IMPORTANT": "🔥 关键要点", "NOTE": "📌 说明"}
                alert_cls = f"callout callout-{kind.lower()}"
                alert_badge = f'<div class="callout-title">{labels[kind]}</div>'
            body_html = "<br>".join(inline_md(bl, current_dir) for bl in bq_lines if bl != "")
            out.append(f'<div class="{alert_cls}">{alert_badge}<div>{body_html}</div></div>')
            continue

        # List block (unordered or ordered, supports 2-level nesting + inline blockquotes)
        if re.match(r"^(\s*)([-*]|\d+\.)\s+", line):
            list_items = []
            is_ol = bool(re.match(r"^\s*\d+\.\s+", line))
            tag = "ol" if is_ol else "ul"
            while i < n:
                l = lines[i]
                if not l.strip():
                    # Look ahead to see if list continues
                    if i + 1 < n and re.match(r"^(\s*)([-*]|\d+\.)\s+", lines[i + 1]):
                        i += 1
                        continue
                    break
                lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", l)
                if lm:
                    indent = len(lm.group(1))
                    content = inline_md(lm.group(3), current_dir)
                    list_items.append((indent, content, []))
                    i += 1
                elif l.startswith("  ") and list_items:
                    sub = l.strip()
                    if sub.startswith(">"):
                        sub_clean = inline_md(re.sub(r"^>\s?", "", sub), current_dir)
                        list_items[-1][2].append(f'<div class="inline-quote">{sub_clean}</div>')
                    else:
                        list_items[-1][2].append(f'<div class="sub-line">{inline_md(sub, current_dir)}</div>')
                    i += 1
                else:
                    break

            # Render 2-level nested list cleanly
            html_list = [f"<{tag}>"]
            idx = 0
            while idx < len(list_items):
                indent, content, extras = list_items[idx]
                extra_html = "".join(extras)
                children = []
                while idx + 1 < len(list_items) and list_items[idx + 1][0] > indent:
                    idx += 1
                    c_ind, c_cont, c_ext = list_items[idx]
                    children.append(f"<li>{c_cont}{''.join(c_ext)}</li>")
                sub_ul = f"<ul>{''.join(children)}</ul>" if children else ""
                html_list.append(f"<li>{content}{extra_html}{sub_ul}</li>")
                idx += 1
            html_list.append(f"</{tag}>")
            out.append("".join(html_list))
            continue

        # Normal paragraph
        para_lines = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s+|```|---+|>\s*|[-*]\s+|\d+\.\s+)", lines[i].strip()):
            if lines[i].strip().startswith(("🏠 [返回总目录]", "⬅️ [上一篇")):
                break
            para_lines.append(inline_md(lines[i].strip(), current_dir))
            i += 1
        if para_lines:
            out.append(f"<p>{' '.join(para_lines)}</p>")

    return "\n".join(out), toc


def main():
    docs_data = {}
    flat_order = []
    for group_title, items in NAV_GROUPS:
        for rel_path, nav_label in items:
            full = os.path.join(ROOT, rel_path)
            raw = open(full, encoding="utf-8").read()
            rendered_html, toc = render_md(raw, rel_path)
            plain_text = re.sub(r"<[^>]+>", " ", rendered_html)
            plain_text = re.sub(r"\s+", " ", plain_text).strip()
            docs_data[rel_path] = {
                "path": rel_path,
                "group": group_title,
                "label": nav_label,
                "html": rendered_html,
                "toc": toc,
                "search": plain_text,
            }
            flat_order.append(rel_path)

    payload_json = json.dumps({"groups": NAV_GROUPS, "docs": docs_data, "order": flat_order}, ensure_ascii=False)

    page_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MindIE-Motor 局点沟通与客户交流实战手册</title>
<style>
  :root {{
    --bg: #f8fafc;
    --panel: #ffffff;
    --border: #e2e8f0;
    --text: #0f172a;
    --muted: #64748b;
    --brand: #2563eb;
    --brand-soft: #eff6ff;
    --code-bg: #0f172a;
    --code-fg: #f8fafc;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.72;
  }}
  .topbar {{
    position: sticky; top: 0; z-index: 40;
    height: 56px; background: var(--panel); border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 20px;
  }}
  .topbar-title {{ font-weight: 700; font-size: 16px; display: flex; align-items: center; gap: 10px; }}
  .badge {{ font-size: 12px; font-weight: 600; color: var(--brand); background: var(--brand-soft); padding: 2px 8px; border-radius: 999px; }}
  .menu-btn {{ display: none; border: 1px solid var(--border); background: var(--panel); border-radius: 6px; padding: 5px 10px; cursor: pointer; font-size: 14px; }}
  .gh-link {{ font-size: 13px; color: var(--muted); text-decoration: none; border: 1px solid var(--border); padding: 5px 12px; border-radius: 6px; }}
  .gh-link:hover {{ color: var(--brand); border-color: var(--brand); }}

  .layout {{
    display: grid;
    grid-template-columns: 280px minmax(0, 1fr) 230px;
    max-width: 1440px;
    margin: 0 auto;
    min-height: calc(100vh - 56px);
  }}
  .sidebar {{
    background: var(--panel);
    border-right: 1px solid var(--border);
    padding: 16px 12px 40px;
    position: sticky; top: 56px;
    height: calc(100vh - 56px);
    overflow-y: auto;
  }}
  .search-box {{
    width: 100%; padding: 8px 12px; border: 1px solid var(--border);
    border-radius: 8px; font-size: 13px; outline: none; margin-bottom: 12px;
    background: #f1f5f9;
  }}
  .search-box:focus {{ background: #fff; border-color: var(--brand); box-shadow: 0 0 0 3px rgba(37,99,235,0.12); }}
  .search-results {{ margin-bottom: 12px; display: none; }}
  .search-item {{
    display: block; padding: 8px 10px; border-radius: 6px; text-decoration: none;
    color: var(--text); font-size: 12.5px; border: 1px solid var(--border); margin-bottom: 6px; background: #fff;
  }}
  .search-item:hover {{ border-color: var(--brand); }}
  .search-item-title {{ font-weight: 600; color: var(--brand); margin-bottom: 2px; }}
  .search-item-snip {{ color: var(--muted); font-size: 12px; line-height: 1.45; }}

  .nav-group {{ margin-bottom: 16px; }}
  .nav-group-title {{ font-size: 12px; font-weight: 700; color: var(--muted); padding: 4px 10px; letter-spacing: 0.02em; }}
  .nav-link {{
    display: block; padding: 7px 10px; border-radius: 7px; font-size: 13.5px;
    color: #334155; text-decoration: none; margin: 2px 0; line-height: 1.4;
  }}
  .nav-link:hover {{ background: #f1f5f9; color: var(--text); }}
  .nav-link.active {{ background: var(--brand-soft); color: var(--brand); font-weight: 600; }}

  .content-wrap {{ padding: 28px 40px 64px; min-width: 0; }}
  .article-card {{
    background: var(--panel); border: 1px solid var(--border);
    border-radius: 14px; padding: 32px 38px; max-width: 820px; margin: 0 auto;
    box-shadow: 0 1px 2px rgba(15,23,42,0.03);
    overflow-wrap: break-word; word-break: break-word;
  }}
  .article-group-tag {{ font-size: 12px; font-weight: 600; color: var(--brand); margin-bottom: 4px; }}
  h1 {{ font-size: 24px; line-height: 1.35; margin: 4px 0 20px; padding-bottom: 14px; border-bottom: 1px solid var(--border); }}
  h2 {{ font-size: 18.5px; margin: 30px 0 12px; color: #0f172a; scroll-margin-top: 72px; }}
  h3 {{ font-size: 15.5px; margin: 22px 0 8px; color: #1e293b; scroll-margin-top: 72px; }}
  p, li {{ font-size: 15px; color: #1e293b; }}
  ul, ol {{ padding-left: 22px; margin: 10px 0 16px; }}
  li {{ margin-bottom: 7px; }}
  hr {{ border: 0; border-top: 1px solid var(--border); margin: 26px 0; }}
  a {{ color: var(--brand); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}
  code {{
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 13.5px; background: #f1f5f9; color: #be123c;
    padding: 2px 6px; border-radius: 5px;
  }}

  .callout {{
    border-left: 4px solid var(--brand); background: #f8fafc;
    padding: 12px 16px; border-radius: 0 10px 10px 0; margin: 16px 0; font-size: 14.5px;
  }}
  .callout-warning {{ border-left-color: #f59e0b; background: #fffbeb; }}
  .callout-tip {{ border-left-color: #10b981; background: #ecfdf5; }}
  .callout-important {{ border-left-color: #ef4444; background: #fef2f2; }}
  .callout-title {{ font-weight: 700; margin-bottom: 4px; font-size: 13.5px; }}
  .inline-quote {{
    margin-top: 6px; padding: 10px 14px; background: #f8fafc;
    border-left: 3px solid #94a3b8; border-radius: 0 8px 8px 0; font-size: 14px; color: #334155;
  }}

  .script-card {{
    margin: 16px 0 20px; border-radius: 10px; overflow: hidden;
    border: 1px solid #1e293b; background: var(--code-bg);
  }}
  .script-card-bar {{
    display: flex; align-items: center; justify-content: space-between;
    padding: 7px 12px; background: #1e293b; gap: 8px; flex-wrap: wrap;
  }}
  .script-tag {{ font-size: 12px; color: #93c5fd; font-weight: 600; }}
  .script-actions {{ display: flex; gap: 6px; }}
  .copy-btn {{
    border: 1px solid #475569; background: transparent; color: #e2e8f0;
    font-size: 12px; padding: 3px 10px; border-radius: 6px; cursor: pointer;
  }}
  .copy-btn.primary {{ background: var(--brand); border-color: var(--brand); color: #fff; font-weight: 600; }}
  .copy-btn:hover {{ opacity: 0.9; }}
  .script-card pre {{
    margin: 0; padding: 14px 16px; white-space: pre-wrap; word-break: break-word;
    color: var(--code-fg); font-size: 14.5px; line-height: 1.7;
  }}
  .script-card pre code {{ background: transparent; color: inherit; padding: 0; font-size: inherit; }}

  .pager {{
    display: flex; justify-content: space-between; gap: 14px;
    max-width: 820px; margin: 20px auto 0;
  }}
  .pager a {{
    flex: 1; background: var(--panel); border: 1px solid var(--border);
    padding: 12px 16px; border-radius: 10px; font-size: 13.5px; color: var(--text); text-decoration: none;
  }}
  .pager a:hover {{ border-color: var(--brand); color: var(--brand); }}
  .pager-sub {{ font-size: 11.5px; color: var(--muted); display: block; }}

  .toc-pane {{
    padding: 28px 16px; position: sticky; top: 56px;
    height: calc(100vh - 56px); overflow-y: auto;
  }}
  .toc-title {{ font-size: 12px; font-weight: 700; color: var(--muted); margin-bottom: 8px; }}
  .toc-item {{
    display: block; font-size: 12.5px; color: var(--muted); text-decoration: none;
    padding: 4px 0; line-height: 1.4;
  }}
  .toc-item.lvl-3 {{ padding-left: 12px; font-size: 12px; }}
  .toc-item:hover {{ color: var(--brand); }}

  @media (max-width: 1100px) {{
    .layout {{ grid-template-columns: 260px minmax(0, 1fr); }}
    .toc-pane {{ display: none; }}
  }}
  @media (max-width: 780px) {{
    .menu-btn {{ display: inline-block; }}
    .layout {{ grid-template-columns: 1fr; }}
    .sidebar {{
      position: fixed; left: 0; top: 56px; width: 280px; z-index: 50;
      transform: translateX(-100%); transition: transform 0.2s ease;
      box-shadow: 4px 0 20px rgba(0,0,0,0.12);
    }}
    .sidebar.open {{ transform: translateX(0); }}
    .content-wrap {{ padding: 16px 12px 48px; }}
    .article-card {{ padding: 20px 18px; }}
  }}
</style>
</head>
<body>
  <header class="topbar">
    <div class="topbar-title">
      <button class="menu-btn" onclick="document.getElementById('sidebar').classList.toggle('open')">☰ 目录</button>
      <span>MindIE-Motor 局点沟通实战手册</span>
      <span class="badge">分轮次 · 专业黑话+通俗拆解 · 防翻车</span>
    </div>
    <a class="gh-link" href="https://github.com/studioaower/motor-promotion-playbook" target="_blank" rel="noopener">GitHub 源码目录 ↗</a>
  </header>

  <div class="layout">
    <aside class="sidebar" id="sidebar">
      <input type="search" id="searchInput" class="search-box" placeholder="🔍 搜索黑话 / 痛点 / 问答（如：大EP、虚推、K8s）">
      <div id="searchResults" class="search-results"></div>
      <nav id="navTree"></nav>
    </aside>

    <main class="content-wrap">
      <article class="article-card">
        <div class="article-group-tag" id="artGroup"></div>
        <div id="artBody"></div>
      </article>
      <div class="pager" id="pager"></div>
    </main>

    <aside class="toc-pane">
      <div class="toc-title">本页小节导航</div>
      <div id="tocList"></div>
    </aside>
  </div>

<script>
const DATA = {payload_json};

function renderNav(activePath) {{
  const nav = document.getElementById('navTree');
  nav.innerHTML = DATA.groups.map(([gTitle, items]) => `
    <div class="nav-group">
      <div class="nav-group-title">${{gTitle}}</div>
      ${{items.map(([path, label]) => `
        <a class="nav-link ${{path === activePath ? 'active' : ''}}" href="#doc/${{path}}">${{label}}</a>
      `).join('')}}
    </div>
  `).join('');
}}

function showDoc(docPath, anchorId) {{
  const doc = DATA.docs[docPath] || DATA.docs['README.md'];
  const actualPath = doc.path;
  renderNav(actualPath);
  document.getElementById('artGroup').textContent = doc.group;
  document.getElementById('artBody').innerHTML = doc.html;

  const tocEl = document.getElementById('tocList');
  tocEl.innerHTML = doc.toc.length
    ? doc.toc.map(t => `<a class="toc-item lvl-${{t.level}}" href="javascript:void(0)" onclick="scrollToId('${{t.id}}')">${{t.title}}</a>`).join('')
    : '<span style="font-size:12px;color:#94a3b8">无子小节</span>';

  const idx = DATA.order.indexOf(actualPath);
  const prev = idx > 0 ? DATA.docs[DATA.order[idx - 1]] : null;
  const next = idx < DATA.order.length - 1 ? DATA.docs[DATA.order[idx + 1]] : null;
  document.getElementById('pager').innerHTML = `
    ${{prev ? `<a href="#doc/${{prev.path}}"><span class="pager-sub">⬅️ 上一篇</span>${{prev.label}}</a>` : '<div></div>'}}
    ${{next ? `<a href="#doc/${{next.path}}" style="text-align:right"><span class="pager-sub">下一篇 ➡️</span>${{next.label}}</a>` : '<div></div>'}}
  `;

  document.getElementById('sidebar').classList.remove('open');
  if (anchorId) {{
    setTimeout(() => scrollToId(anchorId), 30);
  }} else {{
    window.scrollTo(0, 0);
  }}
}}

function scrollToId(id) {{
  const el = document.getElementById(id);
  if (el) el.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
}}

function parseHash() {{
  const raw = decodeURIComponent(location.hash || '');
  if (!raw.startsWith('#doc/')) {{
    showDoc('README.md', null);
    return;
  }}
  const rest = raw.slice(5);
  const parts = rest.split('#');
  showDoc(parts[0], parts[1] || null);
}}

window.addEventListener('hashchange', parseHash);

document.getElementById('searchInput').addEventListener('input', function(e) {{
  const q = e.target.value.trim().toLowerCase();
  const box = document.getElementById('searchResults');
  if (!q) {{
    box.style.display = 'none';
    box.innerHTML = '';
    return;
  }}
  const hits = [];
  for (const p of DATA.order) {{
    const d = DATA.docs[p];
    const hay = (d.label + ' ' + d.search).toLowerCase();
    const pos = hay.indexOf(q);
    if (pos !== -1) {{
      const start = Math.max(0, d.search.toLowerCase().indexOf(q) - 18);
      const snip = start >= 0 ? d.search.slice(start, start + 64) + '...' : '';
      hits.push(`<a class="search-item" href="#doc/${{p}}"><div class="search-item-title">${{d.label}}</div><div class="search-item-snip">${{snip}}</div></a>`);
    }}
  }}
  box.style.display = 'block';
  box.innerHTML = hits.length ? hits.slice(0, 8).join('') : '<div style="font-size:12px;color:#64748b;padding:6px">未找到匹配内容</div>';
}});

function copyScript(btn, mergeLines) {{
  const code = btn.closest('.script-card').querySelector('code').innerText;
  let out = code;
  if (mergeLines) {{
    out = code.split(/\\n\\s*\\n/).map(p => p.replace(/\\n/g, '')).join('\\n\\n');
  }}
  navigator.clipboard.writeText(out).then(() => {{
    const old = btn.textContent;
    btn.textContent = '✓ 已复制';
    setTimeout(() => btn.textContent = old, 1400);
  }});
}}

parseHash();
</script>
</body>
</html>
"""
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page_html)
    with open(os.path.join(ROOT, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    print(f"Built index.html ({len(page_html)} bytes) with {len(flat_order)} articles.")


if __name__ == "__main__":
    main()
