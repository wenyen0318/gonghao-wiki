# 共好 Wiki（保育共生地知識庫）

期末專案「共好」（保育共生地申請輔助網站）的知識來源。用 Karpathy 的 **LLM Wiki** 模式維護：每一句事實都標注來源 [S#]，計畫書小助手只能用這裡的內容給建議與起草。

- 📚 Wiki 目錄：[wiki/index.md](wiki/index.md)
- 由第十週作業 [oecm-wiki01](https://github.com/wenyen0318/oecm-wiki01) 延伸：刪除案例與首批成果頁，新增 S8 與第二章撰寫指引 5 頁。

## 結構

```
AGENTS.md / CLAUDE.md   schema：Wiki 的規則（ingest / query / lint / 小助手）
raw/                    8 張來源卡（S1–S8）
wiki/                   概念頁、第二章撰寫指引（howto-2-1～2-5）、index.md、log.md、open-questions.md
scripts/check_wiki.py   檢查器：每句有來源、連結沒壞、新頁進 index
```

## 檢查

```bash
python3 scripts/check_wiki.py
```

## 小助手怎麼讀

Colab 用 raw 網址讀頁面，例如：
`https://raw.githubusercontent.com/wenyen0318/gonghao-wiki/main/wiki/howto-2-1-site.md`

---
國立臺灣大學「生成式 AI：文字與圖像生成的原理與實務」期末專案
內容整理自農業部林業及自然保育署、CBD、IUCN 等公開資料；實際規定以主管機關公告為準。
