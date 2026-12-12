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
| 04 Investment thesis 2 · LEAP sustainability | 林冠丞 | 3 | 254 | 1.8 分 | 已有講稿 |
| 05 Investment thesis 3 · Competitors | 林冠丞 | 4 | 362 | 2.6 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 130 | 0.9 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 5 | 225 | 1.6 分 | 已有講稿 |
| 08 Risk | 黃杉彬 | 2 | 78 | 0.6 分 | 已有講稿 |
| **已收段落合計** | | **17** | **1049** | **7.5 分** | |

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

Our second thesis is that LEAP growth can last. Bears raise two concerns: that TSMC takes the work back or gives it to its affiliate Xintec, and that full-process demand falls short. We think both are manageable.

**中文**

第二個論點是 LEAP 成長能持續。看空的人有兩個擔心：台積電收回或轉給精材，以及全製程需求不如預期。我們認為兩者都在可控範圍內。

<sub>37 字，約 16 秒</sub>

**第 19 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

First, TSMC. It keeps saying back-end capacity is short and it will work more with partners, so we expect outsourcing to continue. **[Click 1]** This is the last packaging step for TSMC's AI chips, and ASE already does most of it: 65 percent in 2026 and 79 percent in 2027. **[Click 2]** The new player is Xintec. We assume Xintec reaches about 19 percent by 2029, so ASE's share slips to 67 percent. **[Click 3]** But the total grows faster than Xintec takes. ASE's wafers still rise about 20 percent in 2028 and 6 percent in 2029. ASE gives up share, not volume.

**中文**

先看台積電。它多次說後段產能不足、要擴大和封測廠合作，所以我們預期外包會持續。 **[點 1]** 這是台積電 AI 晶片的最後封裝步驟，日月光已經做了大半：2026 年 65%、2027 年 79%。 **[點 2]** 新進者是精材。我們假設精材到 2029 年拿到約 19%，日月光占比降到 67%。 **[點 3]** 但總量增加得比精材拿走的更多，日月光片數 2028 年仍增約 20%、2029 年增約 6%。日月光讓出的是占比，不是片數。

<sub>103 字，約 44 秒</sub>

**第 20 頁 · 4-2 Full-process customers**

> 標題：Full-process brings customers beyond TSMC, led by server CPUs  
> 中文：全製程帶來台積電以外的客戶，以伺服器 CPU 為主

**English**

Second, is full-process demand real? Full-process means ASE does the whole packaging job. We believe the demand is there. On the latest call, the CFO said ASE has multiple customers engaged, and that next year's demand can be way higher than it can deliver. Its guidance, over one billion dollars in 2027, is limited by capacity, not orders. That is why we forecast above guidance. We estimate that two server CPUs, AMD's Venice and NVIDIA's Vera, are about two thirds of 2027 volume. **[Click 1]** Broadcom, AWS and Marvell make up the rest. This split is an estimate, not confirmed orders, but the direction is clear: ASE is building a growth engine beyond TSMC.

**中文**

第二，全製程需求是真的嗎？全製程是整段封裝都由日月光做。我們相信需求存在。最近一次法說會，財務長說全製程已有多家客戶洽談，明年需求可能遠高於日月光能交付的量；逾 10 億美元的指引受限的是產能，不是訂單，這也是我們預估高於指引的原因。我們估計 AMD Venice 和 NVIDIA Vera 約占 2027 年的三分之二。 **[點 1]** 其餘是 Broadcom、AWS 和 Marvell。這是估計，不是已確認的訂單，但方向很清楚：日月光正在建立台積電以外的成長引擎。

<sub>114 字，約 49 秒</sub>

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

ASE already earns higher margins than its peers; it is also pulling ahead in size. **[Click 1]** This is the global outsourced packaging and testing market. **[Click 2]** ASE held about 25 percent through 2025. As LEAP ramps, we expect 36 percent by 2028. **[Click 3]** Amkor, the number two, falls from 14 to 10 percent. **[Click 4]** Most other peers lose share too. With capacity in place and customers already qualified, we expect the lead to widen.

