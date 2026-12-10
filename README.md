# Slides：期末簡報（html-ppt + GSAP）

**簡報本體：`index.html`**。段落架構與分工見 `OUTLINE.md`（2026/12/08 改版）。目前共 51 頁。
第 2 段 Company overview：分隔頁＋5 頁；之後放 Investment Thesis 總覽，接著第 3 段 Investment thesis 1 · LEAP growth：分隔頁＋8 頁。正文採用使用者最新指定的 `ASE_Investment_Thesis_Final.pptx`，總覽依使用者要求移到第 3 章前。
第 4 段 Duration、第 5 段 Competition、第 6 段 Governance、第 7 段 Valuation 保留既有內容。
01 Conclusion 已依使用者提供的截圖重建：BUY／股價／目標價／上漲空間、4 張財務展望圖，以及 3 句投資論點。市場共識仍是預留頁。既有附錄 A-1～A-7 保留，使用者指定的 `ASE_Appendix.pptx` 4 頁接在簡報最後（導覽標籤 A-8～A-12，原稿第 4 頁 12/09 拆成 A-11、A-12；原稿頁尾 A1～A4 保留）。
Conclusion 由 `_build/conclusion.py` 產生，使用灰藍底、深藍文字、白色區塊；歷史值為灰色、預估值為藍色。財務數字及 4 Dec 2026 股價日期保留截圖口徑，輸入數列與來源圖片雜湊記錄在 `_build/data/conclusion_source.json`，參考圖為 `_build/source/Conclusion_reference.png`。

**A-13 年度營收與 YoY（12/10）**：位於附錄內、Non-LEAP 動能頁之前。2026E～2028E 每年各放 Revenue／YoY 兩欄；營收為 NT$bn、小數一位，LEAP 下縮排保留 leading packaging、leading testing、CPO。數字依使用者指定的 Consolidated Overview 截圖，2025 年僅供計算 2026E YoY。程式在 `_build/annual_revenue_appendix.py`，原始 NT$mn 數列、計算方式與來源雜湊在 `_build/data/annual_revenue_source.json`，截圖保存在 `_build/source/Annual_revenue_reference_20261210.png`。頁面靜態呈現。

**A-14 Non-LEAP 成長來源（12/10）**：附錄最後一頁，兩個等寬區塊統一使用原生 SVG 封裝剖面圖，各留三個結構標籤、用途與需求動能兩句。左側為 FCBGA／資料中心交換器，右側為 PMIC／QFN 封裝例子。底部保留車用與工控緩步復甦，作為額外需求支撐；「緩步」為定性表述。產品型號及管理層 general market 成長超過 20% 的期間與範圍移至備註，不等同模型 Non-LEAP 的精確成長率。圖為概念示意，不宣稱具體產品的日月光訂單。程式在 `_build/non_leap_appendix.py`，來源與解讀範圍在 `_build/data/non_leap_sources.json`，頁尾保留精簡來源、備註保留完整連結。進頁全部顯示。

第 2、3 段由 `_build/company_economics_pptx.py` 讀取原稿匯出頁面；圖表、標題、內文、數字與來源列皆依最新 PPTX 原樣保留。這 14 頁右上角的原稿頁碼依使用者先前要求隱藏，遮罩位置記錄於逐頁來源資料；播放、總覽與講者模式皆適用。追加附錄由 `_build/appendix_pptx.py` 讀取第二份原稿。
兩份可編輯原始 PPTX 位於 `_build/source/`；逐頁文字、原稿講者備註、遮罩及檔案 SHA-256 記錄在 `_build/data/company_economics_pptx.json` 與 `_build/data/appendix_pptx.json`。顯示用圖為 PowerPoint 匯出的 2560×1440 PNG，向量 SVG 另存於對應素材資料夾。新匯入頁面靜態呈現，方向鍵切頁、總覽與講者模式維持可用；不套用舊 12 頁版本的改寫標題或動畫座標。Investment Thesis 總覽的 01/02/03 列由 HTML 統一字級、灰藍配色與 Investment thesis 1/2/3 標題格式；第 2/3 項與第 4/5 章共用同一份章節名稱和結論；原始 PPTX 保留供追溯。第 3/4/5 章皆使用相同的投資論點分隔頁樣式。
更新這些頁面時請修改原始 PPTX、重新匯出對應頁面並更新來源記錄。原有 `_build/company_economics.py` 繼續供第 4 段及既有附錄使用；這些章節的模型數列及其他組員內容保留。
現金流頁左圖依使用者要求改為 NT$bn，原 NT$mn 數值除以 1,000 後四捨五入至整數；曲線位置與右側說明保留。此頁使用 `_build/source/ASE_Investment_Thesis_Final_bn.pptx` 匯出的 `slide-14-bn.png/svg`，逐項修改與修訂檔雜湊記錄在來源資料的 `render_source`，原稿及完整精度數字保留供追溯。
LEAP 營收成長頁左圖同樣以 NT$bn 呈現，營收標籤與刻度保留一位小數；成長率百分比與右側說明不變。此頁使用同一份修訂 PPTX 的 `slide-12-bn.png/svg`，原始營收精度和繪圖位置保留。

