# 簡報大綱（2026/12/08 改版）

這份檔案記錄期末簡報的新架構、每一段要回答什麼問題，以及現有頁面搬到哪裡。
組員改自己的段落前先看這份，避免內容重複或漏掉。

## 新架構

| # | 段落 | 這段要回答的問題 | 負責人 |
|---|---|---|---|
| 00 | 封面 | 公司、評等 BUY、目標價 NT$657（+13%）、一句理由 | 已做好，組員名字待填（`build_deck.py` 的 `cover()`） |
| 01 | Conclusion | 評等、目標價和建議是什麼？ | （待填） |
| 02 | Introduction | 日月光是什麼公司？營收、獲利和現金流長什麼樣子？ | （待填） |
| 03 | Investment thesis 1：LEAP growth | LEAP（先進封裝）營收會長多快？成長從哪裡來？ | （待填） |
| 04 | Investment thesis 2：LEAP sustainability | 這個成長能撐多久？台積電會不會收回、客戶夠不夠分散？ | 林冠丞 |
| 05 | Investment thesis 3：Competitors | 對手追得上嗎？誰是真正的威脅？ | 林冠丞 |
| 06 | Governance | 公司治理和股利政策有沒有問題？ | （待填） |
| 07 | Valuation | 目標價怎麼算出來？不同方法是否一致？ | （待填） |
| 08 | Risk | 什麼情況下目標價會下修？會下修多少？ | （待填） |
| 09 | Back to conclusion | 回到結論：三個投資論點與建議 | （待填） |

負責人請各自填上。

## 現有頁面搬到哪裡（建議，各段負責人確認）

| 新段落 | 目前的頁面 | 要調整的地方 |
|---|---|---|
| 01 Conclusion | 01 Conclusion | Conclusion 已依使用者截圖完成：評等與目標價、四張財務圖、按 03–05 順序排列的三句投資論點。市場共識 12/09 移到 9-2（09 之後）：我們的目標價與預估 vs 3Q26 法說前後的券商報告（元大 10/29、富邦 10/30、廣發 10/20） |
| 02 Introduction | 依使用者 12/08 最新原稿更新為 2-1～2-5：價值鏈、集團結構、ATM/LEAP mix、商業模式、服務營收驅動 | 第 2 章 Company overview 保留原稿前 5 頁順序 |
| 03 Thesis 1 | Investment Thesis 總覽置於本章分隔頁之前；本章正文為原稿 3-2～3-9：CoWoS 示意與類型、兩種服務模式、外包需求、Full Process、營收成長、毛利率、現金流 | 分隔頁改為「Investment thesis 1 · LEAP growth」，格式與第 4/5 章一致。總覽 02/03 欄位使用第 4/5 章的名稱與結論 |
| 04 Thesis 2 | 4-1 Xintec、4-2 Full-process customers | 已改名為「Investment thesis 2 · LEAP sustainability」。維持兩頁；「台積電會繼續外包」在 4-1 講稿口頭說明，不另做一頁 |
| 05 Thesis 3 | 5-1 Market share、5-2 Peer screen、5-3 Threats | 已改名為「Investment thesis 3 · Competitors」。5-3 只點出威脅（精材、SoIC、需求放緩、Amkor），不寫價格；價格影響交給 08 Risk |
| 06 Governance | 6-1、6-2 | 不變 |
| 07 Valuation | 7-1～7-4 | 不變 |
| 08 Risk | 7-5 Risk: 2023 stress test（從 Valuation 移出）；附錄 A-5、A-6 可視需要提到正文 | 新的一段，需要分隔頁 |
| 09 Back to conclusion | 08 Back to conclusion | 編號從 08 改為 09；回顧的三個重點改成三個投資論點 |
| 附錄 | 既有 A-1～A-7；新增 A-8～A-11 | 既有頁面不變，將使用者指定的 `ASE_Appendix.pptx` 4 頁依序放在最後：LEAP build-up、WoS 推導、Full Process 客戶組成、LEAP 定義 |

## 段與段之間的分工（避免重複）

- **03 講「會長多少」**，04 講「能撐多久」。台積電 CoWoS 外包、全製程的規模放 03；04 只談成長延續的條件（台積電持續外包、全製程客戶結構、精材分走的量）。
- **05 講對手**，08 講整體風險。5-3 會順帶點出需求放緩，但只說會影響哪些業務；敏感度和目標價變化由 08 Risk 負責。
- **價格影響只放在 07、08**（敏感度、壓力測試）。03–05 只講對營運數字的影響，不寫目標價。

## 編號與做法

- 段落編號照上表：Risk 是新的 08，回到結論變成 09。
- 改投影片照 `README.md` 的協作規則：改 `_build/build_deck.py`，再執行 `python -I _build/build_deck.py`；每個人在自己的分支改，改完開 PR。
- 講稿照 `script_edit.md` 的格式更新。
