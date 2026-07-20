# 李宏毅深度學習。臺灣繁體中文互動版

本專案把 `datawhalechina/leedl-tutorial` 的課程結構重編為 20 章臺灣繁體中文互動教材。正文不是原書逐字轉錄。每章都標示來源與改寫邊界，並將互動題、研究更新及原始論文連結分開呈現。

教學架構參考 `voidful/tutorial-creator`。繁中用語與編輯原則參考 `voidful/hung-yi-lee-skill` 及 `voidful/michelin`。網站預設採靜態建置，不需要帳號或後端服務。

## 目前範圍

- 20 章繁中教學重編稿。
- 逐句校訂紀錄。每句包含檔案、行號與 SHA-256。
- 公開勘誤套用紀錄。
- 全文搜尋、響應式章節導覽、深色模式、字級控制與本機閱讀進度。
- 章節學習目標、觀念檢核、答案解釋與遷移問題。
- 依主題策展的原始論文與資料更新。
- GitHub Pages 自動建置與部署 workflow。

這個範圍不等於對 356 頁紙本或完整 PDF 進行頁碼對齊校樣。完整原書逐字校對需要合法取得的 PDF 文字層、頁面影像與逐頁來源對照。

## 遠端整合

本次版本會推送至 `voidful/tutorial-creator` 的 `agent/leedl-zh-tw-interactive` 分支，路徑為 `examples/leedl-tw-interactive/`。GitHub Pages workflow 位於倉庫根目錄。部署與首次啟用條件見 `docs/PUBLISHING.md`。

## 校訂證據

```bash
python scripts/editorial_audit.py
```

輸出：

- `reports/EDITORIAL_REVIEW.md`
- `reports/editorial-review.json`
- `reports/editorial-sentences.csv`
- `docs/ERRATA_APPLIED.md`

## 本機建置

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make check
python -m http.server 8000 --directory site
```

開啟 `http://localhost:8000`。

已安裝 Playwright 與 Chromium 的環境可另外執行：

```bash
make browser-smoke
```

這項測試會檢查桌面版、行動版、搜尋、閱讀進度與無 JavaScript 閱讀路徑，並輸出 `reports/browser-smoke.json`。

## 內容與程式邊界

- `content/` 是經編輯的章節正文。
- `scripts/build.py` 將內容編譯為靜態網站。
- `scripts/terminology.py` 保存臺灣繁中術語決策。
- `scripts/references.py` 保存經策展的原始研究來源。
- `site/` 包含網站殼層及建置輸出。
- `reports/` 保存逐句校訂與品質證據。

## 授權與出處

來源教材採 CC BY-NC-SA 4.0。本重編內容保留原作者、來源、修改說明、非商業限制與相同方式分享要求。網站程式碼的授權見 `LICENSE-CODE`。來源教材與第三方研究仍由各自授權規範。
