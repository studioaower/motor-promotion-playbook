#!/usr/bin/env python3
"""ascend-kv-hub Warm Cream & Terracotta / Obsidian Dark theme + Conversational Q&A & Strict Tier Badges."""
import html as _h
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
  --teal: #246A49;     --teal-bg: #EEF7F2;    --teal-bd: #BFE0CE;
  --amber: #9E5B13;    --amber-bg: #FCF4E6;   --amber-bd: #F0D6A8;
  --purple: #6A4C93;   --purple-bg: #F5F1FA;  --purple-bd: #DFD2F2;
  --red: #B8372F;      --red-bg: #FDF1F0;     --red-bd: #F5C7C3;
  --green: #246A49;    --green-bg: #EEF7F2;   --green-bd: #BFE0CE;
  --blue: #255899;     --blue-bg: #EEF4FC;    --blue-bd: #C4D9F4;
  --gray: #6B6860;

  --code-bg: #EFECE4;
  --code-ink: #2A2825;

  --shadow-xs: 0 1px 2px rgba(25, 25, 24, 0.04);
  --shadow-sm: 0 2px 8px rgba(25, 25, 24, 0.05), 0 1px 2px rgba(25, 25, 24, 0.03);
  --shadow-md: 0 8px 24px rgba(201, 100, 66, 0.10), 0 2px 6px rgba(25, 25, 24, 0.05);

  --sans: "Plus Jakarta Sans", "Noto Sans SC", -apple-system, BlinkMacSystemFont, "PingFang SC", sans-serif;
  --mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  --sidebar-w: 274px;
  --toc-w: 224px;
  --header-h: 64px;
}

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

  --teal: #7CD4A0;     --teal-bg: rgba(36, 106, 73, 0.20);    --teal-bd: rgba(124, 212, 160, 0.32);
  --amber: #EBB564;    --amber-bg: rgba(158, 91, 19, 0.22);   --amber-bd: rgba(235, 181, 100, 0.34);
  --purple: #BAA4E0;   --purple-bg: rgba(106, 76, 147, 0.24); --purple-bd: rgba(186, 164, 224, 0.34);
  --red: #F28B82;      --red-bg: rgba(184, 55, 47, 0.22);     --red-bd: rgba(242, 139, 130, 0.34);
  --green: #7CD4A0;    --green-bg: rgba(36, 106, 73, 0.20);   --green-bd: rgba(124, 212, 160, 0.32);
  --blue: #89B8F8;     --blue-bg: rgba(37, 88, 153, 0.26);    --blue-bd: rgba(137, 184, 248, 0.34);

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

html {
  scroll-behavior: smooth; font-size: 15.5px; font-synthesis: none;
  -webkit-text-size-adjust: 100%; max-width: 100%; overflow-x: clip;
}
body {
  margin: 0; background: var(--bg); color: var(--ink);
  font-family: var(--sans); font-weight: 400; line-height: 1.78;
  max-width: 100%; overflow-x: clip;
  -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale;
  transition: background-color 0.18s ease, color 0.18s ease;
}
a { color: var(--accent); text-decoration: none; transition: color 0.12s ease; }
a:hover { color: var(--accent-deep); text-decoration: underline; text-underline-offset: 3px; }
code {
  font-family: var(--mono); font-size: 0.85em;
  background: var(--code-bg); color: var(--code-ink);
  padding: 2px 6px; border-radius: 6px;
}

/* Header */
.site-header {
  position: fixed; top: 0; left: 0; right: 0; height: var(--header-h); z-index: 90;
  background: color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter: saturate(180%) blur(14px); -webkit-backdrop-filter: saturate(180%) blur(14px);
  border-bottom: 1px solid var(--border);
}
.header-inner {
  max-width: 1640px; margin: 0 auto; height: 100%;
  display: flex; align-items: center; justify-content: space-between; gap: 14px; padding: 0 20px;
}
.header-left { display: flex; align-items: center; gap: 10px; flex-shrink: 0; }
.brand {
  display: inline-flex; align-items: center; gap: 9px;
  font-weight: 700; font-size: 16px; color: var(--ink); text-decoration: none; white-space: nowrap;
}
.brand:hover { text-decoration: none; color: var(--ink); }
.brand-atom { width: 28px; height: 28px; color: var(--accent); flex-shrink: 0; }
.brand-ver {
  font-size: 11.5px; font-weight: 600; color: var(--muted);
  padding: 2px 9px; border-radius: 999px; background: var(--surface); border: 1px solid var(--border);
}

.search-trigger {
  flex: 1; max-width: 390px; min-width: 130px;
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  height: 38px; padding: 0 10px 0 14px;
  background: var(--surface-2); color: var(--muted);
  border: 1px solid transparent; border-radius: 9999px;
  font-family: var(--sans); font-size: 13.5px; cursor: pointer;
}
.search-trigger:hover { border-color: var(--border-strong); }
.st-left { display: flex; align-items: center; gap: 8px; overflow: hidden; white-space: nowrap; }
.st-text { overflow: hidden; text-overflow: ellipsis; }
.st-keys { display: inline-flex; align-items: center; gap: 4px; flex-shrink: 0; }
.kbd {
  font-family: var(--mono); font-size: 11px; font-weight: 600;
  color: var(--muted); background: var(--bg); border: 1px solid var(--border);
  border-radius: 6px; padding: 1px 6px; line-height: 1.5;
}

