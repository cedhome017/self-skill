# self-skill

這個儲存庫專門保存個人設計、依工作情境調整，或只供自己使用的 Codex Skills。

## Skills

| Skill | 用途 |
|---|---|
| `content-to-slide-webpage` | 將文字、文件、網頁、影音或 YouTube 內容轉成單一離線互動簡報網頁 |

## 目錄結構

```text
self-skill/
└── skills/
    └── content-to-slide-webpage/
        ├── SKILL.md
        ├── agents/
        ├── assets/
        ├── references/
        └── scripts/
```

## 安裝單一 Skill

將需要的 Skill 資料夾複製到個人 Codex skills 目錄：

```text
C:\Users\<你的帳號>\.codex\skills\<skill-name>\
```

每個 Skill 的根目錄必須直接包含 `SKILL.md`。

## 維護原則

- 一個 Skill 使用一個獨立資料夾。
- 自製 Skill 統一放在 `skills/`。
- 更新後先執行結構與功能驗證，再提交至 GitHub。
- 不提交密碼、API Key、Token、Cookie 或其他私人憑證。
