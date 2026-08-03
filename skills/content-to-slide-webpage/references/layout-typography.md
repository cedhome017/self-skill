# 投影片版面與文字層級

## 語意與字級

- 首頁課程名稱使用 H1。
- 每張詳細投影片的主標題使用 H2；不要因為單頁顯示就改成 H1。
- 卡片標題、步驟標題，以及案例的「情境／做法／重點」使用 H3。
- 正文與項目使用一般字重。導讀或小標題可與項目同尺寸但必須較粗，或比項目大一級。
- 不要讓項目文字比其導讀、小標題或 H3 更大、更粗。
- 同一語意角色跨 `concept`、`cards`、`steps`、`example`、`warning`、`summary` 保持相同字級與行高。

建議比例：H1 48–72 px、H2 40–56 px、H3 22–28 px、導讀 22–26 px、正文與項目 18–20 px。用 `clamp()` 響應式縮放，手機不得小於 16 px。

## 區塊排列

- 2 個區塊：兩欄。
- 3 個區塊：三欄。
- 4 個區塊：2×2。
- 5–6 個區塊：優先拆頁；確有必要時使用 3×2。
- 約 800 px 以下改為單欄。
- 只有內容本身是步驟、時序或因果流程時，才使用垂直時間軸；不要只因為有 4 項就全部上下堆疊。

投影片主標題必須獨占上列；中下區域再放等寬區塊。卡片高度一致，但不要用窄高欄位換取並列。

## 圖示與標題

- 卡片有圖示時，圖示與 H3 標題放在同一橫列，正文另起一列。
- 同一頁的同層級區塊統一使用或不使用圖示。
- 案例頁若其他卡片頁採圖示系統，為「情境／做法／重點」配置語意清楚且一致的小圖示。
- 圖示是輔助，不取代文字標題；設 `aria-hidden="true"`，避免重複朗讀。

## CSS 作用域

產生器常讓外層頁框與內層元件同時帶有頁型 class，例如：

```html
<div class="frame cards">
  <h2>頁面標題</h2>
  <div class="cards">...</div>
</div>
```

不要使用未限定的 `.cards { display:grid }`、`.steps { display:grid }` 或 `.example { display:grid }`，否則外層 frame 也會成為網格，造成標題被擠到左欄與卡片窄高。使用直接子層：

```css
.frame.cards,
.frame.steps,
.frame.example { display: block; }

.frame.cards > .cards { display: grid; }
.frame.steps > .steps { display: grid; }
.frame.example > .example { display: grid; }
```

更佳做法是讓外層使用 `page-cards`，內層使用 `card-grid`，從命名上避免碰撞。

## JSON 與 HTML 的責任

JSON 保存內容語意與順序；HTML renderer 決定標籤、字級、字重、圖示位置、網格欄數與響應式行為。當內容已正確分成 `content`、`bullets`、`cards`、`steps` 或案例三欄時，版面錯誤應修 renderer 或 CSS，不要修改 Schema。