.header-right { display: flex; align-items: center; gap: 3px; font-size: 13.5px; flex-shrink: 0; }
.header-right a.nav-pill {
  color: var(--ink-2); font-weight: 500; padding: 6px 12px; border-radius: 9999px; white-space: nowrap;
}
.header-right a.nav-pill:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.header-right a.nav-pill.is-current { background: var(--accent-soft); color: var(--accent); font-weight: 700; }

.icon-btn {
  width: 38px; height: 38px; border-radius: 9999px; border: none; background: transparent;
  color: var(--ink-2); display: inline-flex; align-items: center; justify-content: center; cursor: pointer;
}
.icon-btn:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.menu-btn {
  display: none; width: 38px; height: 38px; padding: 0; border: none; background: transparent;
  color: var(--ink); border-radius: 9999px; cursor: pointer; align-items: center; justify-content: center;
}
.sidebar-backdrop { display: none; position: fixed; inset: 0; z-index: 80; background: rgba(15,23,42,0.45); backdrop-filter: blur(2px); }
.sidebar-backdrop.open { display: block; }

/* 3-Column Layout */
.layout {
  max-width: 1640px; margin: 0 auto; padding-top: var(--header-h); min-height: 100vh;
  display: grid; grid-template-columns: var(--sidebar-w) minmax(0, 1fr) var(--toc-w); align-items: start;
}
.sidebar {
  position: sticky; top: var(--header-h); height: calc(100vh - var(--header-h));
  background: var(--sidebar-bg); overflow-y: auto; padding: 20px 12px 48px 0;
}
.nav-group { margin-bottom: 14px; padding-bottom: 12px; border-bottom: 1px solid var(--border); }
.nav-group:last-child { border-bottom: none; }
.nav-group-title {
  font-size: 11.5px; font-weight: 700; color: var(--muted);
  letter-spacing: 0.04em; padding: 4px 12px 7px 20px;
}
.nav-item {
  display: flex; align-items: center; gap: 9px;
  padding: 9px 14px 9px 20px; border-radius: 0 14px 14px 0;
  font-size: 13.8px; color: var(--ink-2); font-weight: 500; line-height: 1.4; margin-bottom: 2px;
}
.nav-num { font-family: var(--mono); font-size: 11px; font-weight: 700; color: var(--subtle); width: 20px; flex-shrink: 0; }
.nav-item:hover { background: var(--surface); color: var(--ink); text-decoration: none; }
.nav-item.active { background: var(--accent-soft); color: var(--accent); font-weight: 700; }
.nav-item.active .nav-num { color: var(--accent); }

.sidebar-legend {
  margin: 14px 10px 0 18px; padding: 12px 14px; border-radius: 12px;
  background: var(--surface); border: 1px solid var(--border); font-size: 12px; color: var(--muted); line-height: 1.75;
}
.sidebar-legend strong { display: block; color: var(--ink); margin-bottom: 5px; font-size: 12.2px; }

.main-wrap { min-width: 0; width: 100%; background: var(--bg); }
.article {
  width: 100%; max-width: 860px; margin: 0 auto;
  padding: 34px 40px calc(92px + env(safe-area-inset-bottom, 0px));
}
.article > * { max-width: 100%; }

.mobile-toc { display: none; margin: 0 0 20px; background: var(--surface); border: 1px solid var(--border); border-radius: 14px; overflow: hidden; }
.mobile-toc > summary { list-style: none; cursor: pointer; padding: 12px 16px; display: flex; align-items: center; justify-content: space-between; font-size: 13.5px; font-weight: 700; color: var(--ink); }
.mobile-toc > summary::-webkit-details-marker { display: none; }
.mobile-toc > summary::after { content: "展开 ⌄"; font-size: 12.5px; color: var(--accent); }
.mobile-toc[open] > summary::after { content: "收起 ⌃"; }
.mobile-toc ul { list-style: none; margin: 0; padding: 6px 10px 10px; }
.mobile-toc li a { display: block; padding: 7px 10px; border-radius: 10px; font-size: 13.5px; color: var(--ink-2); }

.toc {
  position: sticky; top: var(--header-h); height: calc(100vh - var(--header-h));
  padding: 34px 0 40px 12px; overflow-y: auto; font-size: 12.8px;
}
.toc-title { font-size: 11.5px; font-weight: 700; color: var(--muted); padding: 0 12px 8px; }
.toc-list { list-style: none; margin: 0; padding: 0; }
.toc-list a { display: block; padding: 6px 12px; border-radius: 10px 0 0 10px; color: var(--muted); line-height: 1.42; font-weight: 500; }
.toc-list a:hover { color: var(--ink); background: var(--surface); text-decoration: none; }
.toc-list a.active { background: var(--accent-soft); color: var(--accent); font-weight: 700; }