**中文**

日月光的毛利已經比同業高，規模也在拉開。 **[點 1]** 這是全球委外封測市場。 **[點 2]** 日月光到 2025 年約 25%，隨 LEAP 放量，我們預期 2028 年到 36%。 **[點 3]** 第二名 Amkor 從 14% 降到 10%。 **[點 4]** 其他同業多數也下滑。產能到位、客戶認證也已完成，我們預期差距會再拉大。

<sub>78 字，約 33 秒</sub>

**第 23 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

So ASE is ahead overall. But who could really challenge it in AI? We check its five largest rivals. **[Click 1]** Huatian makes nearly two thirds of its sales in China. **[Click 2]** A domestic player, so it is out. **[Click 3]** JCET has 2.5D but no disclosed TSMC link, and its growth is domestic. **[Click 4]** Different customers. **[Click 5]** TFME packages for AMD, but discloses no 2.5D. **[Click 6]** A different product. **[Click 7]** Powertech is about half memory, and its panel-level packaging only targets volume from 2027. **[Click 8]** A different track. **[Click 9]** That leaves Amkor, a TSMC partner with eleven 2.5D customers and a US plant from 2028. **[Click 10]** So we see one serious rival for ASE's AI work, not five.

**中文**

日月光整體領先，但 AI 業務上誰真的能挑戰它？我們檢查它的五大對手。 **[點 1]** 華天近三分之二營收在中國。 **[點 2]** 內需型，排除。 **[點 3]** 長電有 2.5D，但沒揭露和台積電合作，成長也在本土。 **[點 4]** 客戶不同。 **[點 5]** 通富替 AMD 封裝，但沒揭露 2.5D。 **[點 6]** 產品不同。 **[點 7]** 力成約一半是記憶體，面板級封裝 2027 年才打算量產。 **[點 8]** 路線不同。 **[點 9]** 剩下 Amkor：台積電夥伴，2.5D 有 11 家客戶，美國廠 2028 年投產。 **[點 10]** 所以 AI 業務上，我們認為認真的對手只有一家，不是五家。

<sub>127 字，約 54 秒</sub>

**第 24 頁 · 5-3 Threats**

> 標題：Xintec is already in our numbers; Amkor is the real test of our full-process forecast  
> 中文：精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

**English**

Beyond rivals, when could each threat hit, and how hard? Nothing here bites before 2028. **[Click 1]** Xintec is already in our numbers. **[Click 2]** TSMC's 3D stacking, SoIC, is still used with CoWoS today, so we see it as a post-2030 issue, beyond our valuation year. **[Click 3]** On competition, the one we watch most is Amkor. One broker sees it matching ASE's AI packaging capacity by end-2028. That is not in our numbers, and it targets full-process, where we are above guidance. **[Click 4]** The biggest hit would come from demand. A data-centre slowdown would hit full-process and mainstream work first; we size it in the Risk section. **[Click 5]** We take these seriously, but ASE starts ahead, with almost twice Amkor's capacity at end-2027, so we remain confident.

**中文**

除了同業，各個威脅什麼時候會發生、影響多大？這張圖上，沒有任何威脅會在 2028 年前發生。 **[點 1]** 精材已在我們的數字裡。 **[點 2]** 台積電的 3D 堆疊 SoIC 目前仍和 CoWoS 一起用，我們看作 2030 年後的議題，超出評價年度。 **[點 3]** 競爭面我們最注意的是 Amkor。一家券商認為它 2028 年底的 AI 封裝產能會追上。這不在我們的數字裡，而且搶的是全製程，正是我們高於指引的地方。 **[點 4]** 影響最大的是需求。資料中心放緩會先影響全製程和主流封測，影響多少在 Risk 段落說明。 **[點 5]** 我們認真看待，但日月光起步領先，2027 年底產能接近 Amkor 的兩倍，所以我們仍有信心。

