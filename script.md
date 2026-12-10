# script：講稿（自動產生，請勿手動修改）

這份檔案由 `_build/make_script.py` 從 `index.html` 的講者備註產生，每次執行 `python -I _build/build_deck.py` 都會一起更新。
要改講稿，直接改 `script_edit.md`（格式見檔頭說明），重建後再提交。還沒搬進 `script_edit.md` 的頁面，講稿仍在 build 程式的 notes 裡（`build_deck.py`、`company_economics.py`、`gov_val.py`）。
目前收錄的段落：04、05、06、07、08。要把自己的段落放進來，在 `_build/make_script.py` 的 `INCLUDE` 加上段落編號，講者名字填在 `SPEAKERS`。
頁碼是整份簡報的頁碼。

中文對照：`script_edit.md` 裡的頁面，中英文寫在同一段。其他頁面的中文寫在 `_build/data/講稿_zh.json`，以投影片的 data-title 對應（就是每頁粗體「第 N 頁 · 」後面那串）；那些頁的英文改了，會標「中文需更新」，改好中文後，把那一頁的 `en` 欄位刪掉，重建時會重新記錄。

時間以每分鐘 140 個英文字估算；佔位頁（還沒寫講稿）不計。整場 15 分鐘。

## 各段時間

| 段落 | 講者 | 頁數 | 字數 | 估計時間 | 狀態 |
|---|---|---:|---:|---:|---|
| 04 Investment thesis 2 · LEAP sustainability | 林冠丞 | 3 | 240 | 1.7 分 | 已有講稿 |
| 05 Investment thesis 3 · Competitors | 林冠丞 | 4 | 363 | 2.6 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 173 | 1.2 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 5 | 303 | 2.2 分 | 已有講稿 |
| 08 Risk | 黃杉彬 | 2 | 111 | 0.8 分 | 已有講稿 |
| **已收段落合計** | | **17** | **1190** | **8.5 分** | |

## 數字對照

講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。

| 數字 | 頁 |
|---|---|
| NT$484 | 34 |
| NT$579 | 32 |
| NT$656 | 31, 32 |
| NT$657 | 28, 30, 31, 32 |

## 逐頁講稿

### 04 · Investment thesis 2 · LEAP sustainability（講者：林冠丞）

**第 18 頁 · 04 · Investment thesis 2 · LEAP sustainability**

> 標題：TSMC likely keeps outsourcing to ASE  
> 中文：台積電很可能繼續外包給日月光

**English**

Our second thesis is that LEAP growth can last. We are confident in this, so let us test it against two concerns: that TSMC takes the work back or gives it to its affiliate Xintec, and that full-process demand falls short.

**中文**

第二個論點是 LEAP 成長能持續。我們有信心，所以拿兩個擔心來檢驗：台積電收回或轉給精材，以及全製程需求不如預期。

<sub>41 字，約 18 秒</sub>

**第 19 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

First, TSMC. It has said on several earnings calls, including the latest, that back-end capacity is short and it will work more with packaging partners. So we expect outsourcing to continue. **[Click 1]** This is the last packaging step for TSMC's AI chips, and ASE already does most of it. **[Click 2]** The new player is Xintec. We assume it takes 7 percent in 2028 and 19 percent in 2029, so ASE's share slips to 67 percent. **[Click 3]** But the total grows faster than Xintec takes. ASE's wafers still rise about 20 percent in 2028 and 6 percent in 2029. ASE may give up some share, but we expect it to keep growing.

**中文**

先看台積電。它在包括最近一次的多次法說會上說後段產能不足，要擴大和封測廠合作，所以我們預期外包會持續。 **[點 1]** 這是台積電 AI 晶片的最後封裝步驟，日月光已經做了大半。 **[點 2]** 新進者是精材。我們假設它 2028 年拿 7%、2029 年拿 19%，日月光占比降到 67%。 **[點 3]** 但總量增加得比精材拿走的更多，日月光片數 2028 年仍增約 20%、2029 年增約 6%。占比可能讓出一些，但我們預期日月光會繼續成長。

<sub>114 字，約 49 秒</sub>

**第 20 頁 · 4-2 Full-process customers**

> 標題：Full-process brings customers beyond TSMC, led by server CPUs  
> 中文：全製程帶來台積電以外的客戶，以伺服器 CPU 為主

**English**

Second, is full-process demand real? Full-process means ASE does the whole packaging job. We believe the demand is there: ASE guides revenue from about 300 million US dollars this year to over one billion in 2027. We estimate that two server CPUs, AMD's Venice and NVIDIA's Vera, are about two thirds of 2027 volume. **[Click 1]** Broadcom, AWS and Marvell make up the rest. This split is an estimate, not confirmed orders, but the direction is clear: ASE is building a growth engine beyond TSMC.

**中文**

