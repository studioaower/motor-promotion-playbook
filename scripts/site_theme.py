#!/usr/bin/env python3
"""Exact ascend-kv-hub Warm Cream & Terracotta / Obsidian Dark design system & shell."""
import json

CSS = r"""
:root {
  /* Authentic Claude / Anthropic Warm Cream & Terracotta Palette */
  --bg: #FAF9F5;
  --surface: #F2EFE9;
  --surface-2: #EAE5DC;
  --card-bg: #FFFFFF;
  --sidebar-bg: #FAF9F5;

  --log-bg: #1B1A18;
  --log-bar: #252320;
  --log-ink: #EDEAE2;

  --ink: #191918;
  --ink-2: #3D3C38;
  --muted: #6B6860;
  --subtle: #8C887E;

  --border: #E6E2D8;
  --border-soft: #EFECE4;
  --border-strong: #D5CFC2;

  /* Signature Claude Terracotta Accent */
  --accent: #C96442;
  --accent-deep: #AE5233;
  --accent-soft: #F9EAE4;
  --accent-soft-2: rgba(201, 100, 66, 0.08);
  --accent-border: #EBC4B5;

  /* Harmonized Warm Editorial Semantic Surfaces */
  --teal: #2F6F55;     --teal-bg: #EEF6F1;    --teal-bd: #C7E2D4;
  --amber: #9E5B13;    --amber-bg: #FCF4E6;   --amber-bd: #F0D6A8;
  --purple: #6A4C93;   --purple-bg: #F5F1FA;  --purple-bd: #E1D5F2;
  --red: #B8372F;      --red-bg: #FDF1F0;     --red-bd: #F5C7C3;
  --green: #246A49;    --green-bg: #EEF7F2;   --green-bd: #C0E2D0;
  --blue: #C96442;     --blue-bg: #F9EAE4;    --blue-bd: #EBC4B5;
  --gray: #78746B;

  --code-bg: #EFECE4;
  --code-ink: #2A2825;

  --shadow-xs: 0 1px 2px rgba(25, 25, 24, 0.04);
  --shadow-sm: 0 2px 8px rgba(25, 25, 24, 0.05), 0 1px 2px rgba(25, 25, 24, 0.03);
  --shadow-md: 0 8px 24px rgba(201, 100, 66, 0.10), 0 2px 6px rgba(25, 25, 24, 0.05);

  --sans: "Plus Jakarta Sans", "Noto Sans SC", -apple-system, BlinkMacSystemFont, "PingFang SC", sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  --sidebar-w: 282px;
  --toc-w: 236px;
  --header-h: 64px;
}

/* Authentic Claude Warm Obsidian Dark Mode (#21201D + #DF8161) */
html[data-theme="dark"] {
  --bg: #21201D;
  --surface: #2B2A26;
  --surface-2: #34322E;
  --card-bg: #282723;
  --sidebar-bg: #21201D;

  --log-bg: #161513;
  --log-bar: #1F1E1B;
  --log-ink: #EDEAE2;

  --ink: #F2EFE9;
  --ink-2: #D4CFC5;
  --muted: #9F9A90;
  --subtle: #7D786F;

  --border: #36342F;
  --border-soft: #2E2C28;
  --border-strong: #4A4740;

  --accent: #DF8161;
  --accent-deep: #EA987B;
  --accent-soft: rgba(217, 119, 87, 0.16);
  --accent-soft-2: rgba(217, 119, 87, 0.11);
  --accent-border: rgba(217, 119, 87, 0.36);

  --teal: #6CC49D;     --teal-bg: rgba(47, 111, 85, 0.18);    --teal-bd: rgba(108, 196, 157, 0.30);
  --amber: #EBB564;    --amber-bg: rgba(158, 91, 19, 0.20);   --amber-bd: rgba(235, 181, 100, 0.32);
  --purple: #BAA4E0;   --purple-bg: rgba(106, 76, 147, 0.22); --purple-bd: rgba(186, 164, 224, 0.32);
  --red: #F28B82;      --red-bg: rgba(184, 55, 47, 0.20);     --red-bd: rgba(242, 139, 130, 0.34);
  --green: #7CD4A0;    --green-bg: rgba(36, 106, 73, 0.18);   --green-bd: rgba(124, 212, 160, 0.30);
  --blue: #DF8161;     --blue-bg: rgba(217, 119, 87, 0.16);   --blue-bd: rgba(217, 119, 87, 0.34);

  --code-bg: #34322E;
  --code-ink: #EDEAE2;

  --shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.24);
  --shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.28);
  --shadow-md: 0 8px 26px rgba(0, 0, 0, 0.38);
}

* { box-sizing: border-box; scrollbar-width: thin; scrollbar-color: rgba(120, 131, 155, 0.35) transparent; }
::-webkit-scrollbar { width: 7px; height: 7px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(120, 131, 155, 0.35); border-radius: 9999px; }
::-webkit-scrollbar-thumb:hover { background: rgba(120, 131, 155, 0.55); }

html {
  scroll-behavior: smooth;
  font-size: 15.5px;
  font-synthesis: none;
  -webkit-text-size-adjust: 100%;
  max-width: 100%;
  overflow-x: clip;
}
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--sans);
  font-weight: 400;
  line-height: 1.75;
  max-width: 100%;
  overflow-x: clip;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
  transition: background-color 0.18s ease, color 0.18s ease;
}
svg { font-family: var(--sans); }
a { color: var(--accent); text-decoration: none; transition: color 0.12s ease; }
a:hover { color: var(--accent-deep); text-decoration: underline; text-underline-offset: 3px; }
code {
  font-family: var(--mono);
  font-size: 0.85em;
  background: var(--code-bg);
  color: var(--code-ink);
  padding: 2px 6px;
  border-radius: 6px;
}

/* Top Navigation Bar */
.site-header {
  position: fixed; top: 0; left: 0; right: 0; height: var(--header-h); z-index: 90;
  background: color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter: saturate(180%) blur(14px);
  -webkit-backdrop-filter: saturate(180%) blur(14px);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  max-width: 1680px; margin: 0 auto; height: 100%;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
  padding: 0 20px;
}
.header-left { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }
.brand {
  display: inline-flex; align-items: center; gap: 10px;
  font-weight: 700; font-size: 16px; color: var(--ink); text-decoration: none;
  letter-spacing: -0.015em; white-space: nowrap;
}
.brand:hover { text-decoration: none; color: var(--ink); }
.brand-atom { width: 30px; height: 30px; color: var(--accent); flex-shrink: 0; transition: transform 0.35s ease; }
.brand:hover .brand-atom { transform: rotate(22deg); }
.brand-ver {
  font-size: 12px; font-weight: 600; color: var(--muted);
  padding: 2px 9px; border-radius: 999px; background: var(--surface);
  border: 1px solid var(--border);
}

.search-trigger {
  flex: 1; max-width: 440px; min-width: 140px;
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  height: 40px; padding: 0 10px 0 16px;
  background: var(--surface-2); color: var(--muted);
  border: 1px solid transparent; border-radius: 9999px;
  font-family: var(--sans); font-size: 14px; cursor: pointer;
  transition: border-color 0.14s ease, background 0.14s ease;
}
.search-trigger:hover { border-color: var(--border-strong); background: color-mix(in srgb, var(--surface-2) 85%, var(--bg)); }
.st-left { display: flex; align-items: center; gap: 9px; overflow: hidden; white-space: nowrap; }
.st-text { overflow: hidden; text-overflow: ellipsis; }
.st-keys { display: inline-flex; align-items: center; gap: 4px; flex-shrink: 0; }
.kbd {
  font-family: var(--mono); font-size: 11px; font-weight: 600;
  color: var(--muted); background: var(--bg);
  border: 1px solid var(--border); border-radius: 6px;
  padding: 1px 6px; line-height: 1.5;
}

.header-right { display: flex; align-items: center; gap: 4px; font-size: 14px; flex-shrink: 0; }
.header-right a.nav-pill {
  color: var(--ink-2); font-weight: 500; padding: 7px 13px; border-radius: 9999px;
  transition: background 0.14s ease, color 0.14s ease; white-space: nowrap;
}
.header-right a.nav-pill:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.header-right a.nav-pill.is-current { background: var(--accent-soft); color: var(--accent); font-weight: 600; }

.icon-btn {
  width: 40px; height: 40px; border-radius: 9999px;
  border: none; background: transparent; color: var(--ink-2);
  display: inline-flex; align-items: center; justify-content: center;
  cursor: pointer; transition: background 0.14s ease, color 0.14s ease; flex-shrink: 0;
}
.icon-btn:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.menu-btn {
  display: none; width: 40px; height: 40px; padding: 0;
  border: none; background: transparent; color: var(--ink);
  border-radius: 9999px; cursor: pointer; align-items: center; justify-content: center; flex-shrink: 0;
}
.menu-btn:hover { background: var(--surface); }

.sidebar-backdrop {
  display: none; position: fixed; inset: 0; z-index: 80;
  background: rgba(15, 23, 42, 0.45); backdrop-filter: blur(2px);
}
.sidebar-backdrop.open { display: block; }

/* 3-Column Sticky Layout */
.layout {
  max-width: 1680px; margin: 0 auto; padding-top: var(--header-h); min-height: 100vh;
  display: grid; grid-template-columns: var(--sidebar-w) minmax(0, 1fr) var(--toc-w); align-items: start;
}
.sidebar {
  position: sticky; top: var(--header-h); height: calc(100vh - var(--header-h));
  background: var(--sidebar-bg); overflow-y: auto; overscroll-behavior: contain;
  padding: 20px 14px 52px 0;
}
.nav-group { margin-bottom: 16px; padding-bottom: 14px; border-bottom: 1px solid var(--border); }
.nav-group:last-child { border-bottom: none; }
.nav-group-title {
  font-size: 12px; font-weight: 700; color: var(--muted);
  text-transform: uppercase; letter-spacing: 0.05em; padding: 4px 12px 8px 22px;
}
.nav-item {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  padding: 9px 14px 9px 22px; border-radius: 0 16px 16px 0;
  font-size: 13.8px; color: var(--ink-2); font-weight: 500; line-height: 1.4; margin-bottom: 2px;
  transition: background 0.12s ease, color 0.12s ease;
}
.nav-item-l { display: flex; align-items: center; gap: 9px; min-width: 0; }
.nav-num { font-family: var(--mono); font-size: 11px; font-weight: 600; color: var(--subtle); flex-shrink: 0; width: 20px; }
.nav-item:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.nav-item.active { background: var(--accent-soft); color: var(--accent); font-weight: 700; }
.nav-item.active .nav-num { color: var(--accent); font-weight: 700; }

.main-wrap { min-width: 0; width: 100%; max-width: 100%; background: var(--bg); }
.article {
  width: 100%; max-width: 880px; min-width: 0; margin: 0 auto;
  padding: 38px 44px calc(96px + env(safe-area-inset-bottom, 0px));
}
.article > * { max-width: 100%; }

.mobile-toc {
  display: none; margin: 0 0 22px; background: var(--surface);
  border: 1px solid var(--border); border-radius: 14px; overflow: hidden;
}
.mobile-toc > summary {
  list-style: none; cursor: pointer; padding: 12px 16px; min-height: 44px;
  display: flex; align-items: center; justify-content: space-between;
  font-size: 13.5px; font-weight: 700; color: var(--ink);
}
.mobile-toc > summary::-webkit-details-marker { display: none; }
.mobile-toc > summary::after { content: "展开 ⌄"; font-size: 12.5px; color: var(--accent); font-weight: 600; }
.mobile-toc[open] > summary::after { content: "收起 ⌃"; }
.mobile-toc[open] > summary { border-bottom: 1px solid var(--border); }
.mobile-toc ul { list-style: none; margin: 0; padding: 8px 10px 10px; }
.mobile-toc li a { display: block; padding: 8px 10px; border-radius: 10px; font-size: 13.5px; color: var(--ink-2); font-weight: 500; }
.mobile-toc li a:hover { background: var(--accent-soft); color: var(--accent); text-decoration: none; }

.toc {
  position: sticky; top: var(--header-h); height: calc(100vh - var(--header-h));
  padding: 36px 0 40px 14px; overflow-y: auto; overscroll-behavior: contain; font-size: 13px;
}
.toc-title { font-size: 12px; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.05em; padding: 0 14px 10px; }
.toc-list { list-style: none; margin: 0; padding: 0; }
.toc-list li { margin: 0 0 2px; }
.toc-list a {
  display: block; padding: 7px 14px; border-radius: 12px 0 0 12px;
  color: var(--muted); line-height: 1.42; font-weight: 500; transition: background 0.12s ease, color 0.12s ease;
}
.toc-list a:hover { color: var(--ink); background: var(--surface); text-decoration: none; }
.toc-list a.active { background: var(--accent-soft); color: var(--accent); font-weight: 700; }

/* Typography & Hero */
.eyebrow {
  display: inline-flex; align-items: center; gap: 6px;
  font-size: 12.5px; font-weight: 700; color: var(--accent);
  text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 10px;
}
.eyebrow::after { content: "›"; font-size: 15px; opacity: 0.7; }
.article h1 {
  margin: 0 0 18px; font-size: clamp(26px, 3.1vw, 36px); font-weight: 700;
  line-height: 1.26; letter-spacing: -0.02em; color: var(--ink);
}
.lead { font-size: clamp(15.5px, 1.35vw, 17.5px); line-height: 1.75; color: var(--ink); margin: 0 0 26px; }
.article h2 {
  margin: 48px 0 18px; font-size: clamp(20px, 2.1vw, 25px); font-weight: 700;
  letter-spacing: -0.015em; color: var(--ink); line-height: 1.32; scroll-margin-top: 84px;
}
.article h3 { margin: 28px 0 12px; font-size: 17px; font-weight: 700; color: var(--ink); scroll-margin-top: 84px; }
.article p { margin: 0 0 16px; color: var(--ink-2); }
.article ul, .article ol { margin: 0 0 18px; padding-left: 24px; color: var(--ink-2); }
.article li { margin-bottom: 7px; }
strong { font-weight: 600; color: var(--ink); }

/* Chapter Box ("本章核心要点") */
.chapter-box {
  margin: 24px 0 32px; padding: 24px 28px; background: var(--surface);
  border: 1px solid var(--border); border-radius: 16px; box-shadow: var(--shadow-xs);
}
.cb-head {
  display: flex; align-items: center; gap: 10px;
  font-size: 17px; font-weight: 700; color: var(--ink); margin-bottom: 14px;
}
.cb-dot { width: 10px; height: 10px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 4px var(--accent-soft); }
.cb-list {
  list-style: none; margin: 0; padding: 0;
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px 22px;
}
.cb-list li { margin: 0; font-size: 14.3px; color: var(--ink-2); line-height: 1.62; display: flex; align-items: flex-start; gap: 9px; }
.cb-check { flex: 0 0 18px; width: 18px; height: 18px; margin-top: 3px; color: var(--accent); }

/* Callout Notes */
.note {
  margin: 22px 0 26px; padding: 20px 24px;
  background: var(--teal-bg); border: 1px solid var(--teal-bd); border-radius: 16px;
  font-size: 14.6px; line-height: 1.74; color: var(--ink-2);
}
.note .note-title {
  display: flex; align-items: center; gap: 8px;
  font-weight: 700; color: var(--teal); margin-bottom: 8px; font-size: 15.5px;
}
.note .note-title::before {
  content: "TIP"; font-family: var(--mono); font-size: 10.5px; font-weight: 600;
  background: var(--teal); color: #FFFFFF; padding: 2px 8px; border-radius: 999px; letter-spacing: 0.04em;
}
.note.is-warn { background: var(--amber-bg); border-color: var(--amber-bd); }
.note.is-warn .note-title { color: var(--amber); }
.note.is-warn .note-title::before { content: "REDLINE"; background: var(--amber); }
.note.is-danger { background: var(--red-bg); border-color: var(--red-bd); }
.note.is-danger .note-title { color: var(--red); }
.note.is-danger .note-title::before { content: "PITFALL"; background: var(--red); }

/* Metrics Row & Navigation Cards */
.metrics-row { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin: 24px 0 34px; }
.metric-cell {
  padding: 18px; background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
  transition: transform 0.14s ease, border-color 0.14s ease, box-shadow 0.14s ease;
}
.metric-cell:hover { transform: translateY(-2px); border-color: var(--accent-border); box-shadow: var(--shadow-sm); }
.metric-label { font-size: 12px; font-weight: 600; color: var(--muted); margin-bottom: 6px; }
.metric-value { font-size: 20px; font-weight: 700; color: var(--ink); line-height: 1.25; letter-spacing: -0.02em; }
.metric-sub { font-size: 12.2px; color: var(--muted); margin-top: 6px; line-height: 1.5; }

.card-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin: 20px 0 32px; }
.doc-card {
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 22px 24px; border: 1px solid var(--border); border-radius: 16px;
  background: var(--card-bg); color: inherit; text-decoration: none; box-shadow: var(--shadow-xs);
  transition: transform 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}
.doc-card:hover { transform: translateY(-2px); border-color: var(--accent); box-shadow: var(--shadow-md); text-decoration: none; }
.dc-kicker { font-size: 12px; font-weight: 700; color: var(--accent); margin-bottom: 6px; text-transform: uppercase; letter-spacing: 0.03em; }
.dc-title { font-size: 17px; font-weight: 700; color: var(--ink); margin: 0 0 8px; line-height: 1.38; }
.dc-desc { font-size: 14px; color: var(--muted); margin: 0 0 16px; line-height: 1.64; }
.dc-foot { font-size: 13.5px; font-weight: 700; color: var(--accent); display: inline-flex; align-items: center; gap: 5px; }

/* Tables */
.table-wrap {
  width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch;
  margin: 20px 0 28px; border: 1px solid var(--border); border-radius: 16px;
  background: var(--card-bg); box-shadow: var(--shadow-xs);
}
table { width: 100%; border-collapse: collapse; font-size: 13.8px; line-height: 1.65; }
th {
  text-align: left; font-weight: 700; color: var(--ink);
  padding: 13px 16px; border-bottom: 1px solid var(--border);
  background: var(--surface); white-space: nowrap; font-size: 12.8px;
}
td { padding: 13px 16px; border-bottom: 1px solid var(--border-soft); vertical-align: top; color: var(--ink-2); }
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: color-mix(in srgb, var(--surface) 60%, transparent); }

.status { display: inline-flex; align-items: center; gap: 6px; font-size: 12.5px; font-weight: 600; color: var(--ink-2); white-space: nowrap; }
.dot { width: 8px; height: 8px; border-radius: 50%; flex: 0 0 8px; }
.dot-red   { background: var(--red);    box-shadow: 0 0 0 3px var(--red-bg); }
.dot-amber { background: var(--amber);  box-shadow: 0 0 0 3px var(--amber-bg); }
.dot-green { background: var(--green);  box-shadow: 0 0 0 3px var(--green-bg); }
.dot-blue  { background: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
.dot-purple{ background: var(--purple); box-shadow: 0 0 0 3px var(--purple-bg); }

/* SVG Diagram Card */
.diagram {
  margin: 24px 0 30px; padding: 24px;
  border: 1px solid var(--border); border-radius: 16px;
  background: var(--card-bg); box-shadow: var(--shadow-sm);
  overflow-x: auto; -webkit-overflow-scrolling: touch;
}
html[data-theme="dark"] .diagram { background: #FAF9F5; }
html[data-theme="dark"] .diagram figcaption { color: #57534E; border-top-color: #E6E2D8; }
.diagram svg { width: 100%; min-width: 0; height: auto; display: block; }
.diagram figcaption {
  margin-top: 14px; padding-top: 12px; border-top: 1px solid var(--border-soft);
  font-size: 13px; color: var(--muted); line-height: 1.62;
}

/* Dark Obsidian Chat/Script Terminal Cards (.log-block) */
.log-block {
  border: 1px solid #322F2B; border-radius: 16px; overflow: hidden;
  margin: 16px 0 18px; background: var(--log-bg);
  box-shadow: 0 8px 24px rgba(25, 25, 24, 0.12);
}
.log-head {
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  padding: 10px 16px; background: var(--log-bar); border-bottom: 1px solid #36332E;
  color: #D9D4C9; font-size: 12.2px; font-family: var(--sans); font-weight: 600; flex-wrap: wrap;
}
.term-dots { display: inline-flex; align-items: center; gap: 6px; margin-right: 10px; flex-shrink: 0; }
.tdot { width: 10px; height: 10px; border-radius: 50%; background: #4E4A43; }
.tdot.is-r { background: #E06C60; }
.tdot.is-y { background: #E5B567; }
.tdot.is-g { background: #78B892; }
.log-head-l { display: flex; align-items: center; min-width: 0; flex: 1; }
.log-head-r { display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
.copy-btn {
  border: 1px solid #4E4A43; background: rgba(255,255,255,0.06); color: #EDEAE2;
  border-radius: 9999px; padding: 4px 12px; font-size: 11.8px; cursor: pointer;
  font-family: var(--sans); font-weight: 600; white-space: nowrap;
  transition: background 0.14s ease, border-color 0.14s ease;
}
.copy-btn.is-primary { background: #C96442; border-color: #C96442; color: #FFFFFF; }
.copy-btn:hover { background: rgba(217, 119, 87, 0.28); border-color: #DF8161; color: #FFFFFF; }
.copy-btn.is-primary:hover { background: #AE5233; border-color: #AE5233; }

pre.chat-pre {
  margin: 0; padding: 18px 22px;
  font-family: var(--sans); font-size: 15px; line-height: 1.78;
  color: var(--log-ink); white-space: pre-wrap; word-break: break-word;
}
.hl-ok   { color: #7CD4A0; font-weight: 600; }
.hl-err  { color: #F28B82; font-weight: 600; }
.hl-warn { color: #F2C572; font-weight: 600; }
.hl-key  { color: #F0A084; font-weight: 600; border-bottom: 1px dashed rgba(240, 160, 132, 0.55); }

/* Paired Bad (吹牛挖坑) vs Good (专业留退路) Cards */
.log-pair { display: flex; flex-direction: column; gap: 14px; margin: 16px 0 30px; }
.log-case {
  border-radius: 16px; overflow: hidden;
  border: 1px solid var(--border); background: var(--card-bg); box-shadow: var(--shadow-xs);
}
.log-case.is-bad  { border-color: var(--red-bd); }
.log-case.is-good { border-color: var(--green-bd); }
.log-case .log-block { margin: 0; border: none; border-radius: 0; box-shadow: none; }
.lc-pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-family: var(--sans); font-size: 11px; font-weight: 700;
  padding: 2px 9px; border-radius: 9999px; margin-right: 10px; flex-shrink: 0;
}
.log-case.is-bad  .lc-pill { background: var(--red); color: #FFFFFF; }
.log-case.is-good .lc-pill { background: var(--green); color: #FFFFFF; }
.lc-body-quote {
  padding: 16px 20px; font-size: 14.8px; line-height: 1.75; color: var(--ink);
  background: var(--card-bg);
}
.lc-explain {
  padding: 13px 20px; font-size: 13.6px; line-height: 1.68; color: var(--ink-2);
  border-top: 1px solid var(--border);
}
.log-case.is-bad  .lc-explain { background: var(--red-bg); border-top-color: var(--red-bd); }
.log-case.is-good .lc-explain { background: var(--green-bg); border-top-color: var(--green-bd); }
.log-case.is-bad  .lc-explain strong { color: var(--red); }
.log-case.is-good .lc-explain strong { color: var(--green); }

/* Expandable Hierarchical Cards (.bug-card) for Terms & Q&A */
.bug-card {
  border: 1px solid var(--border); border-radius: 16px; background: var(--card-bg);
  margin-bottom: 16px; overflow: hidden; box-shadow: var(--shadow-xs);
  scroll-margin-top: 84px; transition: border-color 0.14s ease, box-shadow 0.14s ease;
}
.bug-card:hover { border-color: var(--border-strong); box-shadow: var(--shadow-sm); }
.bug-card[open] { border-color: var(--accent-border); box-shadow: var(--shadow-sm); }
.bug-card > summary {
  list-style: none; cursor: pointer; padding: 18px 22px; min-height: 56px;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
  background: var(--card-bg); transition: background 0.14s ease;
}
.bug-card > summary::-webkit-details-marker { display: none; }
.bug-card > summary:hover { background: var(--surface); }
.bug-card[open] > summary { background: var(--surface); border-bottom: 1px solid var(--border); }
.bc-sum-main { min-width: 0; flex: 1; }
.bc-top-meta {
  display: flex; align-items: center; flex-wrap: wrap; gap: 8px 12px;
  font-size: 12.4px; color: var(--muted); margin-bottom: 6px;
}
.bc-id {
  font-family: var(--mono); font-weight: 600; color: var(--accent);
  background: var(--accent-soft); padding: 2px 10px; border-radius: 9999px;
}
.bc-title { margin: 0; font-size: 16.2px; font-weight: 700; color: var(--ink); line-height: 1.44; }
.bc-chev {
  flex: 0 0 auto; font-size: 12.8px; font-weight: 700; color: var(--accent);
  background: var(--accent-soft); border-radius: 9999px; padding: 6px 15px;
  transition: background 0.14s ease, color 0.14s ease; white-space: nowrap;
}
.bc-chev::after { content: " ⌄"; }
.bug-card[open] .bc-chev { background: var(--accent); color: #FFFFFF; }
html[data-theme="dark"] .bug-card[open] .bc-chev { color: #191918; }
.bug-card[open] .bc-chev::after { content: " ⌃"; }
.bc-body { padding: 20px 22px 22px; }

/* 2-Col / 3-Col Semantic Explanation Grids */
.bs-trigger {
  background: var(--surface); border: 1px solid var(--border);
  border-left: 3px solid var(--accent); border-radius: 12px;
  padding: 14px 17px; margin-bottom: 12px;
  font-size: 14.2px; line-height: 1.74; color: var(--ink-2);
}
.bs-trigger .bs-head {
  display: flex; align-items: center; justify-content: space-between; gap: 8px;
  font-size: 12.8px; font-weight: 700; color: var(--accent); margin-bottom: 7px;
}
.bs-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-bottom: 12px; }
.tri-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin: 16px 0 22px; }
.tri-box {
  background: var(--card-bg); border: 1px solid var(--border); border-top: 3px solid var(--accent);
  border-radius: 14px; padding: 16px 18px; font-size: 13.8px; line-height: 1.68; color: var(--ink-2);
  box-shadow: var(--shadow-xs);
}
.tri-box strong.tb-title { display: block; font-size: 15px; font-weight: 700; color: var(--ink); margin-bottom: 8px; }
.bs-box {
  border-radius: 12px; padding: 14px 16px; border: 1px solid var(--border);
  background: var(--surface); font-size: 13.8px; line-height: 1.7; color: var(--ink-2);
}
.bs-box.is-impact { background: var(--amber-bg); border-color: var(--amber-bd); }
.bs-box.is-fix    { background: var(--teal-bg);  border-color: var(--teal-bd); }
.bs-box.is-bad    { background: var(--red-bg);   border-color: var(--red-bd); }
.bs-box.is-purple { background: var(--purple-bg);border-color: var(--purple-bd); }
.bs-box .bs-head  { display: block; font-size: 12.8px; font-weight: 700; color: var(--ink); margin-bottom: 6px; }
.bs-box.is-impact .bs-head { color: var(--amber); }
.bs-box.is-fix    .bs-head { color: var(--teal); }
.bs-box.is-bad    .bs-head { color: var(--red); }
.bs-box.is-purple .bs-head { color: var(--purple); }

.sev-pill {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 11.8px; font-weight: 700; line-height: 1.3;
  padding: 2px 9px; border-radius: 9999px; border: 1px solid transparent; white-space: nowrap;
}
.sev-pill.is-p0 { background: var(--red-bg); color: var(--red); border-color: var(--red-bd); }
.sev-pill.is-p1 { background: var(--amber-bg); color: var(--amber); border-color: var(--amber-bd); }
.sev-pill.is-ok { background: var(--teal-bg); color: var(--teal); border-color: var(--teal-bd); }
.sev-pill.is-purple { background: var(--purple-bg); color: var(--purple); border-color: var(--purple-bd); }

/* Lavender DEEP DIVE Follow-up Explanation Drawer (.sub-anatomy) */
.sub-anatomy {
  border: 1px solid var(--purple-bd); border-radius: 14px; background: var(--purple-bg);
  padding: 13px 18px; margin: 10px 0 24px;
}
.sub-anatomy > summary {
  list-style: none; cursor: pointer; display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
  font-size: 13.8px; font-weight: 700; color: var(--purple);
}
.sub-anatomy > summary::-webkit-details-marker { display: none; }
.sub-anatomy > summary::before {
  content: "追问拆解"; font-family: var(--sans); font-size: 11px; font-weight: 700;
  background: var(--purple); color: #FFFFFF; padding: 2px 9px; border-radius: 9999px; flex-shrink: 0;
}
.sub-anatomy[open] > summary { margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px solid var(--purple-bd); }
.sub-anatomy p { margin: 0 0 8px; font-size: 13.8px; color: var(--ink-2); }
.sub-anatomy p:last-child { margin-bottom: 0; }

/* Blind-Spot / Postmortem Cards */
.blind-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin: 18px 0 28px; }
.blind-card {
  display: flex; flex-direction: column; gap: 9px;
  background: var(--card-bg); border: 1px solid var(--border);
  border-top: 3px solid var(--accent); border-radius: 14px;
  padding: 18px 20px; box-shadow: var(--shadow-xs);
}
.blind-card.is-silent { border-top-color: var(--purple); }
.blind-card.is-mock   { border-top-color: var(--red); }
.blind-card.is-scale  { border-top-color: var(--amber); }
.blind-card.is-fault  { border-top-color: var(--teal); }
.blind-eyebrow { font-size: 11.8px; font-weight: 700; letter-spacing: 0.03em; color: var(--accent); text-transform: uppercase; }
.blind-card.is-silent .blind-eyebrow { color: var(--purple); }
.blind-card.is-mock   .blind-eyebrow { color: var(--red); }
.blind-card.is-scale  .blind-eyebrow { color: var(--amber); }
.blind-card.is-fault  .blind-eyebrow { color: var(--teal); }
.blind-title { margin: 0; font-size: 16px; font-weight: 700; color: var(--ink); line-height: 1.4; }
.blind-desc { margin: 0; font-size: 13.8px; line-height: 1.7; color: var(--ink-2); }

/* Pill Filter Tabs */
.tabs { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 16px 0 20px; }
.tab-btn {
  border: 1px solid var(--border); background: var(--surface);
  padding: 7px 15px; min-height: 36px; border-radius: 9999px;
  font-size: 13.2px; font-weight: 600; color: var(--ink-2); cursor: pointer; font-family: var(--sans);
  transition: background 0.14s ease, color 0.14s ease, border-color 0.14s ease;
}
.tab-btn:hover { border-color: var(--accent-border); color: var(--accent); }
.tab-btn.active { background: var(--accent-soft); color: var(--accent); border-color: var(--accent-border); font-weight: 700; }
.tab-panel { display: none; }
.tab-panel.active { display: block; }

/* Interactive Checklist */
.check-card {
  display: flex; align-items: flex-start; gap: 14px;
  padding: 18px 20px; margin-bottom: 12px;
  background: var(--card-bg); border: 1px solid var(--border); border-radius: 16px;
  cursor: pointer; transition: border-color 0.14s ease, background 0.14s ease;
  box-shadow: var(--shadow-xs);
}
.check-card:hover { border-color: var(--accent-border); }
.check-card.done { background: var(--teal-bg); border-color: var(--teal-bd); }
.check-box {
  width: 22px; height: 22px; border-radius: 7px; border: 2px solid var(--border-strong);
  display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 2px;
  color: transparent; background: var(--bg); font-weight: 700; font-size: 13px;
}
.check-card.done .check-box { background: var(--teal); border-color: var(--teal); color: #FFFFFF; }

/* Bottom Prev / Next Chapter Cards */
.pager {
  margin-top: 56px; padding-top: 28px; border-top: 1px solid var(--border);
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px;
}
.pager-card {
  display: block; padding: 18px 22px; border: 1px solid var(--border);
  border-radius: 16px; background: var(--card-bg); color: var(--ink); text-decoration: none;
  transition: border-color 0.14s ease, background 0.14s ease, transform 0.14s ease;
}
.pager-card:hover { border-color: var(--accent); background: var(--accent-soft-2); transform: translateY(-1px); text-decoration: none; }
.pager-card.is-next { text-align: right; }
.pager-dir { display: block; font-size: 12px; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 4px; }
.pager-lbl { font-size: 15.8px; font-weight: 700; color: var(--accent); }

/* ⌘K Search Modal */
.search-modal {
  position: fixed; inset: 0; z-index: 200; background: rgba(15, 23, 42, 0.48);
  backdrop-filter: blur(4px); display: none; align-items: flex-start; justify-content: center;
  padding: min(80px, 10vh) 16px 20px;
}
.search-modal.open { display: flex; }
.sm-dialog {
  width: 100%; max-width: 600px; background: var(--bg); border: 1px solid var(--border);
  border-radius: 16px; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.28); overflow: hidden;
}
.sm-head { display: flex; align-items: center; gap: 10px; padding: 14px 18px; border-bottom: 1px solid var(--border); }
.sm-input { flex: 1; min-width: 0; border: none; outline: none; background: transparent; font-family: var(--sans); font-size: 15.5px; color: var(--ink); }
.sm-results { max-height: 62vh; overflow-y: auto; padding: 10px; }
.sm-item { display: block; padding: 12px 14px; border-radius: 12px; color: var(--ink); text-decoration: none; margin-bottom: 4px; transition: background 0.1s ease; }
.sm-item:hover { background: var(--accent-soft); text-decoration: none; }
.sm-item-t { font-size: 14.5px; font-weight: 700; color: var(--ink); }
.sm-item:hover .sm-item-t { color: var(--accent); }
.sm-item-s { font-size: 12.5px; color: var(--muted); margin-top: 2px; }
.sm-empty { padding: 26px; text-align: center; color: var(--muted); font-size: 14px; }

/* Responsive 5-Tier Breakpoints */
@media (min-width: 1600px) {
  :root { --sidebar-w: 296px; --toc-w: 252px; }
  .article { max-width: 920px; padding: 44px 52px 112px; }
}
@media (max-width: 1220px) {
  :root { --sidebar-w: 252px; }
  .layout { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
  .toc { display: none; }
  .mobile-toc { display: block; }
  .article { padding: 32px 32px 88px; }
  .header-right a.nav-pill { padding: 6px 10px; font-size: 13.2px; }
}
@media (max-width: 960px) {
  .layout { grid-template-columns: minmax(0, 1fr); }
  .menu-btn { display: inline-flex; }
  .header-right a.nav-pill { display: none; }
  .sidebar {
    position: fixed; top: var(--header-h); bottom: 0; left: 0;
    width: min(304px, 84vw); height: calc(100vh - var(--header-h)); z-index: 85;
    transform: translateX(-104%); transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.22); border-right: 1px solid var(--border);
  }
  .sidebar.open { transform: translateX(0); }
  .article { padding: 26px 22px 80px; }
  .metrics-row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .cb-list, .card-grid, .bs-pair, .tri-grid, .blind-grid { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
  :root { --header-h: 58px; }
  html { font-size: 15px; }
  .header-inner { padding: 0 12px; gap: 8px; }
  .brand-ver { display: none; }
  .search-trigger { min-width: 0; flex: 0 0 40px; width: 40px; height: 40px; padding: 0; justify-content: center; margin-left: auto; }
  .search-trigger .st-text, .search-trigger .st-keys { display: none; }
  .article { padding: 18px 15px 72px; }
  .chapter-box, .note { padding: 16px; }
  .pager { grid-template-columns: 1fr; gap: 12px; }
  .pager-card.is-next { text-align: left; }
}
"""

