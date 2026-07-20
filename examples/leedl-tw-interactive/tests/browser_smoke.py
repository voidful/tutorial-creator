#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
REPORT = ROOT / "reports" / "browser-smoke.json"
DESKTOP = ROOT.parent / "leedl-tw-preview-desktop.png"
MOBILE = ROOT.parent / "leedl-tw-preview-mobile.png"


def interactive_document(path: Path) -> str:
    document = path.read_text("utf-8")
    css = (SITE / "assets/styles.css").read_text("utf-8")
    app = (SITE / "assets/app.js").read_text("utf-8").replace("</script>", "<\\/script>")
    storage = """
<script>
(() => {
  const memory = new Map();
  try { window.localStorage.getItem('__probe__'); } catch (_) {
    Object.defineProperty(window, 'localStorage', {
      configurable: true,
      value: {
        getItem: key => memory.has(String(key)) ? memory.get(String(key)) : null,
        setItem: (key, value) => memory.set(String(key), String(value)),
        removeItem: key => memory.delete(String(key)),
        clear: () => memory.clear(),
      },
    });
  }
})();
</script>
"""
    document = document.replace('<link rel="stylesheet" href="assets/styles.css">', f"<style>{css}</style>")
    document = document.replace('<link rel="stylesheet" href="../assets/styles.css">', f"<style>{css}</style>")
    document = document.replace('<script defer src="assets/app.js"></script>', "")
    document = document.replace('<script defer src="../assets/app.js"></script>', "")
    document = document.replace("</head>", f"{storage}</head>")
    document = document.replace("</body>", f"<script>{app}</script></body>")
    return document


def main() -> int:
    index_document = interactive_document(SITE / "index.html")
    first_chapter = interactive_document(SITE / "read/machine-learning-foundations.html")
    llm_chapter = interactive_document(SITE / "read/chatgpt-and-llms.html")
    results: dict[str, object] = {
        "desktop": {},
        "mobile": {},
        "no_javascript": {},
        "external_requests": [],
        "console_errors": [],
    }
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            executable_path="/usr/bin/chromium",
            headless=True,
            args=["--no-sandbox", "--disable-dev-shm-usage"],
        )

        desktop = browser.new_context(viewport={"width": 1440, "height": 1000})
        page = desktop.new_page()
        page.on("request", lambda request: results["external_requests"].append(request.url) if request.url != "about:blank" else None)
        page.on("console", lambda message: results["console_errors"].append(message.text) if message.type == "error" else None)
        page.set_content(index_document, wait_until="load")
        assert page.locator(".chapter-card").count() == 20
        page.locator("#course-search").fill("Transformer")
        page.wait_for_timeout(100)
        assert page.locator(".chapter-card:not([hidden])").count() >= 1
        page.set_content(first_chapter, wait_until="load")
        page.locator("[data-complete]").click()
        assert "已完成" in page.locator("[data-complete-state]").inner_text()
        page.screenshot(path=str(DESKTOP), full_page=True)
        results["desktop"] = {"status": "pass", "chapter_links": 20, "search": "pass", "progress": "pass", "screenshot": str(DESKTOP)}
        desktop.close()

        mobile = browser.new_context(viewport={"width": 390, "height": 844})
        page = mobile.new_page()
        page.set_content(index_document, wait_until="load")
        assert page.locator(".chapter-card").count() == 20
        page.set_content(llm_chapter, wait_until="load")
        assert "ChatGPT" in page.locator("main.chapter-main h1").inner_text()
        page.screenshot(path=str(MOBILE), full_page=True)
        results["mobile"] = {"status": "pass", "navigation": "pass", "screenshot": str(MOBILE)}
        mobile.close()

        nojs = browser.new_context(java_script_enabled=False, viewport={"width": 1024, "height": 768})
        page = nojs.new_page()
        page.set_content((SITE / "index.html").read_text("utf-8"), wait_until="load")
        assert page.locator(".chapter-card a").count() == 20
        page.set_content((SITE / "read/machine-learning-foundations.html").read_text("utf-8"), wait_until="load")
        assert "第 1 章" in page.locator("main h1").inner_text()
        assert page.locator("article.prose").count() == 1
        results["no_javascript"] = {"status": "pass", "chapter_links": 20, "static_chapter": "pass"}
        nojs.close()
        browser.close()

    results["external_requests"] = [url for url in results["external_requests"] if not url.startswith("data:")]
    results["status"] = "pass" if not results["external_requests"] and not results["console_errors"] else "fail"
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0 if results["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
