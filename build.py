#!/usr/bin/env python3
"""Static site builder: 1 Markdown file = 1 article.
Usage: python3 build.py [--base-url https://your-domain.example]
Output: site/ (index, articles/<slug>/, disclosure/, sitemap.xml, robots.txt)
No external dependencies.
"""
import argparse, html, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
ARTICLES = ROOT / "articles"
SITE = ROOT / "site"
SITE_NAME = "ToolCompare Notes"
TAGLINE = "Honest, spec-based comparisons of AI and social media tools. Prices checked against official pages, affiliate relationships disclosed up front."

CSS = """
:root{--ink:#141a2e;--muted:#5a637e;--accent:#6d4aff;--accent2:#00b4a2;--card:#ffffff}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif;color:var(--ink);
background:linear-gradient(160deg,#eef0ff 0%,#f7fbfa 45%,#fff6ec 100%);min-height:100vh}
header.site{position:sticky;top:0;z-index:10;backdrop-filter:blur(14px);background:rgba(255,255,255,.72);
border-bottom:1px solid rgba(109,74,255,.16);box-shadow:0 6px 24px rgba(20,26,46,.06)}
.wrap{max-width:920px;margin:0 auto;padding:0 20px}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;padding-top:14px;padding-bottom:14px}
.logo{font-weight:800;font-size:1.15rem;letter-spacing:-.02em;color:var(--ink);text-decoration:none}
.logo span{background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
nav a{color:var(--muted);text-decoration:none;margin-left:18px;font-size:.95rem}nav a:hover{color:var(--accent)}
.hero{padding:56px 0 8px}.hero h1{font-size:2.4rem;line-height:1.12;letter-spacing:-.03em;margin:0 0 14px}
.hero h1 em{font-style:normal;background:linear-gradient(90deg,var(--accent),var(--accent2));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:var(--muted);font-size:1.08rem;line-height:1.65;max-width:640px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:20px;padding:32px 0 64px}
.card{background:linear-gradient(165deg,rgba(255,255,255,.96),rgba(244,246,255,.9));border:1px solid rgba(109,74,255,.14);
border-radius:18px;padding:24px;box-shadow:0 14px 34px rgba(20,26,46,.09),inset 0 1px 0 #fff;text-decoration:none;color:var(--ink);
transition:transform .18s ease,box-shadow .18s ease;display:block}
.card:hover{transform:translateY(-3px);box-shadow:0 22px 44px rgba(20,26,46,.14),inset 0 1px 0 #fff}
.badge{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#fff;
background:linear-gradient(90deg,var(--accent),var(--accent2));border-radius:999px;padding:4px 11px;box-shadow:0 4px 12px rgba(109,74,255,.35)}
.card h2{font-size:1.22rem;line-height:1.35;margin:14px 0 10px;letter-spacing:-.01em}
.card p{color:var(--muted);line-height:1.6;margin:0 0 14px;font-size:.96rem}
.meta{color:var(--muted);font-size:.83rem}
article.page{background:linear-gradient(170deg,rgba(255,255,255,.97),rgba(248,249,255,.94));border:1px solid rgba(109,74,255,.13);
border-radius:22px;box-shadow:0 18px 44px rgba(20,26,46,.10),inset 0 1px 0 #fff;padding:40px 44px;margin:36px 0 64px;line-height:1.75}
article.page h1{font-size:2rem;line-height:1.2;letter-spacing:-.025em;margin:12px 0 10px}
article.page h2{font-size:1.38rem;margin:34px 0 12px;letter-spacing:-.015em}
article.page p{margin:0 0 16px}article.page ul{margin:0 0 16px;padding-left:22px}article.page li{margin-bottom:8px}
article.page a{color:var(--accent);word-break:break-all}
.disclosure{background:linear-gradient(120deg,#fff8e6,#fff1d6);border:1px solid #f0d48a;border-left:5px solid #e8a90c;
border-radius:12px;padding:14px 18px;font-size:.93rem;line-height:1.6;margin:20px 0 28px;box-shadow:0 6px 18px rgba(232,169,12,.14)}
.tablewrap{overflow-x:auto;margin:0 0 20px;border-radius:14px;box-shadow:0 10px 26px rgba(20,26,46,.10)}
table{border-collapse:collapse;width:100%;min-width:560px;background:#fff;font-size:.94rem}
th{background:linear-gradient(90deg,#2a2350,#3d2f7a);color:#fff;text-align:left;padding:12px 14px}
td{padding:11px 14px;border-top:1px solid #e8eaf4;vertical-align:top}
tr:nth-child(even) td{background:#f6f7fd}
footer.site{border-top:1px solid rgba(109,74,255,.14);background:rgba(255,255,255,.6);backdrop-filter:blur(10px)}
footer.site .wrap{padding-top:22px;padding-bottom:30px;color:var(--muted);font-size:.9rem;line-height:1.7}
@media(max-width:640px){.hero h1{font-size:1.85rem}article.page{padding:26px 20px}article.page h1{font-size:1.55rem}}
"""

