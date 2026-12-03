# Slides：期末簡報（html-ppt + GSAP）

**簡報本體：`index.html`**（風格 J · Navy Card ＋ H 樣式分隔頁，2026/12/03 定案）。共 16 頁：
第 4 段（Duration）分隔頁＋4-1、4-2a、4-2b、4-2c；第 5 段（Competition）分隔頁＋5-1、5-2a、5-2b；
其他段落（01 結論、02 公司介紹、03 Economics、06 Governance、07 Valuation、08 回到結論、附錄）是只有標題的佔位頁，由組員補。

版面規則：一頁一張全寬圖、不放列點；結論寫在標題，重點用圖內標註逐步出現，細節放講者備註（英文，按 S）。

改內容請改 `_build/build_deck.py` 再執行 `python -I _build/build_deck.py`，不要直接改 `index.html`（會被覆蓋）。
組員自己的頁面也可以直接寫在 `build_deck.py` 的 `build()` 裡，照 `chart_slide()` 或 `placeholder()` 的格式。

風格樣張在 `samples/index.html`（三輪，共 17 款），只供參考。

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
| `_build/build_deck.py` | 產生簡報本體 `index.html` |
| `_build/shoot.sh`、`shoot_deck.sh` | 用 headless Chrome 截圖檢查（樣張／本體） |

`data-fx` 可用：`rise`（預設）、`fade`、`grow-y`（長條長高）、`grow-x`、`draw`（線條畫出）、`count`（數字跳動，配 `data-to`）、`pop`。