/* Typography */
.eyebrow {
  display: inline-flex; align-items: center; gap: 6px;
  font-size: 12.5px; font-weight: 700; color: var(--accent); margin-bottom: 8px;
}
.article h1 { margin: 0 0 14px; font-size: clamp(25px, 3vw, 34px); font-weight: 700; line-height: 1.28; letter-spacing: -0.02em; color: var(--ink); }
.lead { font-size: 16px; line-height: 1.78; color: var(--ink-2); margin: 0 0 22px; }
.article h2 { margin: 42px 0 16px; font-size: clamp(19px, 2vw, 23px); font-weight: 700; color: var(--ink); line-height: 1.34; scroll-margin-top: 84px; }
.article h3 { margin: 24px 0 10px; font-size: 16.5px; font-weight: 700; color: var(--ink); scroll-margin-top: 84px; }
.article p { margin: 0 0 14px; color: var(--ink-2); }
.article ul, .article ol { margin: 0 0 16px; padding-left: 22px; color: var(--ink-2); }
.article li { margin-bottom: 7px; }
strong { font-weight: 700; color: var(--ink); }

/* STRICT TIER BADGES — Core visual cue separating Coordinator Only vs Docker Full vs K8s Full */
.tier-pill {
  display: inline-flex; align-items: center; gap: 4px;
  font-size: 11.8px; font-weight: 700; line-height: 1.35;
  padding: 2px 9px; border-radius: 9999px; border: 1px solid transparent;
  white-space: nowrap; vertical-align: middle;
}
.tier-pill.is-solo     { background: var(--green-bg);  color: var(--green);  border-color: var(--green-bd); }
.tier-pill.is-solo-cfg { background: var(--amber-bg);  color: var(--amber);  border-color: var(--amber-bd); }
.tier-pill.is-docker   { background: var(--accent-soft); color: var(--accent); border-color: var(--accent-border); }
.tier-pill.is-k8s      { background: var(--blue-bg);   color: var(--blue);   border-color: var(--blue-bd); }
.tier-pill.is-none     { background: var(--red-bg);    color: var(--red);    border-color: var(--red-bd); }
.tier-pill.is-purple   { background: var(--purple-bg); color: var(--purple); border-color: var(--purple-bd); }

/* Scope Banner at top of pages */
.scope-banner {
  display: flex; align-items: center; flex-wrap: wrap; gap: 10px;
  margin: 0 0 22px; padding: 13px 18px; border-radius: 14px;
  background: var(--surface); border: 1px solid var(--border); font-size: 13.8px; color: var(--ink-2);
}
.scope-banner.is-solo-scope { background: var(--green-bg); border-color: var(--green-bd); }
.scope-banner.is-docker-scope { background: var(--accent-soft); border-color: var(--accent-border); }

/* Verdict Box ("一句话先给结论" — chat-style clarity) */
.verdict-box {
  margin: 16px 0 26px; padding: 18px 22px; border-radius: 16px;
  background: var(--card-bg); border: 1px solid var(--accent-border);
  border-left: 4px solid var(--accent); box-shadow: var(--shadow-xs);
}
.vb-kicker { font-size: 12px; font-weight: 700; color: var(--accent); margin-bottom: 6px; letter-spacing: 0.02em; }
.vb-main { font-size: 16px; font-weight: 700; color: var(--ink); line-height: 1.55; margin: 0 0 8px; }
.vb-sub { font-size: 14px; color: var(--ink-2); margin: 0; line-height: 1.7; }

/* Conversational Q&A Bubble Card */
.chat-qa {
  border: 1px solid var(--border); border-radius: 16px; background: var(--card-bg);
  margin: 0 0 18px; overflow: hidden; box-shadow: var(--shadow-xs); scroll-margin-top: 84px;
}
.cqa-q {
  padding: 15px 20px; background: var(--surface); border-bottom: 1px solid var(--border);
  display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; flex-wrap: wrap;
}
.cqa-q-text { font-size: 15.8px; font-weight: 700; color: var(--ink); line-height: 1.48; flex: 1; min-width: 220px; }
.cqa-a { padding: 18px 20px; }
.cqa-tldr {
  padding: 12px 15px; border-radius: 12px; background: var(--teal-bg); border: 1px solid var(--teal-bd);
  font-size: 14.5px; color: var(--ink); margin-bottom: 14px; line-height: 1.68;
}
.cqa-tldr strong { color: var(--teal); }
.cqa-warn {
  margin-top: 12px; padding: 11px 14px; border-radius: 11px;
  background: var(--amber-bg); border: 1px solid var(--amber-bd);
  font-size: 13.5px; color: var(--ink-2); line-height: 1.65;
}
.cqa-warn strong { color: var(--amber); }