其他章節維持風格 J · Navy Card 與 H 樣式分隔頁，以及原有逐步動畫。第 2、3 段則使用指定 PPTX 的原稿版面。

**3-1 3D CoWoS 頁（12/09）**：用 three.js 畫的寫實立體封裝（鏡頭固定不旋轉），第一下拆層加標籤，第二下鏡頭拉近，用藍框框出日月光負責的 WoS（C4 凸塊、基板、BGA 錫球）。程式原始碼在 `_build/cowos3d/cowos3d.src.js`，打包成 `assets/cowos3d.js`（已提交，平常重建簡報不需要 Node）。要改 3D 才需要：在 `_build/cowos3d/` 執行 `npm install` 再 `npm run build`。講者模式預覽、列印與沒有 WebGL 的電腦會自動改顯示原本的平面示意圖。

改內容請改 `_build/build_deck.py` 再執行 `python -I _build/build_deck.py`，不要直接改 `index.html`（會被覆蓋）。
組員自己的頁面也可以直接寫在 `build_deck.py` 的 `build()` 裡，照 `chart_slide()` 或 `placeholder()` 的格式。

風格樣張在 `samples/index.html`（三輪，共 17 款），只供參考。

## 組員待辦

做完請把 `[ ]` 改成 `[x]`。要改投影片時，照下方「協作規則」開分支。

### 組員處理

- [ ] **結論段講稿，第 35、36 頁**：順序不變，最後結束在 9-2 券商共識。第 35 頁刪掉結尾的 "Thank you."；第 36 頁結尾加 "So even with a more conservative method, we still see 13 percent upside: BUY. Thank you."（所以即使用比較保守的方法，仍有 13% 的上漲空間：買進。謝謝。）
- [ ] **投影片 3-8，第 17 頁標題**：標題 "Strong Cash Generation Supports Capacity Expansion" 說現金流強，但 6-2（第 27 頁）說借錢發股利，互相矛盾。建議改成 "Heavy capex keeps free cash flow negative until 2028E"。
- [ ] **投影片 6-1，第 26 頁標題**：標題說五題過四題，但標籤只有兩題是 Fair／Clean，另外是 Watch、Neutral、Flag 各一。建議改成 "Governance is acceptable; the one red flag is a dividend above free cash flow"；06 分隔頁講稿的 "Four of the five governance questions … are fine" 也要一起改。
- [x] **投影片 3-5，第 14 頁**：依使用者 12/10 最後確認，2026E 總量維持 1,394k，TSMC（灰色）改為 1,156k、Non-TSMC（淺綠色）改為 238k，柱內比例同步調整；2027–28E 不變，備註中的 2027E Non-TSMC YoY 隨基期修正為 100.4%。數列與修正來源記錄位於 `_build/data/cowos_demand_20261210.json`；`_build/source/CoWoS_2026_update.png` 保留先前截圖供追溯。
- [ ] **投影片 3-6，第 15 頁**：2026E 日月光全製程 122k 是客戶片數加總（第 144–149 列），55% 塞在 4Q26（67.1k，滿載產能 45k）；4Q26 以滿載計全年約 100k，若下修，3-6 的 4.8× 與 2026E 營收要跟著改。
- [ ] **投影片 8-1，第 34 頁風險表**：表還在用舊基準。「我們的」全製程利用率 91% ＝ 95.5% × 0.95，但最終版模型（`3711_Model_Alltime_final.xlsx`）的基準已沒有 −5%（Sales-buildup CU167 = 1），應該約 95%。請用最終版重算整張表（主流 ATM 2028E 也從 NT$601.2bn 變成 596.0bn）；左上角 NT$657 不變，其他格會略低。講稿的 "from our 91 percent" 和附錄寫 "60% vs. 91%" 的那頁也要一起改。

### 組內一起決定