第二，全製程需求是真的嗎？全製程是整段封裝都由日月光做。我們相信需求存在：公司指引營收從今年約 3 億美元，成長到 2027 年逾 10 億。我們估計 AMD Venice 和 NVIDIA Vera 約占 2027 年的三分之二。 **[點 1]** 其餘是 Broadcom、AWS 和 Marvell。這是估計，不是已確認的訂單，但方向很清楚：日月光正在建立台積電以外的成長引擎。

<sub>85 字，約 36 秒</sub>

### 05 · Investment thesis 3 · Competitors（講者：林冠丞）

**第 21 頁 · 05 · Investment thesis 3 · Competitors**

> 標題：ASE is pulling away from peers  
> 中文：日月光正在拉開與同業的距離

**English**

Our third thesis is that ASE is pulling away from its peers. Three questions: how far ahead is it, who could really challenge it, and when?

**中文**

第三個論點是日月光正在拉開與同業的距離。三個問題：領先多少、誰真的能挑戰、什麼時候？

<sub>26 字，約 11 秒</sub>

**第 22 頁 · 5-1 Market share**

> 標題：Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E  
> 中文：到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

**English**

We saw that ASE earns higher margins than its peers. It is also pulling ahead in size. **[Click 1]** This is the global outsourced packaging and testing market. **[Click 2]** ASE held about 25 percent through 2025. As LEAP ramps, we expect 36 percent by 2028. **[Click 3]** Amkor, the number two, falls from 16 to 10 percent. **[Click 4]** Most other peers lose share too. Why ASE? It has the capacity, and customers have already qualified it. That is hard to copy quickly, so we expect the lead to widen.

**中文**

前面看到日月光毛利比同業高，規模也在拉開。 **[點 1]** 這是全球委外封測市場。 **[點 2]** 日月光到 2025 年約 25%，隨 LEAP 放量，我們預期 2028 年到 36%。 **[點 3]** 第二名 Amkor 從 16% 降到 10%。 **[點 4]** 其他同業多數也下滑。為什麼是日月光？它有產能，也已通過客戶認證。這很難快速複製，所以我們預期差距會再拉大。

<sub>91 字，約 39 秒</sub>

**第 23 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

So who could take this business from ASE? We check its five largest rivals. **[Click 1]** Huatian makes nearly two thirds of its sales in China. **[Click 2]** A domestic player, so it is out. **[Click 3]** JCET has 2.5D, the packaging AI chips use, but discloses no TSMC link, and its growth is domestic. **[Click 4]** Different customers. **[Click 5]** TFME packages for AMD, but discloses no 2.5D. **[Click 6]** A different product. **[Click 7]** Powertech is about half memory, and its panel-level packaging only targets volume from 2027. **[Click 8]** A different track. **[Click 9]** That leaves Amkor, a TSMC partner with eleven 2.5D customers and a US plant from 2028. **[Click 10]** So we see one serious rival for ASE's AI work, not five.

**中文**

誰能搶走這門生意？我們檢查五大對手。 **[點 1]** 華天近三分之二營收在中國。 **[點 2]** 內需型，排除。 **[點 3]** 長電有 AI 晶片用的 2.5D，但沒揭露和台積電合作，成長也在本土。 **[點 4]** 客戶不同。 **[點 5]** 通富替 AMD 封裝，但沒揭露 2.5D。 **[點 6]** 產品不同。 **[點 7]** 力成約一半是記憶體，面板級封裝 2027 年才打算量產。 **[點 8]** 路線不同。 **[點 9]** 剩下 Amkor：台積電夥伴，2.5D 有 11 家客戶，美國廠 2028 年投產。 **[點 10]** 所以 AI 業務上，我們認為認真的對手只有一家，不是五家。

<sub>127 字，約 54 秒</sub>

**第 24 頁 · 5-3 Threats**

> 標題：Xintec is already in our numbers; Amkor is the real test of our full-process forecast  
> 中文：精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

**English**

When could these threats hit? **[Click 1]** Xintec is already in our numbers. **[Click 2]** SoIC, TSMC's 3D stacking, keeps more work inside TSMC. But today it is used together with CoWoS, so we see it as a post-2030 issue. **[Click 3]** A data-centre slowdown would hit full-process and mainstream work first; the Risk section covers the price impact. **[Click 4]** The one we watch most is Amkor. One broker sees it matching ASE's AI packaging capacity by end-2028. That is not in our numbers, and it targets full-process, where we are above guidance. We take it seriously, but capacity still has to be filled, and ASE starts ahead. That is why we remain confident in ASE. Next, governance.

**中文**

