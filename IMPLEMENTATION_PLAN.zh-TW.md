# Tutorial Creator companion v0.1 實作規劃

> Skill bundle 現為 v0.3.0；本文件保留 companion CLI / Astro 垂直切片的
> v0.1 milestone。實作時 Design IR 採 v0.2.0，先選 learning macrostructure
> 與 structural fingerprint，再編譯視覺系統。
> 只有實作 companion toolchain 才讀本規劃；一般教材與局部修改依 SKILL.md
> 所選模式執行，不需要重新實作整條管線。

## 1. 範圍界線

本 repository 交付的是可安裝的 Agent Skill 套件：操作契約、四層 IR
schemas、範本、代表案例、validators 與實作 prompt。它不宣稱已經包含
Python CLI、PDF extractor、Astro 網站或 React labs。

完整產品的第一個 release milestone 是「合成技術書 PDF → 可離線瀏覽的
Bradley-Terry 互動章節」垂直切片。先把這條路徑做實，再擴充到真實書籍、
OCR、多章節與 optional tutor。

## 2. 產品原則

1. **Rights first**：未知授權只能產生明確標示的 private/local companion。
2. **Evidence first**：所有事實敘述、公式、圖、表與 widget model 都能追到
   Source IR。
3. **Learning first**：互動必須改變讀者的認知操作，不是只增加動畫。
4. **Static first**：正文、公式、例題、問題、摘要與來源註記在沒有 JavaScript
   時仍可閱讀。
5. **One model**：公式代入、數字、圖形、比較與動態解釋共用同一 domain
   model。
6. **Auditable**：schema、provenance、rights、model、browser、a11y、offline
   與 performance 分開驗證。

## 3. v0.1 垂直切片

輸入是一份專案自行生成、可重現且具清楚授權的合成 PDF。內容含：

- 封面、rights page、目錄與頁首頁尾；
- `Preference Models` 章；
- pairwise preference 與 Bradley-Terry 公式；
- 數值例題、sigmoid 圖、比較表、pseudocode 與 misconception callout。

輸出至少包含：

- preflight 報告與 source SHA-256；
- rights manifest；
- Source、Learning、Interaction、Design 四層 IR；
- 首頁、章節頁、glossary、bibliography 與 source notes；
- Bradley-Terry explorer 與完整 static fallback；
- build artifact；
- Markdown 與 JSON audit summary。

## 4. 分階段實作

### Phase 0：inventory 與決策紀錄

- 讀取 repo、`AGENTS.md`、既有 manifests 與工具版本。
- 建立 `PROGRESS.md`、assumptions 與四層 IR ADR。
- 固定 lint、format、typecheck、test、build、audit 命令。

驗收：repository boundary 與 generated/authored boundary 清楚，沒有未說明的
stack 假設。

### Phase 1：schemas 與 Python models

- 導入本 skill 的六份 JSON Schemas。
- 建立 Pydantic v2 models 與跨欄位 validators。
- 準備 valid/invalid fixtures 與 round-trip tests。

驗收：錯誤訊息包含檔案、JSON path、expected 與 actual。

### Phase 2：rights 與 project manifests

- 實作 book/rights manifest。
- `init` 預設 `status: unknown`，所有發布權限預設 `false`。
- 公開、翻譯、商用與 asset exception gates 分別測試。

驗收：未知 rights 不可能誤通過 public build；explicit private use 才能產生
private local build。

### Phase 3：合成 fixture 與 PDF preflight

- 以專案程式生成原創 PDF。
- 實作 metadata、page count、text coverage、images、ToC、scanned-page
  classification 與 source checksum。
- preflight 不執行 OCR。

驗收：fixture 可重建；報告使用 deterministic sampling；加密或異常 PDF
顯示可操作錯誤。

### Phase 4：Source IR ingestion

- 抽取 heading、paragraph、equation、figure、table 與 code。
- 保留 page、bounding box、reading order、method、confidence 與 checksum。
- 以明確規則移除 fixture header/footer。
- 產生 page overlay debug PNG。

驗收：穩定 ID 不使用 random UUID；缺失文字不猜測；低信心 block 進 review
queue。

### Phase 5：Learning 與 Interaction IR