- [ ] **Amkor 數字矛盾**：高盛 2028E 總量 3,306 千片固定，非台積電部分只剩約 726 千片，日月光全製程占 77%；和廣發的 Amkor 55 kwpm 產能對不上，要組內決定改哪個。
- [ ] **要不要修模型**：4Q26E 全製程出貨超過產能（149%）、第 98 列註解過時。

## 協作規則（請務必遵守）

1. **不要直接在 `main` 上改。** 每個人開自己的分支，改完確認沒問題，再合併回 `main`。
2. **每次開始改之前，一定要先做兩件事：**
   - **確認有沒有還沒合併的 PR。** 到 GitHub 的 Pull requests 頁面看（或執行 `gh pr list`）。如果有人正在改同一段或同一個檔案，先等那個 PR 合併，或先跟對方說好再動手，避免改到一半才發現衝突。
   - **抓最新的 `main`。** 先拉一次 `main`，再從最新的 `main` 開分支或更新自己的分支。

### 每次開工

```bash
gh pr list                    # 先看有沒有還沒合併的 PR（或到 GitHub 的 Pull requests 頁面看）
git checkout main
git pull                      # 先確認版本：把 main 更新到 GitHub 上的最新版
git checkout -b 你的名字-要改的東西   # 例：git checkout -b amy-valuation
```

如果分支已經開過、要接著做：

```bash
gh pr list                    # 一樣先看有沒有還沒合併的 PR
git checkout main && git pull
git checkout 你的分支
git merge main                # 把別人已合併的最新內容帶進來
```

### 改完、合併前

1. 改 `_build/build_deck.py`，執行 `python -I _build/build_deck.py` 重建 `index.html`。
2. 用瀏覽器打開 `index.html`，從頭按到尾：自己的頁面正常、動畫順序對，**別人的頁面也沒被弄壞**。
3. 提交並推上 GitHub：

   ```bash
   git add -A
   git commit -m "簡短說明改了什麼"
   git push -u origin 你的分支
   ```

4. 到 GitHub 開 Pull Request（分支 → `main`），請至少一位組員看過再按 Merge。
5. 合併後，大家下次開工照「每次開工」先 `git pull`。

### 小提醒

- **講稿**：直接改 `script_edit.md`（一頁一段，`## data-title` 底下寫 `### 中文標題`、`### English`、`### 中文`，格式見檔頭說明），再執行 `python -I _build/build_deck.py`，投影片的講者備註和 `script.md` 會一起更新。「Click one / two …」的次數要等於該頁的動畫步驟數，對不上時重建會印出提醒。`script.md` 是產生出來的（每頁講稿、各段時間、金額對照），不要手動改。還沒搬進 `script_edit.md` 的頁面，講稿仍在自己段落 build 程式的 notes 裡，中文在 `_build/data/講稿_zh.json`；要搬，照格式在 `script_edit.md` 加一段即可。`script.md` 目前收第 4–7 段；要放自己的段落，在 `_build/make_script.py` 的 `INCLUDE` 加段落編號，講者名字填在 `SPEAKERS`。開 PR 前看一下「數字對照」，同一件事不同頁的數字要一致。
- `index.html` 是產生出來的檔案。合併時如果它衝突，先解決 `build_deck.py` 的衝突，再重新執行 build 產生 `index.html`，不要手動修 `index.html`。
- 每個人只改自己負責段落的程式碼，避免動到別人的函式，衝突會少很多。
- 不確定時先問，不要用 `git push --force`。

## 怎麼播放

- 用 Chrome 或 Edge 直接開 `index.html`，不用上網，字型與 GSAP 都在 `assets/`。
- → / 空白鍵：播放本頁下一個動畫步驟；步驟播完才換頁。← 回上一頁。
- F 全螢幕、S 簡報者模式（逐字稿＋下一頁＋計時）、O 總覽。

## 結構