NAV_STRUCTURE = [
    ("入门与作战总览", [
        ("01", "", "作战总览与切入决策树", "home"),
        ("02", "when-to-pitch/", "什么痛点该推 & 双机 A2 分水岭", "home"),
    ]),
    ("一、核心概念与黑话词典", [
        ("03", "positioning/", "Motor 定位与三档装法", "dict"),
        ("04", "jargon-dictionary/", "11 组专业黑话与追问拆解", "dict"),
        ("05", "large-ep/", "大 EP 深度拆解与切入痛点", "dict"),
    ]),
    ("二、预期管理与防吹牛红线", [
        ("06", "anti-hype-premises/", "PPT 跑分真相与零收益禁区", "redline"),
        ("07", "safe-phrasing/", "挖坑满话 vs 留退路稳妥话", "redline"),
    ]),
    ("三、分轮次微信短句剧本", [
        ("08", "chat-new-site/", "未部署局点：找一线 5 轮聊天", "chat"),
        ("09", "chat-existing-site/", "已部署老局点：4 轮回访体检", "chat"),
        ("10", "customer-cadence/", "直接面对客户：3 次接触节奏", "chat"),
    ]),
    ("四、典型局点实战拆解（大白话）", [
        ("11", "proxy-vs-coordinator/", "对比社区 Proxy 与 1 条命令平替", "case"),
        ("12", "case-minimax-4p4d/", "案例一：8 机 4P4D 跑 MiniMax", "case"),
        ("13", "case-dsv4-1p1d/", "案例二：双机 1P1D 平替与推全量", "case"),
    ]),
    ("五、客户高频拷问应答库", [
        ("14", "qa-architecture/", "门槛篇：为啥要用 & 无 K8s", "qa"),
        ("15", "qa-performance/", "性能篇：生效场景 & 旁路试测", "qa"),
        ("16", "qa-reliability/", "稳定篇：大 EP 快恢 & 无单点", "qa"),
        ("17", "qa-ops/", "兼容运维篇：引擎解耦 & Trace", "qa"),
    ]),
    ("六、上会前 3 分钟准备单", [
        ("18", "precall-checklist/", "开聊前 3 分钟必核 4 件事", "check"),
    ]),
]

