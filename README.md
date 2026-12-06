# Slides：期末簡報（html-ppt + GSAP）

**簡報本體：`index.html`**（風格 J · Navy Card ＋ H 樣式分隔頁，2026/12/03 定案）。目前共 34 頁。
第 2 段 Company overview：分隔頁＋4 頁；第 3 段 Economics：分隔頁＋7 頁，改編自 `ASE_Company_Overview_Economics_English.pptx`。
第 4 段 Duration、第 5 段 Competition、第 6 段 Governance、第 7 段 Valuation 保留既有內容。
01 結論／市場共識、08 回到結論、附錄仍是由組員補充的預留頁。

第 2、3 段請改 `_build/company_economics.py`；公司歷史資料與原始講者備註位於 `_build/data/company_economics_source.json`。
oS / Full-process 營收與成長率直接共用 `build_samples.NT`，FCF 與股利共用 `gov_val` 數列。
模型數字以使用者指定的 `3711_Model_Final_latest_line.xlsx` 為準。可離線重建的來源快照位於 `_build/data/model_line_snapshot.json`，保留檔案 SHA-256、來源儲存格與完整精度；共用營收數列由此讀取。
3-6 使用相同年度口徑的 LEAP / ATM mix 與 ATM 毛利率（2024–25 model historical、2026–28E 預估）；3-7 的 FCF 定義與 6-2 相同，為營業現金流加全部投資現金流。oS ASP 取自模型 row 97，與依全年平均匯率倒推的 ASP 區分。

版面規則：一頁一張全寬圖、不放列點；結論寫在標題，重點用圖內標註逐步出現，細節放講者備註（英文，按 S）。

改內容請改 `_build/build_deck.py` 再執行 `python -I _build/build_deck.py`，不要直接改 `index.html`（會被覆蓋）。
組員自己的頁面也可以直接寫在 `build_deck.py` 的 `build()` 裡，照 `chart_slide()` 或 `placeholder()` 的格式。

風格樣張在 `samples/index.html`（三輪，共 17 款），只供參考。

## 協作規則（請務必遵守）

1. **不要直接在 `main` 上改。** 每個人開自己的分支，改完確認沒問題，再合併回 `main`。
2. **每次開始做事前，先確認自己是最新版本。** 先拉一次 `main`，再從最新的 `main` 開分支或更新自己的分支。

### 每次開工

```bash
git checkout main
git pull                      # 先確認版本：把 main 更新到 GitHub 上的最新版
git checkout -b 你的名字-要改的東西   # 例：git checkout -b amy-valuation
```

如果分支已經開過、要接著做：

```bash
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

- **講稿**：`講稿.md` 也是產生出來的，內容是每頁的講者備註、各段字數與估計時間、全份講稿的金額對照。改講稿要改自己段落 build 程式裡的 notes，重建後一起提交；目前只收第 4、5 段；要放自己的段落，在 `_build/make_script.py` 的 `INCLUDE` 加上段落編號，講者名字填在 `SPEAKERS`。講稿是中英對照：中文寫在 `_build/data/講稿_zh.json`（鍵是投影片的 data-title）；英文改了，該頁會標「中文需更新」，改好中文後刪掉那頁的 `en` 欄位。開 PR 前看一下「數字對照」，同一件事不同頁的數字要一致。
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
| `_build/build_deck.py` | 產生簡報本體 `index.html`，最後順便產生 `講稿.md` |
| `_build/make_script.py` | 從 `index.html` 的講者備註產生 `講稿.md`（逐頁講稿、各段時間、金額對照） |
| `講稿.md` | 自動產生的講稿，**不要手動修改** |
| `_build/company_economics.py` | 第 2 段公司介紹與第 3 段 Economics 的 SVG 圖表與講者備註 |
| `_build/data/company_economics_source.json` | 第 2、3 段的歷史資料、同業毛利率與原始 PPTX 備註，供追溯來源 |
| `_build/data/model_line_snapshot.json` | 指定 `_line.xlsx` 模型的數字快照、來源儲存格與檔案 SHA-256 |
| `_build/shoot.sh`、`shoot_deck.sh` | 用 headless Chrome 截圖檢查（樣張／本體） |

`data-fx` 可用：`rise`（預設）、`fade`、`grow-y`（長條長高）、`grow-x`、`draw`（線條畫出）、`count`（數字跳動，配 `data-to`）、`pop`。