| 路徑 | 用途 |
|---|---|
| `assets/base.css`、`runtime.js`、`themes/` | html-ppt-skill 原檔（勿改） |
| `assets/deck.css` | 本簡報共用的版面：標題、圖表、重點欄、來源列 |
| `assets/steps.js` | 逐步動畫：元素加 `data-step="1"`、`data-fx="rise"` 就會在第 1 次按 → 時出現 |
| `assets/fonts.css`、`fonts/`、`vendor/gsap.min.js` | 離線字型與 GSAP |
| `_build/build_samples.py` | 產生樣張（圖表數字來自 latest 模型，見檔頭註解） |
| `_build/build_deck.py` | 產生簡報本體 `index.html`（套用 `script_edit.md` 的講稿），最後順便產生 `script.md` |
| `_build/conclusion.py` | 第 1 章 Conclusion：評等、目標價、四張原生 SVG 財務圖及三句投資論點 |
| `_build/data/conclusion_source.json` | Conclusion 截圖數字、期間、單位與來源雜湊 |
| `_build/make_script.py` | 從 `index.html` 的講者備註產生 `script.md`（逐頁講稿、各段時間、金額對照） |
| `_build/script_edit.py` | 讀 `script_edit.md`，把講稿放進投影片，並檢查點擊次數 |
| `script_edit.md` | **可以直接編輯的講稿**（中英對照） |
| `script.md` | 自動產生的講稿，**不要手動修改** |
| `_build/company_economics_pptx.py` | 依指定 PPTX 匯出頁面組成第 2、3 段，含原稿講者備註 |
| `_build/appendix_pptx.py` | 將第二份 PPTX 4 頁追加於既有附錄最後 |
| `assets/investment-thesis-pptx/` | 新版第 2、3 段的高解析度 PNG 與向量 SVG |
| `assets/appendix_kevin/` | 使用者追加附錄的 PNG、SVG 與附錄需求說明 |
| `_build/source/ASE_Investment_Thesis_Final.pptx` | 新版第 2、3 段的可編輯原稿 |
| `_build/source/ASE_Appendix.pptx` | 追加附錄的可編輯原稿 |
| `_build/data/company_economics_pptx.json` | 逐頁來源文字、講者備註與來源／匯出檔案 SHA-256 |
| `_build/data/appendix_pptx.json` | 追加附錄的逐頁來源文字、講者備註與 SHA-256 |
| `_build/company_economics.py` | 保留第 4 段與附錄使用的既有模型圖表 |
| `_build/data/company_economics_source.json` | 既有模型圖表的歷史資料與來源，供追溯使用 |
| `_build/data/model_line_snapshot.json` | 指定 `_line.xlsx` 模型的數字快照、來源儲存格與檔案 SHA-256 |
| `_build/shoot.sh`、`shoot_deck.sh` | 用 headless Chrome 截圖檢查（樣張／本體） |
| `assets/appendix_<名字>/` | 每位組員放**附錄（Appendix）**素材的資料夾：照片、資料和頁面需求（見下方「附錄素材資料夾」） |

`data-fx` 可用：`rise`（預設）、`fade`、`grow-y`（長條長高）、`grow-x`、`draw`（線條畫出）、`count`（數字跳動，配 `data-to`）、`pop`。

## 附錄素材資料夾（`assets/appendix_<名字>/`）

每位組員在 `assets/` 下有一個自己的資料夾，名字用英文小寫，**只放簡報最後附錄（Appendix）要用的東西**。正文各段（00–09）的內容不要放這裡，照原本的方式寫在 `_build/build_deck.py` 或各段的 build 程式裡。

附錄要用的照片、圖表和資料都放進去，再請 AI 依照這些檔案轉成附錄頁。這個資料夾裡的檔案就是那幾頁附錄的參照來源。

| 資料夾 | 組員 |
|---|---|
| `assets/appendix_lin/` | 林冠丞 |
| `assets/appendix_ben/` | Ben |
| `assets/appendix_kevin/` | 黃振維 |

還沒有資料夾的組員，照 `appendix_<英文名字小寫>` 自己建一個，複製別人的 `notes.md` 過去，並在上表加一列。

### 放什麼

- **照片、圖片**：PNG、JPG、SVG，例如截圖、產品照、別人報告裡的圖。
- **資料**：Excel、CSV。請在 `notes.md` 寫明用哪張工作表、哪個範圍。
- **`notes.md`**：寫清楚每一頁要什麼，格式見檔案裡的範本：放在哪一段、標題（一句結論）、用哪些檔案、要呈現什麼、動畫順序、來源、講稿。

檔名用英文或數字，不要有空格，例如 `risk_2023_chart.png`。來源寫在 `notes.md`，標記方式和全組一樣，分【官方】【報導】【推論】。

### 請 AI 轉成投影片

照「協作規則」開自己的分支，再對 AI 說：「依照 `assets/appendix_<名字>/notes.md` 做附錄頁」。AI 會把內容寫進 `_build/build_deck.py`，加在附錄（A-1 之後）裡，再重建 `index.html`。

- 圖片在投影片裡用相對路徑引用，例如 `assets/appendix_ben/xxx.png`，所以**放進來以後不要改檔名、不要搬位置**。
- 投影片已經用到的檔案不要刪掉。要換圖就用同一個檔名覆蓋。
- 只改自己的資料夾，不要動別人的。
