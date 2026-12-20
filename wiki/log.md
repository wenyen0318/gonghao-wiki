# 操作紀錄（log）
> 格式：`## [日期 時間] 動作 | 對象`。用 `grep "^## \[" wiki/log.md` 可以看全部紀錄。

## [2026-11-23 20:15] discuss | 主題與範圍
- 先討論、後生成：與作者確認主題為「臺灣保育共生地（陸域 OECM）」，延續期末專案（保育共生地申請協助平台）。
- 讀者設定：不熟生態與法規的人。簡報題目：「什麼是保育共生地？」。
- 頁面規劃（討論後定案）：概念（定義、與保護區比較、CBD 標準、30x30）→ 臺灣（背景、條件、價值、申請、認證後）→ 成果與案例。
- 來源原則：官方（林保署、CBD、IUCN）優先，新聞只補案例和最新數字。

## [2026-11-23 20:25] ingest | S1 CBD 決議 14/8
- 重點：OECM 定義、四大判斷標準。→ 新增 what-is-oecm、cbd-criteria。

## [2026-11-23 20:26] ingest | S2 IUCN-WCPA 2019 指引
- 重點：「看結果不看目的」、場域層級工具、知情同意。→ 更新 what-is-oecm、cbd-criteria、protected-area-vs-oecm。

## [2026-11-23 20:27] ingest | S3 昆明—蒙特婁框架目標 3
- 重點：30x30、OECM 可計入。→ 新增 30x30。

## [2026-11-23 20:28] ingest | S4 保育共生地認證方案（114/5/26）
- 重點：緣起、四項條件、九類保護區、5 年一期。→ 新增 taiwan-background、certification-criteria、biodiversity-values、application-process、after-certification。

## [2026-11-23 20:29] ingest | S5 林保署 FAQ（115/7/24）＋ 115 年 7 月版申請書
- 重點：中文名稱由來、臺灣 30% 目標、受理期間、不限面積。
- ⚠️ 衝突：申請書的價值類別只有 6 類，和 S4 的 7 類不同 → open-questions Q2。

## [2026-11-23 20:30] ingest | S6 首批成果記者會（115/3/25）＋中央社
- 重點：65 案、2,916 公頃、審查工作量、草鶚與玉山瓦拉米案例。→ 新增 first-wave-results、case-studies。

## [2026-11-23 20:31] ingest | S7 第二波受理新聞（115/7/27）
- ⚠️ 衝突：寫「61 處」認證，和 S6 的 62 案不同 → open-questions Q1。

## [2026-11-23 20:36] lint | 第 1 輪
- ❌ 1：index 連到不存在的 [[log]]（log.md 還沒建）→ 建立本檔。
- ⚠️ 14：12 個是檢查器把清單編號「1.」和 [[30x30]] 連結當成數字（誤判）→ 修正 check_wiki.py；1 個是真的漏標（62／61 那行沒標來源）→ 補上 [S6][S7]。
- 第 2 輪：✅ 全部通過。

## [2026-11-23 20:50] query | 製作教學簡報「什麼是保育共生地？」
- 依 index 挑頁，教學順序：為什麼需要 → 是什麼 → 怎麼判斷 → 臺灣怎麼做 → 案例 → 回顧＋小測驗，共 16 張，每張標 data-wiki。

## [2026-11-23 20:55] check | 簡報數字對應
- 第 1 輪 ❌：s-sources 的「2018」不在標註頁 index.md → 屬於 Wiki 缺資料，回頭在 index 來源清單補上年份。
- 第 2 輪 ✅。

## [2026-11-23 21:00] check | 簡報文字主張（逐張核對）
- 抓到 2 處 Wiki 外的說法（「繁殖、度冬、遷徙停棲」「廊道、跳島」）→ 改寫成 Wiki 裡有的敘述。
- 新增規則到 AGENTS.md §5：先列大綱句子再生成；數字檢查後要做文字檢查。

## [2026-11-23 21:05] check | 版面
- 手機版取材說明被翻頁按鈕蓋住 → 修 CSS。最後完整檢查 ✅。

## [2026-12-18 01:30] ingest | S8 115 年 7 月版申請書、經營計畫書全文
- 先討論：期末專案「共好」第 3 關需要第二章撰寫指引，使用者同意新增 S8 與 5 個 howto 頁。
- 新增 howto-2-1-site、howto-2-2-land-use、howto-2-3-values、howto-2-4-services、howto-2-5-threats；index 新增「撰寫經營計畫書」分類。
- open-questions Q2 補充：S8 前言第 2 點與原第 7 類可能有關，官方未明說，維持待查。
- check_wiki.py 第 1 輪：⚠️ 1（howto-2-3-values 一行有數字沒標來源）→ 補 [S8]；第 2 輪 ✅。

## [2026-12-18 17:10] fork | 建立期末專案 gonghao-wiki
- 從 oecm-wiki01 複製 raw/、wiki/、AGENTS.md、check_wiki.py；不帶第十週的 slides/、docs/、網站首頁。
- 刪除 case-studies、first-wave-results（案例改放「共好」網站的成功案例頁）；移除 taiwan-background 與 index 中指向它們的連結。
- S6、S7 來源卡保留（application-process、biodiversity-values 等頁仍引用）。
- AGENTS.md：下游用途改為「共好」計畫書小助手，簡報規則換成小助手規則。

## [2026-12-21 01:45] fix | S6 錯字
- raw/S6 的場域名稱「草鶚」是錯字，依作者指示改為「草鴞」（林保署官方場域名稱：高屏溪流域草鴞復育棲地）。raw/ 原則上不修改，這次只改錯字，內容不變；上面的舊紀錄保留原樣。
