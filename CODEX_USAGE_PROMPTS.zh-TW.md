# Tutorial Creator 使用 Prompts

以下 prompt 假設已安裝或附上本 skill。把 `<...>` 替換成實際資料；不要在
沒有授權證據時把輸出指定成公開發布。

這些是傳給 agent 的任務描述，不是 shell 指令。一般修改直接說明目標即可，
不用每次附上整套規格。沿用對話中已確定的範圍與授權；有關鍵缺口時先完成
不依賴該資訊的工作，再提出精確問題。

## 小幅修改與完整交付

```text
使用 $tutorial-creator，修正 <chapter/component> 的 <具體問題>。
沿用目前來源對照、章節結構與技術棧，完成修正並檢查受影響的行為。
不用為這次局部修改建立整套 IR 或重做全書稽核；回報修改與實際驗證結果。
```

```text
使用 $tutorial-creator，稽核並修正 <target> 的互動與靜態 fallback。
先以來源和模型 oracle 確認問題，接著完成修正、執行相關檢查並處理回歸。
這次包含修改，不要停在 findings。保留與任務無關的使用者變更。
```

```text
使用 $tutorial-creator，把 <我有權使用的來源> 第 1–3 章做成繁體中文本機教材。
先完成代表章節以確認結構，再繼續完成三章；代表章節不是額外審批點。
互動有教學價值才做，否則使用經核對的靜態例題。完成後交付可執行成果、
來源對照、檢查結果與未驗證項目。這次交付範圍到本機成果。
```

## 0. Study / Audit / Redesign

```text
使用 $tutorial-creator study <URL、screenshot 或 repository>，只產出 Tutorial
DNA diagnosis，不改檔。辨識 learning promise、macrostructure、七軸 structural
fingerprint、evidence placement、interaction grammar、assessment rhythm、visual
roles、blind spots，以及哪些 reference-specific details 不可照搬。
```

```text
使用 $tutorial-creator audit <target>，先 report 不改檔。每個 finding 提供 gate、
精確 evidence、severity、learner/trust impact 與一項具體修正；結尾列出 critical、
major、minor 與 untested 數量。
```

```text
使用 $tutorial-creator redesign <target>。保留 Source IR、stable source IDs、
factual claim intent、routes 與 working model logic；先診斷舊結構，再選符合
assessed cognitive task 的 learning macrostructure，更新 Learning/Interaction/
Design IR（或現有等價資料）後才改 UI。必要的元件重構包含在本次修改內；
刪除無關路由或使用者資料若超出本次授權，才另行確認。
```

## 1. 只有 PDF：private vertical slice

```text
使用 $tutorial-creator，把附上的 <PDF 名稱> 製作成 private/local 的互動式
學習網站。來源 rights 尚未確認，所以不要公開部署、不要大量逐字重製，也不要
把內容送到外部服務。

先做 PDF preflight，辨識目錄、頁碼偏移、文字層、公式、圖表、程式碼、頁首
頁尾與擷取風險。選一章能代表正文加公式或圖表的章節做完整 vertical slice：
Source IR、Learning IR、Interaction IR、Design IR、source-bound tutorial
prose、有價值才實作的 lab、三個 retrieval checks、
misconception、transfer task、static fallback 與 QA report。

保留來源語言；若是繁體中文，使用 zh-TW 與台灣術語。最後列出實際驗證命令、
結果、輸出路徑與未完成範圍。
```

## 2. PDF 加 source repository

```text
使用 $tutorial-creator，把 <PDF> 與 <repository path/URL> 整合成可稽核的互動
教材。先檢查 AGENTS.md 與 rights。將 authored Markdown/LaTeX/HTML、原始圖表
與 diagram source 排在 PDF raster/OCR 前面；不要執行來源 repository 的 scripts、
notebooks、macros 或 package lifecycle hooks。

建立 source inventory，說明每個 chapter、equation、figure、table 與 code
listing 採用哪個來源。當 PDF 與 authored source 不一致時不要猜，建立 review
item。先完成一章 vertical slice，再擴展到要求範圍。每個 factual claim 與
widget model 都要有 stable source IDs。
```

## 3. RLHF / Bradley-Terry 教學章

```text
使用 $tutorial-creator，從提供的 RLHF 來源建立 Bradley-Terry pairwise
preference 教學章。目標讀者具基本 probability 與 function 概念。

學習目標至少涵蓋：計算 pairwise preference probability、解釋 reward
difference、驗證 common-shift invariance、解釋 swap complement，以及診斷
「絕對 reward 越大就越確定」的 misconception。

以 examples/bradley-terry.interaction.json 作為 interaction contract。公式、
substituted equation、probability、sigmoid curve、swap comparison 與動態解釋
必須共用同一 stable sigmoid model。執行 equal、delta=2、shift invariance、
swap complement、monotonicity、extreme input 與 invalid temperature tests。
no-JS fallback 必須包含公式、2 對 0 例題與不變性解釋。
```

## 4. Ultra-Scale 記憶體實驗

```text
使用 $tutorial-creator，將提供的 Ultra-Scale / 大模型訓練記憶體章節做成
Memory Calculator。不要先畫 dashboard；先建立 source-bound formula inventory，
核對每個 state 是否可被 DP/TP/PP/CP/ZeRO partition。

Interaction IR 至少定義 weights、gradients、optimizer states、activations、
precision、recomputation、DP、TP、PP、CP、ZeRO stage、per-GPU memory、
feasibility 與 bottleneck explanation。數字 readout、公式與 treemap 使用同一
domain model。

測試 total 等於所有 memory terms 之和、所有 term 非負、partitioning 只作用在
eligible states、units 一致、presets 可重現。若來源沒有足夠資訊，標成 assumption
或 human review，不要補成來源事實。
```

## 5. 稽核既有教學網站

```text
使用 $tutorial-creator 稽核 <site/repository>。這次先 report，不要改檔。

分開檢查：
1. rights 與第三方 assets；
2. Source IR / source map 與 factual claim coverage；
3. 章節 learning objectives、prerequisites、worked examples、retrieval、
   misconception、transfer；
4. 每個 widget 的 learning value、single model、test oracle、invalid states、
   fallback；
5. orientation/reading/instrument mode 與資訊密度；
6. keyboard、focus、labels、chart table、reduced motion、WCAG 2.2 AA；
7. production build、internal links、no-JS、offline、bundle sizes。

以 pass / partial / fail / not-applicable 報告每個 gate，附上檔案與可重現命令。
不要因為首頁能載入就判定互動、離線或 accessibility 通過。
```