CHECK_SVG = '<svg class="cb-check" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.9"><circle cx="8" cy="8" r="6.5"/><path d="M5.2 8.2l1.9 1.9 3.7-4"/></svg>'


def chat_terminal(label: str, raw_text: str, highlight_html: str = "") -> str:
    """Dark Obsidian chat script card with dual copy buttons (merge-lines WeChat mode vs raw)."""
    import html as _h
    display = highlight_html if highlight_html else _h.escape(raw_text)
    data_raw = _h.escape(raw_text, quote=True)
    return f"""
    <div class="log-block" data-raw="{data_raw}">
      <div class="log-head">
        <div class="log-head-l">
          <span class="term-dots"><span class="tdot is-r"></span><span class="tdot is-y"></span><span class="tdot is-g"></span></span>
          <span>{label}</span>
        </div>
        <div class="log-head-r">
          <button type="button" class="copy-btn is-primary" onclick="copyChat(this, true)">一键连贯复制发微信</button>
          <button type="button" class="copy-btn" onclick="copyChat(this, false)">按行复制</button>
        </div>
      </div>
      <pre class="chat-pre">{display}</pre>
    </div>"""


def render_page_shell(slug: str, title: str, top_tab: str, toc_items: list, body_html: str, search_index: list) -> str:
    prefix = "./" if slug == "" else "../"
    # Build sidebar HTML & flat list for prev/next
    flat = []
    sidebar_parts = []
    for g_title, items in NAV_STRUCTURE:
        links_html = []
        for num, item_slug, label, _tab in items:
            flat.append((num, item_slug, label))
            active_cls = " active" if item_slug == slug else ""
            href = prefix + item_slug
            links_html.append(
                f'<a class="nav-item{active_cls}" href="{href}">'
                f'<span class="nav-item-l"><span class="nav-num">{num}</span><span>{label}</span></span></a>'
            )
        sidebar_parts.append(f'<div class="nav-group"><div class="nav-group-title">{g_title}</div>{"".join(links_html)}</div>')
    sidebar_html = "".join(sidebar_parts)

    # Pager
    cur_idx = next(i for i, x in enumerate(flat) if x[1] == slug)
    prev_item = flat[cur_idx - 1] if cur_idx > 0 else None
    next_item = flat[cur_idx + 1] if cur_idx < len(flat) - 1 else None
    prev_html = (
        f'<a class="pager-card" href="{prefix}{prev_item[1]}"><span class="pager-dir">上一章 · Ch {prev_item[0]}</span>'
        f'<span class="pager-lbl">← {prev_item[2]}</span></a>'
    ) if prev_item else "<div></div>"
    next_html = (
        f'<a class="pager-card is-next" href="{prefix}{next_item[1]}"><span class="pager-dir">下一章 · Ch {next_item[0]}</span>'
        f'<span class="pager-lbl">{next_item[2]} →</span></a>'
    ) if next_item else "<div></div>"

    # TOC
    toc_li = "".join(f'<li><a href="#{tid}">{tlabel}</a></li>' for tid, tlabel in toc_items)
    mobile_toc = (
        f'<details class="mobile-toc"><summary>本页目录（{len(toc_items)} 节）</summary><ul>{toc_li}</ul></details>'
        if toc_items else ""
    )
    right_toc = f'<aside class="toc"><div class="toc-title">本页目录</div><ul class="toc-list">{toc_li}</ul></aside>'

    top_pills = [
        ("home", "", "总览"),
        ("dict", "jargon-dictionary/", "黑话词典"),
        ("redline", "anti-hype-premises/", "防吹牛红线"),
        ("chat", "chat-new-site/", "分轮次话术"),
        ("case", "case-dsv4-1p1d/", "实战案例"),
        ("qa", "qa-architecture/", "客户问答"),
        ("check", "precall-checklist/", "聊前自检"),
    ]
    top_nav_html = "".join(
        f'<a href="{prefix}{u}" class="nav-pill{" is-current" if k == top_tab else ""}">{lbl}</a>'
        for k, u, lbl in top_pills
    )

    search_json = json.dumps(search_index, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{title} · MindIE-Motor 推广实战手册</title>
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-400.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-500.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-600.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-700.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/400.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/500.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/600.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/700.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/jetbrains-mono@5.0.8/latin-400.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/jetbrains-mono@5.0.8/latin-600.css" />
<script>
(function(){{try{{var t=localStorage.getItem('motor-playbook-theme');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}}})();
</script>
<style>{CSS}</style>
</head>
<body>
<header class="site-header">
  <div class="header-inner">
    <div class="header-left">
      <button class="menu-btn" id="menuBtn" type="button" aria-label="打开导航菜单">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
      <a class="brand" href="{prefix}">
        <svg class="brand-atom" viewBox="-12 -12 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <circle cx="0" cy="0" r="2.2" fill="currentColor"/>
          <g stroke="currentColor" stroke-width="1.25" fill="none">
            <ellipse rx="10" ry="4.2"/>
            <ellipse rx="10" ry="4.2" transform="rotate(60)"/>
            <ellipse rx="10" ry="4.2" transform="rotate(120)"/>
          </g>
        </svg>
        <span>MindIE-Motor</span>
      </a>
      <span class="brand-ver">局点推广手册</span>
    </div>

    <button class="search-trigger" id="openSearchBtn" type="button" aria-label="搜索文档">
      <span class="st-left">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <span class="st-text">搜索黑话、5 轮剧本、防翻车边界、客户问答...</span>
      </span>
      <span class="st-keys"><span class="kbd">⌘</span><span class="kbd">K</span></span>
    </button>

    <nav class="header-right">
      {top_nav_html}
      <a class="icon-btn" href="https://github.com/studioaower/motor-promotion-playbook" target="_blank" rel="noopener" title="查看 GitHub Markdown 目录">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.09 3.29 9.4 7.86 10.92.58.11.79-.25.79-.56v-2.01c-3.2.7-3.88-1.39-3.88-1.39-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.16-1.18 3.16-1.18.63 1.58.24 2.75.12 3.04.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.26 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>
      </a>
      <button class="icon-btn" id="themeToggle" type="button" title="切换浅色/深色主题" aria-label="切换浅色/深色主题">
        <svg id="themeIcon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
      </button>
    </nav>
  </div>
</header>

<div class="sidebar-backdrop" id="sidebarBackdrop"></div>

<div class="layout">
  <aside class="sidebar" id="sidebar">{sidebar_html}</aside>
  <div class="main-wrap">
    <main class="article">
      {mobile_toc}
      {body_html}
      <nav class="pager">{prev_html}{next_html}</nav>
    </main>
  </div>
  {right_toc}
</div>

<div class="search-modal" id="searchModal" role="dialog" aria-modal="true" aria-label="全站检索">
  <div class="sm-dialog">
    <div class="sm-head">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="var(--muted)" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
      <input class="sm-input" id="searchInput" type="text" placeholder="输入关键词，例如 大EP、虚推、Coordinator Only、单轮、HPA、挖坑..." autocomplete="off" />
      <span class="kbd" style="cursor:pointer" id="closeSearchBtn">ESC</span>
    </div>
    <div class="sm-results" id="searchResults"></div>
  </div>
</div>

<script>
(function() {{
  const sb = document.getElementById('sidebar');
  const bd = document.getElementById('sidebarBackdrop');
  const btn = document.getElementById('menuBtn');
  function toggle(force) {{
    const open = typeof force === 'boolean' ? force : !sb.classList.contains('open');
    sb.classList.toggle('open', open);
    bd.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  }}
  if (btn) btn.addEventListener('click', () => toggle());
  if (bd) bd.addEventListener('click', () => toggle(false));
  document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') toggle(false); }});
  if (sb) sb.querySelectorAll('a').forEach(a => a.addEventListener('click', () => toggle(false)));
}})();

(function() {{
  const btn = document.getElementById('themeToggle');
  const ico = document.getElementById('themeIcon');
  const SUN = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>';
  const MOON = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>';
  function syncIcon() {{
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (ico) ico.innerHTML = isDark ? SUN : MOON;
  }}
  syncIcon();
  if (btn) btn.addEventListener('click', () => {{
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (isDark) {{
      document.documentElement.removeAttribute('data-theme');
      try {{ localStorage.setItem('motor-playbook-theme', 'light'); }} catch (e) {{}}
    }} else {{
      document.documentElement.setAttribute('data-theme', 'dark');
      try {{ localStorage.setItem('motor-playbook-theme', 'dark'); }} catch (e) {{}}
    }}
    syncIcon();
  }});
}})();

(function() {{
  const PREFIX = "{prefix}";
  const ITEMS = {search_json};
  const modal = document.getElementById('searchModal');
  const input = document.getElementById('searchInput');
  const box = document.getElementById('searchResults');
  const openBtn = document.getElementById('openSearchBtn');
  const closeBtn = document.getElementById('closeSearchBtn');
  function render(q) {{
    const kw = (q || '').trim().toLowerCase();
    const hits = kw ? ITEMS.filter(x => (x.t + ' ' + x.s).toLowerCase().includes(kw)) : ITEMS.slice(0, 9);
    if (!hits.length) {{
      box.innerHTML = '<div class="sm-empty">未找到匹配内容，可尝试搜索 大EP、虚推、分桶、K8s、单轮、HPA 或防吹牛</div>';
      return;
    }}
    box.innerHTML = hits.map(x =>
      '<a class="sm-item" href="' + PREFIX + x.u + '">' +
        '<div class="sm-item-t">' + x.t + '</div>' +
        '<div class="sm-item-s">' + x.s + '</div>' +
      '</a>'
    ).join('');
  }}
  function openModal() {{ modal.classList.add('open'); render(input.value); setTimeout(() => input.focus(), 20); }}
  function closeModal() {{ modal.classList.remove('open'); }}
  if (openBtn) openBtn.addEventListener('click', openModal);
  if (closeBtn) closeBtn.addEventListener('click', closeModal);
  modal.addEventListener('click', (e) => {{ if (e.target === modal) closeModal(); }});
  input.addEventListener('input', () => render(input.value));
  document.addEventListener('keydown', (e) => {{
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {{ e.preventDefault(); openModal(); }}
    if (e.key === 'Escape' && modal.classList.contains('open')) closeModal();
  }});
}})();

(function() {{
  const links = Array.from(document.querySelectorAll('.toc-list a'));
  if (!links.length) return;
  const targets = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  function update() {{
    let cur = targets[0];
    const y = window.scrollY + 120;
    for (const el of targets) {{ if (el.offsetTop <= y) cur = el; }}
    links.forEach(a => a.classList.toggle('active', cur && a.getAttribute('href') === '#' + cur.id));
  }}
  window.addEventListener('scroll', update, {{ passive: true }});
  update();
}})();

function copyChat(btn, mergeLines) {{
  const block = btn.closest('.log-block');
  const raw = block.getAttribute('data-raw') || block.querySelector('pre').innerText;
  let out = raw.trim();
  if (mergeLines) {{
    out = out.split(/\\n\\s*\\n/).map(p => p.split('\\n').map(s => s.trim()).join('')).join('\\n\\n');
  }}
  navigator.clipboard.writeText(out).then(() => {{
    const old = btn.textContent;
    btn.textContent = '✓ 已复制';
    setTimeout(() => btn.textContent = old, 1400);
  }});
}}

function switchTab(group, targetId, btn) {{
  document.querySelectorAll('[data-tab-group="' + group + '"].tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('[data-panel-group="' + group + '"].tab-panel').forEach(p => p.classList.remove('active'));
  btn.classList.add('active');
  const panel = document.getElementById(targetId);
  if (panel) panel.classList.add('active');
}}

function filterCards(cat, btn) {{
  document.querySelectorAll('.filter-tab').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('[data-cat]').forEach(el => {{
    el.style.display = (cat === 'all' || el.getAttribute('data-cat') === cat) ? '' : 'none';
  }});
}}

function toggleAllDetails(openState) {{
  document.querySelectorAll('details.bug-card').forEach(d => {{ if (d.style.display !== 'none') d.open = openState; }});
}}
</script>
</body>
</html>
"""