def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("missing frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="sponsored nofollow noopener" target="_blank">\1</a>', s)
    s = re.sub(r"(?<!href=\")(https?://[^\s<]+)", r'<a href="\1" rel="nofollow noopener" target="_blank">\1</a>', s)
    return s

def md_to_html(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1; continue
        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i+1].strip()):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells); i += 1
            head, body = rows[0], rows[2:]
            t = ['<div class="tablewrap"><table><thead><tr>']
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t)); continue
        if line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>"); i += 1; continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(f"<li>{inline(lines[i].strip()[2:])}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        para = [line]; i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("## ", "- ", "|")):
            para.append(lines[i].strip()); i += 1
        text = " ".join(para)
        if text.startswith("**Disclosure:**"):
            out.append(f'<div class="disclosure">{inline(text)}</div>')
        else:
            out.append(f"<p>{inline(text)}</p>")
    return "\n".join(out)

def page(title, description, body, base_url, path):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {SITE_NAME}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="google-site-verification" content="wZdlrHxqkEGWSD6FwuKsYYBWM9sbKOWSJCGxyrKMiUE">
<link rel="canonical" href="{base_url}{path}">
<style>{CSS}</style></head><body>
<header class="site"><div class="wrap"><a class="logo" href="/">Tool<span>Compare</span> Notes</a>
<nav><a href="/">Comparisons</a><a href="/disclosure/">Disclosure</a></nav></div></header>
<main class="wrap">{body}</main>
<footer class="site"><div class="wrap">
<p>{SITE_NAME} compares AI and social media tools using official pricing and feature pages. Prices are checked on the date shown in each article and can change — always confirm on the official site before buying.</p>
<p><a href="/disclosure/">Affiliate disclosure</a></p>
</div></footer></body></html>"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="https://example.com",
                    help="Production origin, e.g. https://your-site.netlify.app (replace before deploy)")
    args = ap.parse_args()
    base = args.base_url.rstrip("/")
    articles = []
    for f in sorted(ARTICLES.glob("*.md")):
        meta, body = parse_frontmatter(f.read_text())
        for k in ("title", "slug", "description", "date", "price_checked", "category"):
            if k not in meta:
                sys.exit(f"{f.name}: missing frontmatter '{k}'")
        if "**Disclosure:**" not in body:
            sys.exit(f"{f.name}: disclosure block missing (required at top of every article)")
        articles.append((meta, body))
    articles.sort(key=lambda a: a[0]["date"], reverse=True)

    SITE.mkdir(parents=True, exist_ok=True)
    cards = "".join(
        f'<a class="card" href="/articles/{m["slug"]}/"><span class="badge">{html.escape(m["category"])}</span>'
        f'<h2>{html.escape(m["title"])}</h2><p>{html.escape(m["description"])}</p>'
        f'<div class="meta">Published {m["date"]} · Prices checked {m["price_checked"]}</div></a>'
        for m, _ in articles)
    index_body = (f'<section class="hero"><h1>AI &amp; social tools, <em>compared on the specs</em></h1>'
                  f'<p>{TAGLINE}</p></section><section class="grid">{cards}</section>')
    (SITE / "index.html").write_text(page("AI and Social Media Tool Comparisons", TAGLINE, index_body, base, "/"))

    urls = ["/", "/disclosure/"]
    for meta, body in articles:
        d = SITE / "articles" / meta["slug"]
        d.mkdir(parents=True, exist_ok=True)
        article_body = (f'<article class="page"><span class="badge">{html.escape(meta["category"])}</span>'
                        f'<h1>{html.escape(meta["title"])}</h1>'
                        f'<div class="meta">Published {meta["date"]} · Prices checked {meta["price_checked"]} against official pages</div>'
                        f'{md_to_html(body)}</article>')
        (d / "index.html").write_text(page(meta["title"], meta["description"], article_body, base, f'/articles/{meta["slug"]}/'))
        urls.append(f'/articles/{meta["slug"]}/')

    disclosure = """<article class="page"><h1>Affiliate Disclosure</h1>
<p>ToolCompare Notes is reader-supported. Some links on this site are affiliate links: if you buy a product through one of those links, we may earn a commission at no extra cost to you.</p>
<p>How we work:</p>
<ul>
<li>Comparisons are based on official pricing and feature pages, checked on the date shown in each article.</li>
<li>We do not claim hands-on experience we do not have. When an article is a spec-and-pricing comparison rather than a hands-on review, it says so.</li>
<li>Affiliate relationships do not change the prices or features we report. Where a tool has a cost trap (for example, a paid add-on), we point it out regardless of commission.</li>
<li>Prices can change at any time. Always confirm the current price on the official site before buying.</li>
</ul>
<p>Every article carries this disclosure near the top, close to the comparison and its links.</p></article>"""
    dd = SITE / "disclosure"; dd.mkdir(parents=True, exist_ok=True)
    (dd / "index.html").write_text(page("Affiliate Disclosure", "How ToolCompare Notes earns money and how comparisons are made.", disclosure, base, "/disclosure/"))

    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"<url><loc>{base}{u}</loc></url>" for u in urls]
    sitemap.append("</urlset>")
    (SITE / "sitemap.xml").write_text("\n".join(sitemap))
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    print(f"built {len(articles)} article(s) -> {SITE} (base_url={base})")
    for u in urls:
        print(" ", u)

if __name__ == "__main__":
    main()
