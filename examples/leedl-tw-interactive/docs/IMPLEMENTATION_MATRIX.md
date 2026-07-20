# 教材實作矩陣

| 階段 | 實作 | 可驗證輸出 |
|---|---|---|
| 來源盤點 | 20 章章節清單與來源版本 | `content/SUMMARY.md`、`content/manifest.json` |
| 勘誤處理 | 套用文字、公式與術語勘誤；不重製未授權圖版 | `docs/ERRATA_APPLIED.md` |
| 逐句校訂 | 地區用語、術語、標點、句長、重複句與模板語言 | `reports/editorial-sentences.csv` |
| 版本固定 | 記錄來源 release、commit 與參考 skill commit | `content/manifest.json`、`site/data/provenance.json` |
| 術語正規化 | 長詞優先規則。保護程式碼、網址與公式 | `scripts/terminology.py` |
| 教學重構 | 學習目標、觀念檢核、答案解釋與遷移問題 | 章節頁面 |
| 互動能力 | 搜尋、進度、深色模式、字級、章節目錄與程式碼複製 | `site/assets/app.js` |
| 研究更新 | 主題匹配的原始論文卡 | `site/data/references.json` |
| 建置檢查 | 章節數、連結、HTML 安全、繁中介面及校訂狀態 | `tests/check_build.py` |
| 發布 | GitHub Actions 建置並部署 Pages | `.github/workflows/pages.yml` |

## 尚需獨立審查的範圍

本輪完成的是 20 章繁中教學重編稿的逐句校訂。完整原書逐字校樣、所有原圖版核對，以及獨立真人學術審稿不在本輪完成範圍內。
