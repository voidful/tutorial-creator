# GitHub Pages 發布

## 本次遠端目標

- 倉庫：`voidful/tutorial-creator`
- 開發分支：`agent/leedl-zh-tw-interactive`
- 教材路徑：`examples/leedl-tw-interactive/`
- 部署 workflow：倉庫根目錄 `.github/workflows/leedl-pages.yml`
- 候選正式網址：`https://voidful.github.io/tutorial-creator/`

正式網址必須以 GitHub Pages deployment 回傳的 `page_url` 為準。開發分支只執行校訂與建置檢查。合併到預設分支 `main` 後，workflow 才會執行正式部署。

## 發布前門檻

```bash
make check
```

`make check` 必須同時通過：

- 20 章內容清單與檔案雜湊。
- 全章逐句校訂報告。
- 臺灣繁體中文與術語檢查。
- 互動版章節與無 JavaScript 閱讀頁。
- 來源版本、授權與研究資料。

已安裝 Playwright 與 Chromium 的環境可再執行：

```bash
make browser-smoke
```

## GitHub Pages 設定

GitHub Pages 使用自訂 Actions workflow。倉庫管理者需在 `Settings → Pages → Build and deployment` 將來源設為 **GitHub Actions**。workflow 使用 `actions/configure-pages`、`actions/upload-pages-artifact` 與 `actions/deploy-pages`。

## 部署後驗證

1. workflow 的 build 與 deploy 工作均成功。
2. deployment output 顯示正式 page URL。
3. 正式網址、20 個章節頁與 `research.html` 均回傳 HTTP 200。
4. 手機與桌面版可導覽。
5. 停用 JavaScript 後仍能從首頁進入全部章節。