/* Callout Notes */
.note {
  margin: 18px 0 22px; padding: 17px 20px; border-radius: 14px;
  background: var(--teal-bg); border: 1px solid var(--teal-bd);
  font-size: 14.2px; line-height: 1.72; color: var(--ink-2);
}
.note .note-title { font-weight: 700; color: var(--teal); margin-bottom: 6px; font-size: 14.8px; }
.note.is-warn { background: var(--amber-bg); border-color: var(--amber-bd); }
.note.is-warn .note-title { color: var(--amber); }
.note.is-danger { background: var(--red-bg); border-color: var(--red-bd); }
.note.is-danger .note-title { color: var(--red); }

/* Grids */
.tri-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin: 16px 0 24px; }
.tri-box {
  background: var(--card-bg); border: 1px solid var(--border); border-top: 3px solid var(--accent);
  border-radius: 14px; padding: 16px 18px; font-size: 13.8px; line-height: 1.68; color: var(--ink-2);
  box-shadow: var(--shadow-xs);
}
.tri-box strong.tb-title { display: block; font-size: 15.2px; font-weight: 700; color: var(--ink); margin-bottom: 8px; }

.card-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 16px 0 26px; }
.doc-card {
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 18px 20px; border: 1px solid var(--border); border-radius: 16px;
  background: var(--card-bg); color: inherit; text-decoration: none; box-shadow: var(--shadow-xs);
  transition: transform 0.14s ease, border-color 0.14s ease, box-shadow 0.14s ease;
}
a.doc-card:hover { transform: translateY(-2px); border-color: var(--accent); box-shadow: var(--shadow-md); text-decoration: none; }
.dc-kicker { font-size: 12px; font-weight: 700; color: var(--accent); margin-bottom: 6px; }
.dc-title { font-size: 16.2px; font-weight: 700; color: var(--ink); margin: 0 0 7px; line-height: 1.38; }
.dc-desc { font-size: 13.8px; color: var(--muted); margin: 0 0 12px; line-height: 1.64; }
.dc-foot { font-size: 13.2px; font-weight: 700; color: var(--accent); }

/* Tables */
.table-wrap {
  width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch;
  margin: 16px 0 24px; border: 1px solid var(--border); border-radius: 16px;
  background: var(--card-bg); box-shadow: var(--shadow-xs);
}
table { width: 100%; border-collapse: collapse; font-size: 13.6px; line-height: 1.64; }
th {
  text-align: left; font-weight: 700; color: var(--ink);
  padding: 12px 14px; border-bottom: 1px solid var(--border);
  background: var(--surface); white-space: nowrap; font-size: 12.6px;
}
td { padding: 12px 14px; border-bottom: 1px solid var(--border-soft); vertical-align: top; color: var(--ink-2); }
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: color-mix(in srgb, var(--surface) 55%, transparent); }

