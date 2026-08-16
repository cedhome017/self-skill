---
name: analyze-and-present-content
description: Analyze user-provided text, TXT, Markdown, PDF, DOCX, webpages, audio, video, or links, then guide the user to receive an in-chat analysis, a saved Markdown report, a PPTX deck, a single infographic, or one of three offline interactive HTML presentation formats. Use when the user supplies source material and asks to analyze, summarize, structure, visualize, turn it into slides, or create a teaching presentation. Do not use for editing an existing presentation without new source analysis.
---

# Analyze and Present Content

將來源內容轉成可追溯的分析或簡報成品。預設使用繁體中文。先完成必要選擇，再製作；不要一收到來源就直接生圖或組裝簡報。

## 啟動流程

1. 接收使用者貼上的文字、上傳檔案或連結。
2. 確認來源可讀；僅做取得正文所需的最低限度處理。
3. 立即詢問以下一題，並等待選擇：

   1. 分析文本
   2. 分析文本並存成 Markdown 檔
   3. 分析文本並製作簡報

4. 一次只詢問目前分支必要的問題。不要預先把所有選項一次問完。
5. 使用者已明確指定輸出時，沿用該選擇，不重複詢問。

## 共用內容分析

執行任何分支前，讀取 [來源分析與忠實度](references/source-analysis.md)，完成正文清理、主旨、受眾、核心問題、章節、概念、流程、案例、限制與結論分析。

- 不虛構來源未提供的事實、數字、引文或結論。
- 缺漏標示為 `原文未提供`；無法辨識的音訊標示為 `[聽不清楚]`。
- 將原始章節重組成教學順序時，保留事實與必要限制。
- 每頁只安排一個核心學習任務。

## 分支一：分析文本

依 [來源分析與忠實度](references/source-analysis.md) 的對話輸出格式直接回答，不建立檔案。完成後停止。

## 分支二：分析並存成 Markdown

讀取 [Markdown 輸出規格](references/markdown-output.md)，建立 `<主題>_內容分析.md`。回報檔案路徑、來源與未解不確定性。不要自動繼續製作簡報。

## 分支三：分析並製作簡報

先詢問簡報類型：

1. PPTX 簡報
2. 單一資訊圖表
3. 互動簡報網頁 HTML

依 [簡報路由與風格](references/presentation-routing.md) 繼續詢問必要選項。

### PPTX

詢問呈現方式：文字為主、圖片為主、文字加圖片。再詢問風格。讀取 [PPTX 製作規格](references/pptx-output.md)，並使用可用的簡報製作技能完成與驗證 `.pptx`。

### 單一資訊圖表

詢問資訊密度：低文字、標準、圖像導向。再詢問風格。讀取 [單一資訊圖規格](references/single-infographic.md)，生成並逐字檢查最終圖片。

### 互動簡報網頁 HTML

先詢問網頁模式：

1. 首頁總覽資訊圖型
2. 逐頁圖卡教學型
3. 首頁大綱總覽＋逐頁圖卡型

- 選擇「首頁總覽資訊圖型」時，使用已安裝的 `$content-to-slide-webpage`，完整遵循其三階段、資訊圖與單一離線 HTML 契約。不要在本 Skill 中自行簡化或覆寫它。
- 選擇「逐頁圖卡教學型」時，讀取 [HTML 逐頁圖卡型規格](references/html-page-visual.md)。封面與內容頁使用一致的完整 AI 資訊圖視覺，不得以 Emoji、CSS 小插圖或零散圖示代替；正文維持上方直向文字重點、下方完整資訊圖。
- 選擇「首頁大綱總覽＋逐頁圖卡型」時，讀取 [HTML 首頁大綱總覽＋逐頁圖卡型規格](references/html-outline-overview-visual.md)。首頁提供課程大綱、可點擊放大的總覽資訊圖縮圖及逐頁入口；內容頁維持上方直向文字重點、下方完整 AI 資訊圖。

HTML 模式已決定圖文配置，不再詢問「純文字、純圖片、文字加圖片」。三種 HTML 都要詢問風格。

## 風格選擇

提供以下五種常用風格與「參考使用者上傳樣式」：

1. 親切科技風
2. 課堂活潑風
3. 學術簡潔風
4. 編輯敘事風
5. 深色舞台風
6. 參考使用者上傳的圖片、PPTX、PDF 或網頁

若選擇第 6 項但尚未提供參考素材，才要求上傳。只借鑑配色、密度、字體性格、媒材與形狀語言，不複製標誌或受保護版面。

## 執行與確認

- 完成選項收集後，預設連續完成分析、規劃、生成、組裝與驗證。
- 使用者要求分階段檢視時，在內容大綱及視覺規格完成後暫停，待核准再生成。
- 圖片數量依獨立概念、步驟數、比較維度與資訊密度決定，不依原文字數決定。
- 圖片文字有誤時重新生成或編輯圖片；不得把錯字原樣交付。
- 最終只交付選定成品與必要報告，不留下暫存 JSON、提示詞、擷取內容或中間圖片，除非使用者要求保留。

## 成果回報

回報來源、使用者選擇、成品絕對路徑、頁數或圖片數量、驗證結果，以及原文未提供或仍不確定的事項。
