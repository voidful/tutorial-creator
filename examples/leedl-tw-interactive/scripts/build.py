#!/usr/bin/env python3
"""Build the reviewed LeeDL Traditional Chinese corpus as a local-first static site."""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import markdown
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
REPORTS = ROOT / "reports"
SITE = ROOT / "site"
READ = SITE / "read"
DATA = SITE / "data"
URL_RE = re.compile(r"https?://[^\s<>)]+")


def safe_markdown(source: str, expected_title: str) -> tuple[str, str, list[dict[str, str]]]:
    rendered = markdown.markdown(
        source,
        extensions=["extra", "fenced_code", "tables", "toc", "sane_lists"],
        extension_configs={"toc": {"permalink": True, "permalink_title": "此節連結"}},
    )
    soup = BeautifulSoup(rendered, "html.parser")
    h1 = soup.find("h1")
    if h1 is None:
        raise SystemExit(f"章節缺少 H1：{expected_title}")
    title = h1.get_text(" ", strip=True).replace("¶", "").strip()
    if title != expected_title:
        raise SystemExit(f"章節標題不一致：{title!r} != {expected_title!r}")
    h1.decompose()
    for unsafe in soup.find_all(["script", "style", "iframe", "object", "embed", "base"]):
        unsafe.decompose()
    for tag in soup.find_all(True):
        for attr in list(tag.attrs):
            if attr.lower().startswith("on"):
                del tag.attrs[attr]
        for attr in ("href", "src"):
            value = str(tag.get(attr, "")).strip().lower()
            if value.startswith(("javascript:", "vbscript:", "data:text/html")):
                del tag.attrs[attr]
    for anchor in soup.find_all("a"):
        href = str(anchor.get("href", ""))
        if href.startswith(("http://", "https://")):
            anchor["target"] = "_blank"
            anchor["rel"] = "noopener noreferrer"
    for pre in soup.find_all("pre"):
        pre["tabindex"] = "0"
    for table in list(soup.find_all("table")):
        wrapper = soup.new_tag("div", attrs={"class": "table-scroll", "tabindex": "0"})
        table.wrap(wrapper)
    headings = [
        {"id": str(node.get("id", "")), "text": node.get_text(" ", strip=True).replace("¶", "")}
        for node in soup.find_all(["h2", "h3"])
    ]
    return str(soup), soup.get_text(" ", strip=True), headings


def shell(title: str, body: str, *, prefix: str = "", description: str = "") -> str:
    return f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(description or title)}">
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" href="{prefix}assets/styles.css">
  <script defer src="{prefix}assets/app.js"></script>
</head>
<body>{body}</body>
</html>'''


def build(source: Path) -> dict[str, object]:
    source = source.resolve()
    manifest = json.loads((source / "manifest.json").read_text("utf-8"))
    chapters = manifest.get("chapters", [])
    if len(chapters) != 20:
        raise SystemExit(f"預期 20 章，目前為 {len(chapters)} 章")
    review_path = REPORTS / "editorial-review.json"
    if not review_path.is_file():
        raise SystemExit("缺少逐句校訂報告。請先執行 scripts/editorial_audit.py。")
    review = json.loads(review_path.read_text("utf-8"))
    if review.get("status") != "pass" or review.get("chapters") != 20:
        raise SystemExit("逐句校訂未通過，停止建置。")

    research_path = source / "research-references.json"
    research: dict[str, object] = {"curated": [], "recent_candidates": []}
    if research_path.is_file():
        research = json.loads(research_path.read_text("utf-8"))
    curated = list(research.get("curated", []))
    recent = list(research.get("recent_candidates", []))

    def matching_research(topics: list[str]) -> list[dict[str, object]]:
        topic_set = set(topics)
        ranked = [
            item
            for item in curated + recent
            if topic_set.intersection(item.get("topics", []))
        ]
        ranked.sort(
            key=lambda item: (
                item.get("level") == "更新",
                -int(item.get("year", 0)),
                str(item.get("title", "")),
            )
        )
        return ranked[:5]

    def research_card(item: dict[str, object]) -> str:
        return (
            '<article class="research-entry">'
            f'<p class="eyebrow">{html.escape(str(item.get("level", "研究")))} · {html.escape(str(item.get("year", "")))}</p>'
            f'<h3><a href="{html.escape(str(item.get("url", "")))}" target="_blank" rel="noopener noreferrer">{html.escape(str(item.get("title", "未命名研究")))}</a></h3>'
            f'<p>{html.escape(str(item.get("note", "")))}</p>'
            '</article>'
        )

    if READ.exists():
        shutil.rmtree(READ)
    if DATA.exists():
        shutil.rmtree(DATA)
    READ.mkdir(parents=True)
    DATA.mkdir(parents=True)
    SITE.mkdir(exist_ok=True)

    records: list[dict[str, object]] = []
    external: dict[str, str] = {}
    for index, item in enumerate(chapters):
        path = source / item["file"]
        raw = path.read_text("utf-8")
        body_html, text, headings = safe_markdown(raw, item["title"])
        for url in URL_RE.findall(raw):
            external[url.rstrip(".,，。)")] = item["title"]
        previous = chapters[index - 1] if index else None
        following = chapters[index + 1] if index + 1 < len(chapters) else None
        toc = "".join(
            f'<a href="#{html.escape(str(heading["id"]))}">{html.escape(str(heading["text"]))}</a>'
            for heading in headings
            if heading["id"]
        )
        chapter_research = matching_research(list(item.get("topics", [])))
        research_section = ""
        if chapter_research:
            research_section = (
                '<section class="chapter-research"><h2>研究更新</h2>'
                '<p>以下為原始論文或官方技術報告。年份較新不代表證據較強，請同時檢查資料、基線、消融與可重現性。</p>'
                f'<div class="research-grid">{"".join(research_card(record) for record in chapter_research)}</div>'
                '</section>'
            )
        nav = "".join(
            [
                f'<a class="chapter-step" href="{previous["slug"]}.html">← {html.escape(previous["title"])}</a>'
                if previous
                else "<span></span>",
                f'<a class="chapter-step" href="{following["slug"]}.html">{html.escape(following["title"])} →</a>'
                if following
                else "<span></span>",
            ]
        )
        page_body = f'''