/* Dark Obsidian Copyable Script Cards */
.log-block {
  border: 1px solid #322F2B; border-radius: 14px; overflow: hidden;
  margin: 12px 0 16px; background: var(--log-bg); box-shadow: 0 6px 18px rgba(25, 25, 24, 0.12);
}
.log-head {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 9px 14px; background: var(--log-bar); border-bottom: 1px solid #36332E;
  color: #D9D4C9; font-size: 12.2px; font-weight: 600; flex-wrap: wrap;
}
.term-dots { display: inline-flex; align-items: center; gap: 6px; margin-right: 8px; }
.tdot { width: 9px; height: 9px; border-radius: 50%; }
.tdot.is-r { background: #E06C60; } .tdot.is-y { background: #E5B567; } .tdot.is-g { background: #78B892; }
.log-head-l { display: flex; align-items: center; flex: 1; min-width: 0; }
.log-head-r { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
.copy-btn {
  border: 1px solid #4E4A43; background: rgba(255,255,255,0.06); color: #EDEAE2;
  border-radius: 9999px; padding: 3px 11px; font-size: 11.6px; cursor: pointer; font-family: var(--sans); font-weight: 600;
}
.copy-btn.is-primary { background: #C96442; border-color: #C96442; color: #FFFFFF; }
.copy-btn:hover { background: rgba(217, 119, 87, 0.30); border-color: #DF8161; color: #FFFFFF; }
pre.chat-pre {
  margin: 0; padding: 15px 18px;
  font-family: var(--sans); font-size: 14.5px; line-height: 1.76;
  color: var(--log-ink); white-space: pre-wrap; word-break: break-word;
}
pre.chat-pre.is-code { font-family: var(--mono); font-size: 13.2px; line-height: 1.65; }

/* Red vs Green Compare Pair */
.log-pair { display: flex; flex-direction: column; gap: 12px; margin: 14px 0 24px; }
.log-case { border-radius: 14px; overflow: hidden; border: 1px solid var(--border); background: var(--card-bg); }
.log-case.is-bad  { border-color: var(--red-bd); }
.log-case.is-good { border-color: var(--green-bd); }
.log-case .log-block { margin: 0; border: none; border-radius: 0; box-shadow: none; }
.lc-body-quote { padding: 14px 18px; font-size: 14.4px; line-height: 1.72; color: var(--ink); }
.lc-pill {
  display: inline-flex; font-size: 11px; font-weight: 700;
  padding: 2px 9px; border-radius: 9999px; margin-right: 8px;
}
.log-case.is-bad .lc-pill { background: var(--red); color: #FFF; }
.log-case.is-good .lc-pill { background: var(--green); color: #FFF; }
.lc-explain { padding: 11px 18px; font-size: 13.4px; line-height: 1.66; color: var(--ink-2); border-top: 1px solid var(--border); }
.log-case.is-bad .lc-explain { background: var(--red-bg); border-top-color: var(--red-bd); }
.log-case.is-good .lc-explain { background: var(--green-bg); border-top-color: var(--green-bd); }

/* Accordion / Details */
.bug-card {
  border: 1px solid var(--border); border-radius: 14px; background: var(--card-bg);
  margin-bottom: 12px; overflow: hidden; box-shadow: var(--shadow-xs); scroll-margin-top: 84px;
}
.bug-card > summary {
  list-style: none; cursor: pointer; padding: 14px 18px;
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
  background: var(--card-bg);
}
.bug-card > summary::-webkit-details-marker { display: none; }
.bug-card[open] > summary { background: var(--surface); border-bottom: 1px solid var(--border); }
.bc-sum-main { flex: 1; min-width: 0; }
.bc-top-meta { display: flex; align-items: center; flex-wrap: wrap; gap: 7px; margin-bottom: 4px; }
.bc-id { font-family: var(--mono); font-size: 11.8px; font-weight: 700; color: var(--accent); background: var(--accent-soft); padding: 1px 8px; border-radius: 999px; }
.bc-title { margin: 0; font-size: 15.5px; font-weight: 700; color: var(--ink); line-height: 1.42; }
.bc-chev { font-size: 12.2px; font-weight: 700; color: var(--accent); background: var(--accent-soft); border-radius: 999px; padding: 4px 12px; white-space: nowrap; }
.bug-card[open] .bc-chev { background: var(--accent); color: #FFF; }
.bc-body { padding: 16px 18px; }

.bs-pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-top: 10px; }
.bs-box { border-radius: 12px; padding: 13px 15px; border: 1px solid var(--border); background: var(--surface); font-size: 13.6px; line-height: 1.68; color: var(--ink-2); }
.bs-box.is-fix { background: var(--teal-bg); border-color: var(--teal-bd); }
.bs-box.is-purple { background: var(--purple-bg); border-color: var(--purple-bd); }
.bs-box.is-impact { background: var(--amber-bg); border-color: var(--amber-bd); }
.bs-box.is-bad { background: var(--red-bg); border-color: var(--red-bd); }
.bs-head { display: block; font-size: 12.5px; font-weight: 700; margin-bottom: 5px; color: var(--ink); }
.bs-box.is-fix .bs-head { color: var(--teal); }
.bs-box.is-purple .bs-head { color: var(--purple); }
.bs-box.is-impact .bs-head { color: var(--amber); }
.bs-box.is-bad .bs-head { color: var(--red); }

.sub-anatomy { border: 1px solid var(--purple-bd); border-radius: 12px; background: var(--purple-bg); padding: 11px 16px; margin: 10px 0 18px; }
.sub-anatomy > summary { list-style: none; cursor: pointer; font-size: 13.6px; font-weight: 700; color: var(--purple); display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.sub-anatomy > summary::-webkit-details-marker { display: none; }
.sub-anatomy > summary::before { content: "追问怎么答"; font-size: 11px; background: var(--purple); color: #FFF; padding: 1px 8px; border-radius: 999px; }
.sub-anatomy[open] > summary { margin-bottom: 10px; padding-bottom: 8px; border-bottom: 1px solid var(--purple-bd); }
.sub-anatomy p { margin: 0 0 6px; font-size: 13.6px; color: var(--ink-2); }

/* Tabs */
.tabs { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 14px 0 18px; }
.tab-btn {
  border: 1px solid var(--border); background: var(--surface);
  padding: 7px 14px; min-height: 36px; border-radius: 9999px;
  font-size: 13.2px; font-weight: 600; color: var(--ink-2); cursor: pointer; font-family: var(--sans);
}
.tab-btn:hover { border-color: var(--accent-border); color: var(--accent); }
.tab-btn.active { background: var(--accent); color: #FFFFFF; border-color: var(--accent); font-weight: 700; }
.tab-panel { display: none; }
.tab-panel.active { display: block; }

/* Checklist */
.check-card {
  display: flex; align-items: flex-start; gap: 13px; padding: 15px 18px; margin-bottom: 10px;
  background: var(--card-bg); border: 1px solid var(--border); border-radius: 14px; cursor: pointer;
}
.check-card.done { background: var(--teal-bg); border-color: var(--teal-bd); }
.check-box {
  width: 21px; height: 21px; border-radius: 6px; border: 2px solid var(--border-strong);
  display: flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 2px;
  color: transparent; background: var(--bg); font-weight: 700; font-size: 12.5px;
}
.check-card.done .check-box { background: var(--teal); border-color: var(--teal); color: #FFF; }

/* Pager & Search Modal */
.pager { margin-top: 48px; padding-top: 24px; border-top: 1px solid var(--border); display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.pager-card { display: block; padding: 16px 20px; border: 1px solid var(--border); border-radius: 14px; background: var(--card-bg); color: var(--ink); text-decoration: none; }
.pager-card:hover { border-color: var(--accent); background: var(--accent-soft-2); text-decoration: none; }
.pager-card.is-next { text-align: right; }
.pager-dir { display: block; font-size: 11.8px; font-weight: 700; color: var(--muted); margin-bottom: 3px; }
.pager-lbl { font-size: 15px; font-weight: 700; color: var(--accent); }

.search-modal { position: fixed; inset: 0; z-index: 200; background: rgba(15,23,42,0.48); backdrop-filter: blur(4px); display: none; align-items: flex-start; justify-content: center; padding: min(80px, 10vh) 16px 20px; }
.search-modal.open { display: flex; }
.sm-dialog { width: 100%; max-width: 600px; background: var(--bg); border: 1px solid var(--border); border-radius: 16px; box-shadow: 0 24px 60px rgba(0,0,0,0.28); overflow: hidden; }
.sm-head { display: flex; align-items: center; gap: 10px; padding: 14px 18px; border-bottom: 1px solid var(--border); }
.sm-input { flex: 1; border: none; outline: none; background: transparent; font-family: var(--sans); font-size: 15px; color: var(--ink); }
.sm-results { max-height: 62vh; overflow-y: auto; padding: 10px; }
.sm-item { display: block; padding: 11px 14px; border-radius: 11px; color: var(--ink); text-decoration: none; margin-bottom: 4px; }
.sm-item:hover { background: var(--accent-soft); text-decoration: none; }
.sm-item-t { font-size: 14.2px; font-weight: 700; color: var(--ink); }
.sm-item-s { font-size: 12.4px; color: var(--muted); margin-top: 2px; }
.sm-empty { padding: 24px; text-align: center; color: var(--muted); font-size: 14px; }

@media (max-width: 1220px) {
  .layout { grid-template-columns: var(--sidebar-w) minmax(0, 1fr); }
  .toc { display: none; } .mobile-toc { display: block; }
  .article { padding: 28px 28px 80px; }
}
@media (max-width: 960px) {
  .layout { grid-template-columns: minmax(0, 1fr); }
  .menu-btn { display: inline-flex; }
  .header-right a.nav-pill { display: none; }
  .sidebar {
    position: fixed; top: var(--header-h); bottom: 0; left: 0;
    width: min(296px, 84vw); height: calc(100vh - var(--header-h)); z-index: 85;
    transform: translateX(-104%); transition: transform 0.22s ease; border-right: 1px solid var(--border);
  }
  .sidebar.open { transform: translateX(0); }
  .article { padding: 22px 18px 72px; }
  .tri-grid, .card-grid, .bs-pair { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
  .brand-ver, .search-trigger .st-text, .search-trigger .st-keys { display: none; }
  .search-trigger { flex: 0 0 38px; width: 38px; padding: 0; justify-content: center; margin-left: auto; }
  .pager { grid-template-columns: 1fr; }
  .pager-card.is-next { text-align: left; }
}
"""

# 8 crystal-clear, zero-overlap pages organized by how an engineer actually thinks
NAV_STRUCTURE = [
    ("第一步：先分清三档（绝不混！）", [
        ("01", "", "首页：30 秒看懂全景", "home"),
        ("02", "tiers/", "独立版 vs Docker 全量 vs K8s 全量", "tiers"),
        ("03", "triage/", "什么客户该推？两台 A2 怎么判？", "triage"),
    ]),
    ("第二步：按场景拿方案与话术", [
        ("04", "proxy-replace/", "只换门口：平替 Proxy 的 1 条命令", "proxy"),
        ("05", "cases/", "两大实战案例（8 机 & 双机 1P1D）", "cases"),
        ("06", "chat-scripts/", "微信怎么聊：分轮次短句剧本", "chat"),
    ]),
    ("第三步：开口工具箱（随时速查）", [
        ("07", "jargon-and-redlines/", "黑话秒译、大 EP 与防吹牛红线", "jargon"),
        ("08", "faq/", "客户灵魂拷问速查 & 聊前自检", "faq"),
    ]),
]

# Badge helpers
T_SOLO = '<span class="tier-pill is-solo">🟢 独立版自带</span>'
T_SOLO_CFG = '<span class="tier-pill is-solo-cfg">🟡 独立版可开(配JSON)</span>'
T_DOCKER = '<span class="tier-pill is-docker">🟠 需全量 Docker</span>'
T_K8S = '<span class="tier-pill is-k8s">🔵 仅全量 K8s</span>'
T_NO = '<span class="tier-pill is-none">❌ 独立版没有</span>'


def chat_terminal(label: str, raw_text: str, is_code: bool = False) -> str:
    """Dark Obsidian copyable card (WeChat merge-lines copy or raw code copy)."""
    data_raw = _h.escape(raw_text, quote=True)
    display = _h.escape(raw_text)
    pre_cls = "chat-pre is-code" if is_code else "chat-pre"
    btns = (
        '<button type="button" class="copy-btn is-primary" onclick="copyChat(this, false)">复制命令</button>'
        if is_code else
        '<button type="button" class="copy-btn is-primary" onclick="copyChat(this, true)">一键连贯复制发微信</button>'
        '<button type="button" class="copy-btn" onclick="copyChat(this, false)">按行复制</button>'
    )
    return f"""
    <div class="log-block" data-raw="{data_raw}">
      <div class="log-head">
        <div class="log-head-l">
          <span class="term-dots"><span class="tdot is-r"></span><span class="tdot is-y"></span><span class="tdot is-g"></span></span>
          <span>{label}</span>
        </div>
        <div class="log-head-r">{btns}</div>
      </div>
      <pre class="{pre_cls}">{display}</pre>
    </div>"""


def verdict_box(kicker: str, main_line: str, sub_line: str = "") -> str:
    sub_html = f'<p class="vb-sub">{sub_line}</p>' if sub_line else ""
    return f"""
    <div class="verdict-box">
      <div class="vb-kicker">{kicker}</div>
      <p class="vb-main">{main_line}</p>
      {sub_html}
    </div>"""


def render_page_shell(slug: str, title: str, top_tab: str, toc_items: list, body_html: str, search_index: list) -> str:
    prefix = "./" if slug == "" else "../"
    flat = []
    sidebar_parts = []
    for g_title, items in NAV_STRUCTURE:
        links_html = []
        for num, item_slug, label, _tab in items:
            flat.append((num, item_slug, label))
            active_cls = " active" if item_slug == slug else ""
            links_html.append(
                f'<a class="nav-item{active_cls}" href="{prefix}{item_slug}">'
                f'<span class="nav-num">{num}</span><span>{label}</span></a>'
            )
        sidebar_parts.append(f'<div class="nav-group"><div class="nav-group-title">{g_title}</div>{"".join(links_html)}</div>')

    sidebar_html = "".join(sidebar_parts) + f"""
    <div class="sidebar-legend">
      <strong>全站档位徽章图例（绝不混淆）</strong>
      {T_SOLO} 1 条命令就有<br/>
      {T_SOLO_CFG} 独立版加 JSON 可开<br/>
      {T_DOCKER} 免 K8s 全量版才有<br/>
      {T_K8S} 仅 K8s 全托管才有
    </div>"""

    cur_idx = next(i for i, x in enumerate(flat) if x[1] == slug)
    prev_item = flat[cur_idx - 1] if cur_idx > 0 else None
    next_item = flat[cur_idx + 1] if cur_idx < len(flat) - 1 else None
    prev_html = (
        f'<a class="pager-card" href="{prefix}{prev_item[1]}"><span class="pager-dir">上一页 · {prev_item[0]}</span>'
        f'<span class="pager-lbl">← {prev_item[2]}</span></a>'
    ) if prev_item else "<div></div>"
    next_html = (
        f'<a class="pager-card is-next" href="{prefix}{next_item[1]}"><span class="pager-dir">下一页 · {next_item[0]}</span>'
        f'<span class="pager-lbl">{next_item[2]} →</span></a>'
    ) if next_item else "<div></div>"

    toc_li = "".join(f'<li><a href="#{tid}">{tlabel}</a></li>' for tid, tlabel in toc_items)
    mobile_toc = (
        f'<details class="mobile-toc"><summary>本页目录（{len(toc_items)} 节）</summary><ul>{toc_li}</ul></details>'
        if toc_items else ""
    )
    right_toc = f'<aside class="toc"><div class="toc-title">本页目录</div><ul class="toc-list">{toc_li}</ul></aside>'

    top_pills = [
        ("home", "", "总览"),
        ("tiers", "tiers/", "三档严分"),
        ("proxy", "proxy-replace/", "平替Proxy"),
        ("cases", "cases/", "实战案例"),
        ("chat", "chat-scripts/", "微信话术"),
        ("jargon", "jargon-and-redlines/", "黑话红线"),
        ("faq", "faq/", "快查问答"),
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
<title>{title} · MindIE-Motor 推广大白话手册</title>
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-400.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-600.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/plus-jakarta-sans@5.0.8/latin-700.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/400.css" />
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/noto-sans-sc@5.1.0/500.css" />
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
      <span class="brand-ver">大白话实战版 · 8 页</span>
    </div>

    <button class="search-trigger" id="openSearchBtn" type="button" aria-label="搜索手册">
      <span class="st-left">
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
        <span class="st-text">搜：独立版、虚推、坏卡、Proxy、MiniMax、1P1D...</span>
      </span>
      <span class="st-keys"><span class="kbd">⌘</span><span class="kbd">K</span></span>
    </button>

    <nav class="header-right">
      {top_nav_html}
      <a class="icon-btn" href="https://github.com/studioaower/motor-promotion-playbook" target="_blank" rel="noopener" title="查看 GitHub 仓库">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.09 3.29 9.4 7.86 10.92.58.11.79-.25.79-.56v-2.01c-3.2.7-3.88-1.39-3.88-1.39-.52-1.33-1.28-1.69-1.28-1.69-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.78 0c2.2-1.49 3.16-1.18 3.16-1.18.63 1.58.24 2.75.12 3.04.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.26 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>
      </a>
      <button class="icon-btn" id="themeToggle" type="button" title="切换浅色/深色" aria-label="切换浅色/深色">
        <svg id="themeIcon" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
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
      <input class="sm-input" id="searchInput" type="text" placeholder="直接搜问题关键词：独立版、全量、虚推、坏卡、Proxy、MiniMax、1P1D..." autocomplete="off" />
      <span class="kbd" style="cursor:pointer" id="closeSearchBtn">ESC</span>
    </div>
    <div class="sm-results" id="searchResults"></div>
  </div>
</div>

<script>
(function() {{
  const sb = document.getElementById('sidebar'), bd = document.getElementById('sidebarBackdrop'), btn = document.getElementById('menuBtn');
  function toggle(f) {{
    const o = typeof f === 'boolean' ? f : !sb.classList.contains('open');
    sb.classList.toggle('open', o); bd.classList.toggle('open', o); document.body.style.overflow = o ? 'hidden' : '';
  }}
  if (btn) btn.addEventListener('click', () => toggle());
  if (bd) bd.addEventListener('click', () => toggle(false));
  document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') toggle(false); }});
  if (sb) sb.querySelectorAll('a').forEach(a => a.addEventListener('click', () => toggle(false)));
}})();

(function() {{
  const btn = document.getElementById('themeToggle'), ico = document.getElementById('themeIcon');
  const SUN = '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>';
  const MOON = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/>';
  function sync() {{ if (ico) ico.innerHTML = document.documentElement.getAttribute('data-theme') === 'dark' ? SUN : MOON; }}
  sync();
  if (btn) btn.addEventListener('click', () => {{
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    if (isDark) {{ document.documentElement.removeAttribute('data-theme'); try {{ localStorage.setItem('motor-playbook-theme', 'light'); }} catch(e){{}} }}
    else {{ document.documentElement.setAttribute('data-theme', 'dark'); try {{ localStorage.setItem('motor-playbook-theme', 'dark'); }} catch(e){{}} }}
    sync();
  }});
}})();

(function() {{
  const PREFIX = "{prefix}";
  const ITEMS = {search_json};
  const modal = document.getElementById('searchModal'), input = document.getElementById('searchInput'), box = document.getElementById('searchResults');
  const openBtn = document.getElementById('openSearchBtn'), closeBtn = document.getElementById('closeSearchBtn');
  function render(q) {{
    const kw = (q || '').trim().toLowerCase();
    const hits = kw ? ITEMS.filter(x => (x.t + ' ' + x.s).toLowerCase().includes(kw)) : ITEMS.slice(0, 10);
    if (!hits.length) {{ box.innerHTML = '<div class="sm-empty">没找到，试试搜：独立版、全量、虚推、坏卡、Proxy、MiniMax、1P1D、大EP</div>'; return; }}
    box.innerHTML = hits.map(x => '<a class="sm-item" href="' + PREFIX + x.u + '"><div class="sm-item-t">' + x.t + '</div><div class="sm-item-s">' + x.s + '</div></a>').join('');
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
    let cur = targets[0], y = window.scrollY + 120;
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
    const old = btn.textContent; btn.textContent = '✓ 已复制';
    setTimeout(() => btn.textContent = old, 1400);
  }});
}}

function switchTab(group, targetId, btn) {{
  document.querySelectorAll('[data-tab-group="' + group + '"].tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('[data-panel-group="' + group + '"].tab-panel').forEach(p => p.classList.remove('active'));
  if (btn) btn.classList.add('active');
  const panel = document.getElementById(targetId);
  if (panel) panel.classList.add('active');
}}

(function activateTabFromHash() {{
  function syncHash() {{
    const id = (window.location.hash || '').slice(1);
    if (!id) return;
    const panel = document.getElementById(id);
    if (panel && panel.classList.contains('tab-panel')) {{
      const grp = panel.getAttribute('data-panel-group');
      const btn = document.querySelector('[data-tab-group="' + grp + '"][onclick*="' + id + '"]');
      switchTab(grp, id, btn);
    }}
  }}
  window.addEventListener('hashchange', syncHash);
  syncHash();
}})();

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