<sub>131 字，約 56 秒</sub>

### 06 · Governance（講者：黃杉彬）

**第 25 頁 · 06 · Governance**

> 標題：Fair governance, stretched dividend  
> 中文：治理公平，股利吃緊

**English**

Governance. Four of the five questions from class are fine; we flag the dividend.

**中文**

治理。課堂上的五個問題，四題沒問題；我們標記的是股利。

<sub>14 字，約 6 秒</sub>

**第 26 頁 · 6-1 Governance check**

> 標題：ASE passes four of five governance questions; the flag is a dividend above free cash flow  
> 中文：日月光五個治理問題過了四個；唯一的紅旗是股利高於自由現金流

**English**

**[Click 1]** Four of nine directors are Chang family, but three are independent and make up the audit committee, so the board is a watch item. **[Click 2]** No material litigation. **[Click 3]** The one flag is the dividend.

**中文**

**[點 1]** 9 席董事中 4 席是張家人，但有 3 席獨立董事，審計委員會由他們組成，所以董事會列為「觀察」。 **[點 2]** 沒有重大訴訟。 **[點 3]** 唯一的旗標是股利。

<sub>39 字，約 17 秒</sub>

**第 27 頁 · 6-2 Dividends vs FCF**

> 標題：Since 2024 dividends exceed free cash flow, so ASE has borrowed to pay them  
> 中文：2024 年起股利超過自由現金流，日月光借錢發股利

**English**

**[Click 1]** Navy bars are dividends paid. **[Click 2]** The orange line, the payout ratio, has stayed near 70 percent. **[Click 3]** Teal is free cash flow. Since 2024 it has not covered the dividend, because AI capex takes the cash, so ASE has borrowed and net debt has tripled. **[Click 4]** To keep a 70 percent payout it must keep borrowing; without new debt, cash left after 2027 capex supports only about a 2.5 percent payout.

**中文**

**[點 1]** 深藍長條是發放的股利。 **[點 2]** 橘線是配息率，一直維持在約 70%。 **[點 3]** 綠色是自由現金流。2024 年起已經不夠發股利，因為 AI 資本支出吃掉了現金，所以日月光借錢發股利，淨負債變成三倍。 **[點 4]** 要維持 70% 的配息率就得繼續借錢；如果不借錢，2027 年付完資本支出後的現金只夠發約 2.5%。

<sub>77 字，約 33 秒</sub>

### 07 · Valuation（講者：黃杉彬）

**第 28 頁 · 07 · Valuation**

> 標題：NT$657 target,
+13% upside  
> 中文：目標價 657 元，上漲空間 13%

**English**

Valuation. EV to invested capital against ROIC gives a 12-month target of 657, 13 percent upside; the DCF cross-check gives 656.

**中文**

估值。EV/IC 對 ROIC 得到 12 個月目標價 657 元，上漲 13%；交叉驗證的 DCF 是 656 元。

<sub>21 字，約 9 秒</sub>

**第 29 頁 · 7-1 EV/IC vs ROIC**

> 標題：EV/IC is in line with ROIC; P/B is already ahead of ROE  
> 中文：EV/IC 和 ROIC 同步；P/B 已經跑在 ROE 前面

**English**

ASE is capital-heavy, so we value it on return on capital. **[Click 1]** EV to invested capital is 2.9 times, against a 1.3 median. **[Click 2]** But ROIC rose too, from about 10 to 17 percent, and 18 in 2028. **[Click 3]** So we use the ratio: a median 15.7 times ROIC, 16.3 today, close to history. No re-rating; the upside comes from higher ROIC. **[Click 4]** Price to book looks full, but ROE is lifted by debt.

**中文**

日月光是資本密集的公司，所以用資本報酬來估值。 **[點 1]** EV/IC 現在 2.9 倍，中位數是 1.3 倍。 **[點 2]** 但 ROIC 也升了，從約 10% 到 17%，2028 年是 18%。 **[點 3]** 所以看比值：中位數是 ROIC 的 15.7 倍，現在 16.3 倍，和歷史接近。不假設倍數上修，上漲空間來自 ROIC 提高。 **[點 4]** P/B 看起來偏滿，但 ROE 被負債墊高。

