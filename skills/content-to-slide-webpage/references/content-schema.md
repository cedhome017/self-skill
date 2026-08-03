# 課程資料契約

## 頂層結構

```json
{
  "schemaVersion": "1.2",
  "source": {"type": "webpage", "title": "來源標題", "reference": "https://example.com"},
  "theme": {"preset": "friendly-tech", "mode": "light"},
  "courseTitle": "課程名稱",
  "courseSubtitle": "課程簡介",
  "targetAudience": "適合對象",
  "learningObjectives": ["目標一", "目標二", "目標三"],
  "chapters": []
}
```

前三個延伸欄位可省略。其餘頂層欄位必須存在。不要加入來源未提供的預估閱讀時間、預估授課時間或其他時長欄位。每章包含 `chapterId`、`chapterNumber`、`chapterTitle`、`chapterDescription`、`slides`。章節與投影片 ID 必須唯一；每章第一頁為 `cover`，最後一頁為 `summary`。

## 頁面類型

- `cover`: `title`, `subtitle`; 可選 `guidingQuestion`。
- `concept`: `title`, `content`; 可選 `bullets`。
- `cards`: `title`, `cards`; 卡片含 `title`, `content`，可選 `icon`。
- `steps`: `title`, `steps`; 每步含 `step`, `title`, `content`。
- `comparison`: `title`, `left`, `right`, `conclusion`; 左右含 `title`, `points`。
- `example`: `title`, `situation`, `explanation`, `takeaway`。
- `warning`: `title`, `content`; 可選 `bullets`。
- `summary`: `title`, `bullets`, `conclusion`。
- `quiz`: `question`, `options`, `answer`, `explanation`。

每頁另需唯一 `id` 與 `type`。可增加受控 `layout`，但只使用模板已支援的值。

內容 JSON 描述語意，不負責修正視覺版面。`concept.content` 是導讀或小標題，`concept.bullets` 是項目；`example.situation`、`explanation`、`takeaway` 是三個並列語意區塊。字級、粗細、圖示同行、三欄或 2×2 排列，以及 CSS 作用域均由 HTML renderer 處理。不要為了解決字體或欄位寬度問題而擴充 Schema。

## 內容限制

- 標題盡量不超過 20 個中文字；主要說明約 30–100 字。
- 條列最多 5 項，每項盡量不超過 30 字。
- `cards` 2–4 張，每張說明盡量不超過 50 字。
- `steps` 3–6 步；`quiz.options` 3–4 項。
- `quiz.answer` 必須完全等於其中一個選項。
- 一頁一個核心重點；內容過多時拆頁。

## 驗證規則

JSON 可解析、必要欄位與型別正確、ID 唯一、章節首尾正確、頁型均受支援、數量符合限制、測驗答案存在，且所有事實可追溯至來源。
