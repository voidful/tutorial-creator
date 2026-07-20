#!/usr/bin/env python3
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
errors: list[str] = []

report = json.loads((ROOT / "build-report.json").read_text("utf-8"))
if report.get("chapters") != 20 or report.get("static_pages") != 20:
    errors.append(f"章節輸出數量錯誤：{report}")
if report.get("sentences_reviewed") != 804:
    errors.append(f"逐句檢查數量不是 804：{report.get('sentences_reviewed')}")
if report.get("reference_records") != 32 or report.get("recent_reference_records") != 15:
    errors.append(f"研究資料數量錯誤：{report}")

for required in [SITE / "index.html", SITE / "research.html", SITE / ".nojekyll", SITE / "data/chapters.json"]:
    if not required.exists():
        errors.append(f"缺少輸出：{required.relative_to(ROOT)}")

html_files = list(SITE.rglob("*.html"))
for path in html_files:
    soup = BeautifulSoup(path.read_text("utf-8"), "html.parser")
    if soup.html is None or soup.html.get("lang") != "zh-Hant-TW":
        errors.append(f"語言標籤錯誤：{path.relative_to(ROOT)}")
    if soup.find("main") is None:
        errors.append(f"缺少 main：{path.relative_to(ROOT)}")
    if len(soup.find_all("h1")) != 1:
        errors.append(f"H1 數量錯誤：{path.relative_to(ROOT)}")
    for tag in soup.find_all(["script", "link", "img", "source"]):
        value = tag.get("src") or tag.get("href") or ""
        split = urlsplit(value)
        if split.scheme in {"http", "https"}:
            errors.append(f"執行期外部資產：{path.relative_to(ROOT)} → {value}")
    if re.search(r"javascript:|onerror\s*=|onclick\s*=", path.read_text("utf-8"), flags=re.I):
        errors.append(f"不安全 HTML：{path.relative_to(ROOT)}")

index = BeautifulSoup((SITE / "index.html").read_text("utf-8"), "html.parser")
if len(index.select(".chapter-card")) != 20:
    errors.append("首頁章節卡不是 20 張")
for link in index.select(".chapter-card a[href]"):
    target = SITE / link["href"]
    if not target.exists():
        errors.append(f"首頁章節連結失效：{link['href']}")

if errors:
    print("\n".join(f"ERROR {item}" for item in errors))
    raise SystemExit(1)
print(json.dumps({"status": "pass", "html_files": len(html_files), "chapters": 20}, ensure_ascii=False, indent=2))