<sub>78 字，約 33 秒</sub>

**第 30 頁 · 7-2 EV/IC target**

> 標題：2028E ROIC of 18% × the 15.7× median gives a target EV/IC of 2.85× and NT$657  
> 中文：2028E ROIC 18% × 15.7 倍中位數，得到目標 EV/IC 2.85 倍和 657 元

**English**

ROIC of 18.1 percent times the 15.7 times median gives a target EV to invested capital of 2.85 times. **[Click 1]** On 1.3 trillion of invested capital, that is 3.7 trillion of EV. **[Click 2]** Less 619 billion of net debt, over 4.69 billion shares: 657 dollars.

**中文**

ROIC 18.1% 乘上 15.7 倍中位數，目標 EV/IC 是 2.85 倍。 **[點 1]** 投入資本 1.3 兆元，企業價值 3.7 兆元。 **[點 2]** 扣掉 6,190 億元淨負債，除以 46.9 億股：657 元。

<sub>47 字，約 20 秒</sub>

**第 31 頁 · 7-3 DCF**

> 標題：DCF gives NT$656, in line with NT$657 from EV/IC; 83% of the value is in the terminal year  
> 中文：DCF 得到 656 元，和 EV/IC 的 657 元一致；83% 的價值來自終值

**English**

The DCF is our cross-check: WACC 8 percent, growth 2 percent. **[Click 1]** Free cash flow is negative in 2027 on 400 billion of capex, then turns positive. **[Click 2]** 83 percent of EV is terminal value, so the DCF is only a cross-check. **[Click 3]** It gives 656, in line with 657.

**中文**

DCF 是交叉驗證：WACC 8%、永續成長率 2%。 **[點 1]** 2027 年因為 4,000 億元的資本支出，自由現金流是負的，之後轉正。 **[點 2]** EV 有 83% 是終值，所以 DCF 只當交叉驗證。 **[點 3]** 得到 656 元，和 657 元一致。

<sub>53 字，約 23 秒</sub>

**第 32 頁 · 7-4 Methods**

> 標題：EV/IC (NT$657) and DCF (NT$656) both sit well above the NT$579 share price  
> 中文：EV/IC（657 元）和 DCF（656 元）都明顯高於 579 元的股價

**English**

EV to invested capital gives 657. **[Click 1]** The DCF gives 656, and 587 to 737 with WACC half a point either way, all above 579.

**中文**

EV/IC 得到 657 元。 **[點 1]** DCF 得到 656 元；WACC 上下調 0.5 個百分點是 587 到 737 元，全部高於 579 元。

<sub>26 字，約 11 秒</sub>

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
> 中文：如果 2023 年重演，目標價會掉到約 484 元；主要風險來自主流 ATM，不是全製程

**English**

We stress-test what capacity does not protect, using 2023, the last downturn. Across the top is mainstream ATM growth in 2028; down the side, full-process utilization. **[Click 1]** In 2023, ATM revenue fell 15 percent and utilization was about 60 percent. If both repeat, the target falls to about 484, 16 percent below today. **[Click 2]** Mainstream ATM drives the rating: if it stops growing, we are at HOLD, 590; full-process alone, even at 50 percent, gives 605.

**中文**

我們對產能保護不到的部分做壓力測試，參考上一次衰退 2023 年。橫軸是 2028 年主流 ATM 成長率，縱軸是全製程稼動率。 **[點 1]** 2023 年 ATM 營收衰退 15%、稼動率約 60%；兩者同時重演，目標價掉到約 484 元，比現價低 16%。 **[點 2]** 決定評等的是主流 ATM：只要它不再成長，就是持有，590 元；全製程單獨發生，即使稼動率 50%，仍有 605 元。

<sub>78 字，約 33 秒</sub>