這些威脅何時會來？ **[點 1]** 精材已在我們的數字裡。 **[點 2]** 台積電的 3D 堆疊 SoIC 會把更多工作留在自己手上，但目前仍和 CoWoS 一起用，我們看作 2030 年後的議題。 **[點 3]** 資料中心放緩會先影響全製程和主流封測，價格影響在風險段說明。 **[點 4]** 我們最注意的是 Amkor。一家券商認為它 2028 年底的 AI 封裝產能會追上。這不在我們的數字裡，而且搶的是全製程，正是我們高於指引的地方。我們認真看待，但產能蓋好還要填滿，而日月光起步領先，所以我們對日月光仍有信心。接下來是公司治理。

<sub>119 字，約 51 秒</sub>

### 06 · Governance（講者：黃杉彬）

**第 25 頁 · 06 · Governance**

> 標題：Fair governance, stretched dividend  
> 中文：治理公平，股利吃緊

**English**

Governance. Four of the five governance questions from class are fine; the one we flag is the dividend.

**中文**

治理。課堂上的五個治理問題，四題沒有問題；我們標記的是股利。

<sub>18 字，約 8 秒</sub>

**第 26 頁 · 6-1 Governance check**

> 標題：ASE passes four of five governance questions; the flag is a dividend above free cash flow  
> 中文：日月光五個治理問題過了四個；唯一的紅旗是股利高於自由現金流

**English**

**[Click 1]** Three of nine directors are independent and the audit committee is all independent, but four seats are Chang family, so the board is a watch item, not a red flag. **[Click 2]** No material litigation; the only case, a 2013 wastewater fine, was settled in 2024. **[Click 3]** The one flag is the dividend.

**中文**

**[點 1]** 9 席董事有 3 席獨立董事，審計委員會全由獨立董事組成；但 4 席是張家人，所以董事會列為「觀察」，不算紅旗。 **[點 2]** 沒有重大訴訟；唯一的案子是 2013 年的廢水罰款，已在 2024 年和解。 **[點 3]** 唯一的旗標是股利。

<sub>56 字，約 24 秒</sub>

**第 27 頁 · 6-2 Dividends vs FCF**

> 標題：Since 2024 dividends exceed free cash flow, so ASE has borrowed to pay them  
> 中文：2024 年起股利超過自由現金流，日月光借錢發股利

**English**

**[Click 1]** Navy bars are dividends paid, 29 billion this year. **[Click 2]** The orange line is the payout ratio, kept at about 70 percent since 2024. **[Click 3]** Teal is free cash flow. Since 2024 it no longer covers the dividend, because AI capex takes the cash: minus 168 billion this year. So ASE has borrowed to pay it, and net debt rose from 108 to 334 billion. **[Click 4]** If the board keeps a 70 percent payout, it has to keep borrowing. Without new debt, cash left after 2027 capex supports only about a 2.5 percent payout.

**中文**

**[點 1]** 深藍長條是實際發放的股利，今年是 290 億元。 **[點 2]** 橘線是配息率，2024 年起維持在約 70%。 **[點 3]** 綠色是自由現金流。2024 年起已經不夠支應股利，因為 AI 資本支出吃掉了現金：今年是負 1,680 億元。所以日月光借錢發股利，淨負債從 1,080 億元升到 3,340 億元。 **[點 4]** 如果董事會要維持 70% 的配息率，就得繼續借錢。如果不借錢，2027 年帳上現金付完資本支出後，只夠發約 2.5% 的配息率。

<sub>99 字，約 42 秒</sub>

### 07 · Valuation（講者：黃杉彬）

**第 28 頁 · 07 · Valuation**

> 標題：NT$657 target,
+13% upside  
> 中文：目標價 657 元，上漲空間 13%

**English**

Valuation. Our primary method, EV to invested capital against ROIC, gives a 12-month target of 657, 13 percent above 579. The DCF cross-check gives 656.

**中文**

估值。主要方法是 EV/IC 對 ROIC，12 個月目標價 657 元，比 579 元高 13%。交叉驗證的 DCF 得到 656 元。

<sub>25 字，約 11 秒</sub>

**第 29 頁 · 7-1 EV/IC vs ROIC**

> 標題：EV/IC is in line with ROIC; P/B is already ahead of ROE  
> 中文：EV/IC 和 ROIC 同步；P/B 已經跑在 ROE 前面

**English**

ASE is capital-heavy, so we value it on the return it earns on capital. **[Click 1]** Forward EV to invested capital has a median of 1.3 times since 2019; today it is 2.9. **[Click 2]** But ROIC rose too, from about 10 to 17 percent, and our model has 18 percent in 2028. **[Click 3]** So we use the ratio. The market has paid a median 15.7 times ROIC; today it pays 16.3, close to history. So we assume no re-rating; the upside comes from higher ROIC. **[Click 4]** On price to book against ROE the stock already looks full, 15.9 against a 12.3 median, but ROE is lifted by debt, so we use EV to invested capital.

**中文**

