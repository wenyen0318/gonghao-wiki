# AGENTS.md — 共好 Wiki（保育共生地知識庫）的規則

> 這份是 Wiki 的 **schema**。AI（Claude、Codex…）每次 ingest、query 或 lint 前，都要先讀完這份檔案。
> `CLAUDE.md` 只用來匯入這份檔案，規則以這份為準。

## 1. 這個 Wiki 在做什麼

用 Karpathy 的 LLM Wiki 模式，替「臺灣保育共生地（陸域 OECMs）」建一個**會持續長大的知識庫**：

- **人負責**：挑來源、決定重點、最後判斷。
- **AI 負責**：讀來源、寫摘要、更新概念頁、維持交叉連結、記錄 log、跑檢查。
- **讀者**：不熟生態或法規的人（土地所有人、社區、企業 ESG 人員、修課同學）。
- **下游用途**：期末專案「共好」（保育共生地申請輔助網站）。網站的 Wiki 頁直接展示本 Wiki；計畫書小助手（Colab）從 GitHub 讀本 Wiki，第 3 關給撰寫建議、第 4 關起草第二章都只能用本 Wiki 的內容。
- **由來**：從第十週作業 oecm-wiki01 複製，刪除案例與首批成果頁（案例改放網站的成功案例頁），新增 S8 與第二章撰寫指引頁。

## 2. 三層結構

```
raw/        第 1 層：原始來源卡（不可改）。一個來源一張卡：書目、網址、日期、重點摘錄（用自己的話）
wiki/       第 2 層：AI 維護的知識頁。每頁一個概念，所有事實都標來源 [S#]
AGENTS.md   第 3 層：schema（本檔）
```

工具：

```
scripts/check_wiki.py   檢查器（Wiki lint）
```

## 3. 檔案格式

### 3.1 來源卡 `raw/S#-<slug>.md`

```markdown
---
id: S4
title: 保育共生地認證方案
publisher: 農業部林業及自然保育署
date: 2025-05-26
url: https://...
type: official | international | news
---
## 重點（用自己的話）
- ...
## 需要注意
- 與其他來源的差異、版本問題
```

- `raw/` 一旦建立**不再修改內容**；要更正就新增一張來源卡。
- 不貼原文段落；直接引用要用「」並少於 15 字。

### 3.2 Wiki 頁 `wiki/<slug>.md`

```markdown
---
title: 頁面標題
sources: [S1, S4]
updated: 2026-11-23
---
# 頁面標題
一句話摘要。

正文……每一句事實後面標 [S#]。
相關頁面用 [[slug]] 連結。
```

- **每一句事實都要有 [S#]**，且 S# 必須出現在 frontmatter 的 `sources`。
- **數字照來源寫**，不自行加總或換算。
- 兩個來源說法不同時，**兩個都寫**，並登記到 `wiki/open-questions.md`，不要自己挑一個。
- 連結只能指向存在的頁面；新頁面一定要加進 `wiki/index.md`。

### 3.3 特殊檔案

| 檔案 | 用途 |
|---|---|
| `wiki/index.md` | 內容目錄：每頁一行（連結＋一句摘要），依分類排列。每次 ingest 都要更新。 |
| `wiki/log.md` | 時間序紀錄。每筆用 `## [YYYY-MM-DD HH:MM] 動作 \| 對象` 開頭，方便 `grep "^## \["`。 |
| `wiki/open-questions.md` | 來源互相矛盾、或還沒查證的事項。 |

## 4. 三種操作

### Ingest（加入一個來源）
1. **先討論**：讀來源後，先列出 3–5 個重點和「打算更新哪些頁」，給人確認。
2. **後生成**：建立 `raw/S#-*.md` → 更新或新增 wiki 頁 → 更新 `index.md` → 寫 `log.md`。
3. 遇到和既有頁面衝突的數字或規定 → 寫進 `open-questions.md`。
4. 跑 `python3 scripts/check_wiki.py`。

### Query（用 Wiki 回答問題 / 給撰寫建議 / 起草）
1. 先讀 `wiki/index.md` 找相關頁，**只用 Wiki 內容回答**，不憑記憶補充。
2. Wiki 沒有的就說沒有，並建議要 ingest 什麼來源。
3. 好的回答可以存回 Wiki 成新頁（例如比較表）。

### Lint（健康檢查）
跑 `python3 scripts/check_wiki.py`，修到沒有 ❌ 為止；⚠️ 要嘛修掉，要嘛寫進 `open-questions.md` 說明原因。

## 5. 給計畫書小助手用的規則

- 小助手只把相關頁送給 LLM（對照表在小助手程式的 `TOPIC_PAGES`）；頁面改名或新增時，要同步更新對照表。
- `howto-*` 頁是「第二章撰寫指引」，一節一頁；內容只寫申請書範本要求的事，不寫範本沒有的操作教學。
- LLM 產生的建議或草稿，數字與網址必須能在引用的頁找到（由小助手的 verify_guidance / verify_draft 檢查）。

## 6. 完成前檢查清單

- [ ] `python3 scripts/check_wiki.py` 沒有 ❌
- [ ] 新頁都在 `index.md`；`log.md` 有這次的紀錄
- [ ] 矛盾的資料已登記在 `open-questions.md`
- [ ] 新增或改名的頁已同步到小助手的 `TOPIC_PAGES`