<header class="site-header"><a class="brand" href="../">LeeDL 繁中互動版</a><div class="header-actions"><button data-theme type="button">深色模式</button><button data-font type="button">字級</button></div></header>
<div class="chapter-layout">
  <aside class="chapter-sidebar"><a href="../">全部章節</a><nav class="chapter-toc" aria-label="本章目錄">{toc}</nav></aside>
  <main class="chapter-main">
    <p class="eyebrow">經校訂教材。第 {index + 1}／20 章</p>
    <h1>{html.escape(item['title'])}</h1>
    <ul class="objectives">{''.join(f'<li>{html.escape(value)}</li>' for value in item['objectives'])}</ul>
    <article class="prose">{body_html}</article>
    {research_section}
    <section class="completion"><button class="complete-button" data-complete="{html.escape(item['slug'])}" type="button">標記本章完成</button><span data-complete-state="{html.escape(item['slug'])}"></span></section>
    <nav class="chapter-steps">{nav}</nav>
  </main>
</div>'''
        (READ / f"{item['slug']}.html").write_text(
            shell(item["title"], page_body, prefix="../", description=text[:150]), "utf-8"
        )
        records.append(
            {
                "id": item["id"],
                "slug": item["slug"],
                "title": item["title"],
                "objectives": item["objectives"],
                "text": text,
                "url": f"read/{item['slug']}.html",
                "topics": item.get("topics", []),
                "research_ids": [record.get("id") for record in chapter_research],
            }
        )

    cards = "".join(
        f'''<article class="chapter-card" data-search="{html.escape((record['title'] + ' ' + record['text']).lower())}">
  <p class="eyebrow">第 {index + 1} 章</p>
  <h2><a href="{record['url']}">{html.escape(str(record['title']))}</a></h2>
  <p>{html.escape(str(record['objectives'][0]))}</p>
  <p class="card-status" data-card-state="{record['slug']}">尚未完成</p>
</article>'''
        for index, record in enumerate(records)
    )
    index_body = f'''
<header class="site-header"><span class="brand">LeeDL 繁中互動版</span><div class="header-actions"><button data-theme type="button">深色模式</button><button data-font type="button">字級</button></div></header>
<main class="home">
  <section class="hero"><p class="eyebrow">臺灣繁體中文。非商業教學重編</p><h1>李宏毅深度學習課程。互動版</h1><p>20 章逐句校訂的教學重編稿。核心閱讀不需要帳號、後端或外部執行期資產。</p><div class="hero-meta"><span>20 章</span><span>{review['sentences_reviewed']} 句已檢查</span><span>{len(curated)} 筆策展來源</span></div></section>
  <section class="course-tools"><label for="course-search">搜尋章節與概念</label><input id="course-search" type="search" placeholder="例如 Transformer、正則化、檢索"><p id="search-count" aria-live="polite"></p><a href="research.html">研究更新與原始論文</a> · <a href="reports/EDITORIAL_REVIEW.md">校訂報告</a></section>
  <section class="chapter-grid" id="chapter-grid">{cards}</section>
</main>'''
    (SITE / "index.html").write_text(
        shell(manifest["title"], index_body, description=manifest["editorial_scope"]), "utf-8"
    )

    curated_cards = "".join(research_card(item) for item in curated)
    recent_cards = "".join(research_card(item) for item in recent)
    source_links = "".join(
        f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">{html.escape(urlsplit(url).netloc or url)}</a>。{html.escape(chapter)}</li>'
        for url, chapter in sorted(external.items())
    )
    research_body = f'''
<header class="site-header"><a class="brand" href="./">LeeDL 繁中互動版</a></header>
<main class="standalone"><p class="eyebrow">來源分層</p><h1>研究更新與原始論文</h1><p>策展項目來自原始論文或官方技術報告。當年度候選尚未完成逐篇方法審查。年份較新不代表證據較強。</p><h2>經策展來源。{len(curated)} 筆</h2><div class="research-grid">{curated_cards or '<p>沒有策展項目。</p>'}</div><h2>近期候選。{len(recent)} 筆</h2><div class="research-grid">{recent_cards or '<p>沒有近期候選。</p>'}</div><h2>章節中的其他原始連結</h2><ul>{source_links or '<li>沒有其他連結。</li>'}</ul></main>'''
    (SITE / "research.html").write_text(shell("研究更新", research_body), "utf-8")

    (DATA / "chapters.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), "utf-8")
    (DATA / "content-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), "utf-8")
    (DATA / "references.json").write_text(json.dumps(curated, ensure_ascii=False, indent=2), "utf-8")
    (DATA / "recent-candidates.json").write_text(
        json.dumps({"status": "curated-static", "items": recent}, ensure_ascii=False, indent=2),
        "utf-8",
    )
    (SITE / ".nojekyll").write_text("", "utf-8")
    report = {
        "generated_on": str(date.today()),
        "chapters": len(records),
        "sentences_reviewed": review["sentences_reviewed"],
        "static_pages": len(list(READ.glob("*.html"))),
        "external_runtime_assets": 0,
        "reference_records": len(curated),
        "recent_reference_records": len(recent),
    }
    (ROOT / "build-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), "utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=CONTENT)
    args = parser.parse_args()
    print(json.dumps(build(args.source), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