- 由 checked-in blueprint 產生 deterministic fixture chapter。
- 建立 3–7 個可測目標、concept graph、worked example、misconception、三個
  retrieval checks 與 transfer task。
- Interaction Value Score 達門檻後產生 Bradley-Terry Interaction IR。

驗收：所有 factual claims 都有現存 Source IR ID；例題的
`p ≈ 0.8807970779` 經 oracle 驗證。

在進入網站實作前，依 assessed objective 從 `learning-structures.md` 選擇
macrostructure，並在 Design IR 記錄七軸 fingerprint。不得把不同認知任務都
壓成 overview/cards/slider/quiz。

### Phase 6：Design IR 與 Astro 垂直切片

- 先建立 Design IR，再編譯 semantic CSS tokens。
- 實作 orientation、reading、instrument 三種模式。
- chapter prose 預先渲染；widget 使用局部 interactive island。

驗收：320、375、414、768、1280、1440 CSS px 無非預期水平捲動；核心閱讀不依賴
React hydration。

### Phase 7：Bradley-Terry lab

- 純函式實作 stable sigmoid 與 `temperature > 0`。
- 實作 slider + numeric input、presets、reset、URL state、prediction、
  invariance check、swap comparison、chart table 與 deterministic explanation。

驗收：equal、delta=2、common shift、swap complement、monotonicity、
extreme finite range、invalid temperature、preset 與 fallback tests 全部通過。

### Phase 8：release audits

- schema、rights、provenance、static HTML、browser、axe、no-JS、offline、
  size report。
- 所有 check 清楚標記 pass、fail、skipped 或 unavailable。

驗收：缺少 optional tool 可以 skip，但必須說明；release-gating check 失敗時
audit command 非零結束。

### Phase 9：end-to-end 與 CI

- `tutorial-creator all` 從乾淨 checkout 執行完整流程。
- 第二次執行語意輸出一致。
- 修改一個 source sentence 只改變相關 checksum 與 dependents。
- CI 不部署，失敗時上傳 audit 與 Playwright artifacts。

### Phase 10：hardening

- 移除 dead code、核心路徑 placeholder 與 catch-all failure masking。
- 實際執行 README 中所有命令。
- 更新 changelog、progress、license notices 與 known limitations。

## 5. 建議技術 profile

除非目標 repo 已有相容 stack：

- Python 3.12+、Typer、Pydantic v2、PyMuPDF、pypdf、pytest；
- Node.js 22 LTS、pnpm、Astro、MDX、React islands、TypeScript strict、
  Zod、KaTeX、Pagefind、Vitest、Playwright、axe-core；
- runtime 不使用 CDN，不複製 host fonts，不把 API key 放進 client。

此 profile 是 companion implementation 的預設，不是 skill bundle 自身的
runtime dependency。本 bundle 的 health check 只需 Python standard library。

## 6. Release gate

只有以下全部成立才能稱為 v0.1 complete：

- skill health 通過；
- lockfiles 可從乾淨 checkout 安裝；
- 合成 PDF 原創且可重現或 checksum-pinned；
- `all` 產生四層 schema-valid IR 與 static site；
- 每個 factual fixture claim 都有有效 source binding；
- Bradley-Terry domain tests 通過；
- no-JS 與 localhost-only offline browser tests 通過；
- required viewports 與 accessibility gate 通過；
- public rights gate 的 pass/fail 狀態皆有測試；
- audit summary 忠實呈現每個 check；
- `PROGRESS.md` 分清 complete、partial、blocked、skipped、deferred。

## 7. 目前狀態

| 項目 | 狀態 |
| --- | --- |
| Agent Skill 操作契約 | complete |
| 四層 IR schemas、templates、examples | complete |
| Bundle health check 與既有 validators | complete |
| Companion implementation prompt | complete |
| Python CLI / PDF pipeline | deferred to implementation repository |
| Astro / React vertical slice | deferred to implementation repository |
| 真實 PDF、授權與人工公式 review | not performed |
| Production deployment | not performed |

完整 companion 任務請使用 `CODEX_IMPLEMENTATION_PROMPT.md`。執行時要以實際
測試結果更新狀態，不可把本規劃中的要求誤報為已完成。