日月光是資本密集的公司，所以我們看它投入資本能賺多少報酬來估值。 **[點 1]** 未來 12 個月 EV/IC，2019 年以來中位數 1.3 倍，現在是 2.9 倍。 **[點 2]** 但 ROIC 也升了，從約 10% 升到 17%，我們的模型 2028 年是 18%。 **[點 3]** 所以看兩者的比值。市場過去付的中位數是 ROIC 的 15.7 倍，現在是 16.3 倍，和歷史接近。所以我們不假設倍數上修，上漲空間來自 ROIC 提高。 **[點 4]** 用 P/B 對 ROE 看，股價已經偏滿，15.9 倍對中位數 12.3 倍；但 ROE 被負債墊高，所以我們用 EV/IC。

<sub>118 字，約 51 秒</sub>

**第 30 頁 · 7-2 EV/IC target**

> 標題：2028E ROIC of 18% × the 15.7× median gives a target EV/IC of 2.85× and NT$657  
> 中文：2028E ROIC 18% × 15.7 倍中位數，得到目標 EV/IC 2.85 倍和 657 元

**English**

2028 is the next twelve months at our target date. ROIC of 18.1 percent times the 15.7 times median gives a target EV to invested capital of 2.85 times. **[Click 1]** On 1.3 trillion of invested capital, that is 3.7 trillion of enterprise value. **[Click 2]** Less 619 billion of net debt, over 4.69 billion shares: 657 dollars, 13 percent upside.

**中文**

2028 年就是目標日往後看的 12 個月。ROIC 18.1% 乘上 15.7 倍中位數，目標 EV/IC 是 2.85 倍。 **[點 1]** 投入資本 1.3 兆元，企業價值 3.7 兆元。 **[點 2]** 扣掉 6,190 億元淨負債，除以 46.9 億股：657 元，上漲空間 13%。

<sub>61 字，約 26 秒</sub>

**第 31 頁 · 7-3 DCF**

> 標題：DCF gives NT$656, in line with NT$657 from EV/IC; 83% of the value is in the terminal year  
> 中文：DCF 得到 656 元，和 EV/IC 的 657 元一致；83% 的價值來自終值

**English**

The DCF is our cross-check: WACC 8 percent, terminal growth 2 percent. **[Click 1]** Free cash flow is negative in 2027 on 400 billion of capex, then turns positive as capex fades. **[Click 2]** 83 percent of the 3.1 trillion EV is terminal value, which is why the DCF is only a cross-check. **[Click 3]** It gives 656, within a dollar of EV to invested capital.

**中文**

DCF 是交叉驗證：WACC 8%、永續成長率 2%。 **[點 1]** 2027 年因為 4,000 億元的資本支出，自由現金流是負的，之後資本支出下降就轉正。 **[點 2]** 3.1 兆元的 EV 裡有 83% 是終值，所以 DCF 只當交叉驗證。 **[點 3]** DCF 得到 656 元，和 EV/IC 相差不到 1 元。

<sub>66 字，約 28 秒</sub>

**第 32 頁 · 7-4 Methods**

> 標題：EV/IC (NT$657) and DCF (NT$656) both sit well above the NT$579 share price  
> 中文：EV/IC（657 元）和 DCF（656 元）都明顯高於 579 元的股價

**English**

EV to invested capital gives 657. **[Click 1]** The DCF gives 656; moving WACC half a point either way gives 587 to 737, all above the 579 price. So our target is 657.

**中文**

EV/IC 得到 657 元。 **[點 1]** DCF 得到 656 元；WACC 上下調 0.5 個百分點，區間 587 到 737 元，全部高於股價 579 元。所以目標價是 657 元。

<sub>33 字，約 14 秒</sub>

### 08 · Risk（講者：黃杉彬）

**第 33 頁 · 08 · Risk**

> 標題：A 2023-style downturn is the risk to our target  
> 中文：（待補）

**English**

（沒有講者備註）

**中文**

（中文待補）

<sub>0 字，約 0 秒</sub>

**第 34 頁 · 8-1 Risk: 2023 stress test**

> 標題：If 2023 repeats, the target falls to ~NT$484; mainstream ATM, not full-process, drives the risk  
> 中文：（待補）

**English**

Now the risk. We stress-test the two parts of the forecast that capacity does not protect, using 2023, the last real downturn. Across the top, mainstream packaging and testing growth in 2028, from our plus 15 percent to minus 20; down the side, utilization of the new full-process lines, from our 91 percent to 50. **[Click 1]** In 2023, ATM revenue fell 15 percent and utilization was about 60 percent. If both repeat, the target falls to about 484, 16 percent below today. **[Click 2]** The rating is driven by mainstream ATM. If it merely stops growing, we are at HOLD, 590; full-process alone, even at 50 percent, still gives 605.

**中文**

（中文待補）

<sub>111 字，約 48 秒</sub>
