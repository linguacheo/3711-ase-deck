# script：講稿（自動產生，請勿手動修改）

這份檔案由 `_build/make_script.py` 從 `index.html` 的講者備註產生，每次執行 `python -I _build/build_deck.py` 都會一起更新。
要改講稿，直接改 `script_edit.md`（格式見檔頭說明），重建後再提交。還沒搬進 `script_edit.md` 的頁面，講稿仍在 build 程式的 notes 裡（`build_deck.py`、`company_economics.py`、`gov_val.py`）。
目前收錄的段落：00、01、02、03、04、05、06、07、08。要把自己的段落放進來，在 `_build/make_script.py` 的 `INCLUDE` 加上段落編號，講者名字填在 `SPEAKERS`。
頁碼是整份簡報的頁碼。

中文對照：`script_edit.md` 裡的頁面，中英文寫在同一段。其他頁面的中文寫在 `_build/data/講稿_zh.json`，以投影片的 data-title 對應（就是每頁粗體「第 N 頁 · 」後面那串）；那些頁的英文改了，會標「中文需更新」，改好中文後，把那一頁的 `en` 欄位刪掉，重建時會重新記錄。

時間以每分鐘 140 個英文字估算；佔位頁（還沒寫講稿）不計。整場 15 分鐘。

## 各段時間

| 段落 | 講者 | 頁數 | 字數 | 估計時間 | 狀態 |
|---|---|---:|---:|---:|---|
| 00 Cover | 黃振維 | 1 | 13 | 0.1 分 | 已有講稿 |
| 01 Conclusion | 黃振維 | 1 | 73 | 0.5 分 | 已有講稿 |
| 02 Company overview | 黃振維 | 6 | 238 | 1.7 分 | 已有講稿 |
| 03 Investment thesis 1 · LEAP growth | 黃振維 | 9 | 432 | 3.1 分 | 已有講稿 |
| 04 Investment thesis 2 · LEAP sustainability | 林冠丞 | 3 | 175 | 1.2 分 | 已有講稿 |
| 05 Investment thesis 3 · Competitors | 林冠丞 | 4 | 328 | 2.3 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 130 | 0.9 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 5 | 246 | 1.8 分 | 已有講稿 |
| 08 Risk | 黃杉彬 | 2 | 138 | 1.0 分 | 已有講稿 |
| **已收段落合計** | | **34** | **1773** | **12.7 分** | |

## 數字對照

講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。

| 數字 | 頁 |
|---|---|
| NT$387 | 34 |
| NT$485 | 2, 32 |
| NT$656 | 31, 32 |
| NT$657 | 2, 28, 30, 31, 32 |

## 逐頁講稿

### 00 · Cover（講者：黃振維）

**第 1 頁 · 00 · Cover**

> 標題：  
> 中文：（待補）

**English**

Today, we would like to recommend ASE Technology Holding as our stock pick.

**中文**

（中文待補）

<sub>13 字，約 6 秒</sub>

### 01 · Conclusion（講者：黃振維）

**第 2 頁 · 01 · Conclusion**

> 標題：ASE Technology (3711 TT)  
> 中文：（待補）

**English**

We rate ASE a Buy, with a current price of NT$485, a target price of NT$657, and a 35% upside. Our investment thesis is based on three key drivers. First, LEAP growth lifts earnings and ATM margins. Second, WoS outsourcing and full-process support continued LEAP growth. Third, ASE's scale and technology widen its lead over peers. Supported by these drivers, we expect revenue, EPS, gross margin, and ROE to continue improving through 2028.

**中文**

（中文待補）

<sub>73 字，約 31 秒</sub>

### 02 · Company overview（講者：黃振維）

**第 3 頁 · 02 · Company overview**

> 標題：Company Overview  
> 中文：（待補）

**English**

Before discussing these investment drivers, let's take a quick look at ASE's business.

**中文**

（中文待補）

<sub>13 字，約 6 秒</sub>

**第 4 頁 · 2-1 ASE in the Semiconductor Value Chain**

> 標題：ASE in the Semiconductor Value Chain  
> 中文：（待補）

**English**

ASE operates in the back end of the semiconductor value chain, focusing on two main services: packaging and testing. Packaging integrates, connects, and protects chips, while testing ensures their functionality, performance, and reliability.

**中文**

（中文待補）

<sub>33 字，約 14 秒</sub>

**第 5 頁 · 2-2 Group Structure and Profit Drivers**

> 標題：Group Structure and Profit Drivers  
> 中文：（待補）

**English**

Moving on to its business structure, ASE has two main segments: ATM, or Assembly, Testing and Materials, and EMS, or Electronics Manufacturing Services. ATM has a much higher gross margin than EMS. By 2028, we expect ATM to account for around 75% of total revenue and over 90% of total gross profit.

**中文**

（中文待補）

<sub>52 字，約 22 秒</sub>

**第 6 頁 · 2-3 Breakdown of ATM & LEAP Mix Shift**

> 標題：Breakdown of ATM & LEAP Mix Shift  
> 中文：（待補）

**English**

Looking more closely at ATM, it can be divided into LEAP and Non-LEAP. LEAP stands for Leading-Edge Advanced Packaging and Testing, including WoS, Full Process, and related testing. Non-LEAP includes mainstream packaging and testing, such as FC, FCBGA, Wire Bonding, and QFN. As shown on the right, a rising share of higher-margin LEAP should further improve ATM margins.

**中文**

（中文待補）

<sub>58 字，約 25 秒</sub>

**第 7 頁 · 2-4 Business Model & Value Creation**

> 標題：Business Model & Value Creation  
> 中文：（待補）

**English**

So, how does ASE create value for its customers? Fabless companies, foundries, and IDMs outsource packaging and testing to ASE, which charges service fees. ASE's technical expertise allows customers to focus on their core businesses while providing greater capital efficiency and capacity flexibility.

**中文**

（中文待補）

<sub>43 字，約 18 秒</sub>

**第 8 頁 · 2-5 What Determines Service Revenue?**

> 標題：What Determines Service Revenue?  
> 中文：（待補）

**English**

Revenue is driven by two key factors: volume and pricing. Packaging volume depends on demand, capacity, and utilization, while testing also depends on chip shipments, test time, and frequency. Pricing reflects service complexity, equipment, and market supply and demand.

**中文**

（中文待補）

<sub>39 字，約 17 秒</sub>

### 03 · Investment thesis 1 · LEAP growth（講者：黃振維）

**第 9 頁 · 03 · Investment thesis 1 · LEAP growth**

> 標題：LEAP drives ASE's earnings growth  
> 中文：（待補）

**English**

Now, let's move on to our first investment thesis: LEAP growth drives earnings and ATM margin expansion.

**中文**

（中文待補）

<sub>17 字，約 7 秒</sub>

**第 10 頁 · 3-1 CoWoS package in 3D**

> 標題：CoWoS  
> 中文：（待補）

**English**

As AI chips become more complex, chip design is shifting from single-chip to multi-chip integration, making advanced packaging increasingly important. CoWoS integrates GPUs and HBM, providing high memory bandwidth and high-density interconnects. As shown here, CoWoS consists of two main stages: CoW and WoS. The blue box highlights WoS, the main CoWoS process TSMC outsources to ASE.

**中文**

（中文待補）

<sub>57 字，約 24 秒</sub>

**第 11 頁 · 3-2 TSMC CoWoS Variants and ASE’s Full-Process Solutions**

> 標題：TSMC CoWoS Variants and ASE’s Full-Process Solutions  
> 中文：（待補）

**English**

CoWoS comes in three main types: S, R, and L, which mainly differ in their interposer structures. ASE also offers comparable packaging solutions, including 2.5D IC, FOCoS, and FOCoS-Bridge.

**中文**

（中文待補）

<sub>29 字，約 12 秒</sub>

**第 12 頁 · 3-3 Two Business Models of Advanced Packaging**

> 標題：Two main Business Models of LEAP  
> 中文：（待補）

**English**

This brings us to the two main business models of LEAP. The first is WoS outsourcing, where TSMC outsources the WoS process to ASE. The second is Full Process, where IC designers directly engage ASE for both CoW and WoS. Because Full Process covers a broader service scope, it has a significantly higher ASP.

**中文**

（中文待補）

<sub>54 字，約 23 秒</sub>

**第 13 頁 · 3-4 Rising CoWoS Output Drives Outsourced WoS Demand**

> 標題：Rising CoWoS Output Drives Outsourced WoS Demand  
> 中文：（待補）

**English**

Let's first look at WoS outsourcing. Given limited capital and capacity, we believe TSMC prioritizes wafer fabrication and higher-value CoW processes, creating more WoS outsourcing opportunities. As shown in the chart, we expect outsourced WoS demand to more than double in 2027 and continue growing through 2029.

**中文**

（中文待補）

<sub>47 字，約 20 秒</sub>

**第 14 頁 · 3-5 Non-TSMC Demand Creates a Full-Process Opportunity**

> 標題：Non-TSMC Demand Creates a Full-Process Opportunity  
> 中文：（待補）

**English**

Beyond WoS outsourcing, Full Process represents another growth opportunity. We believe TSMC prioritizes wafer fabrication because of its higher profitability. As overall CoWoS demand grows beyond TSMC's own capacity, other packaging providers have an opportunity to capture this demand. This creates a growing market opportunity for ASE's Full Process business.

**中文**

（中文待補）

<sub>50 字，約 21 秒</sub>

**第 15 頁 · 3-6 Two Growth Engines Drive ASE's LEAP Revenue Expansion**

> 標題：Two Growth Engines Drive ASE's LEAP Revenue Expansion  
> 中文：（待補）

**English**

So, how do these opportunities translate into revenue growth? By 2028, we expect WoS and Full Process volumes to reach 2.6 and 4.8 times their 2026 levels, respectively. WoS will remain the main growth driver in 2027, while Full Process will ramp up significantly in 2028. Driven by both volume and pricing, we expect combined revenue to more than triple in just two years.

**中文**

（中文待補）

<sub>64 字，約 27 秒</sub>

**第 16 頁 · 3-7 ASE ATM Gross Margin Breaks Above 30%**

> 標題：ASE ATM Gross Margin Breaks Above 30%  
> 中文：（待補）

**English**

More importantly, this revenue growth also supports margin expansion. ASE has historically maintained higher margins than its peers, supported by economies of scale, technology, and pricing power. Its ATM gross margin has steadily improved throughout 2026, breaking through the 30% ceiling in the third quarter. As WoS and Full Process account for a larger share of revenue, we expect 30% to become the new floor for ATM gross margins, in line with management's guidance.

**中文**

（中文待補）

<sub>74 字，約 32 秒</sub>

**第 17 頁 · 3-8 Strong Cash Generation Supports Capacity Expansion**

> 標題：Strong Cash Generation Supports Capacity Expansion  
> 中文：（待補）

**English**

Finally, strong operating cash flow supports ASE's capacity expansion. Although high capital expenditure puts pressure on free cash flow in 2026 and 2027, we expect it to turn positive in 2028, supported by strong earnings growth and operating cash flow.

**中文**

（中文待補）

<sub>40 字，約 17 秒</sub>

### 04 · Investment thesis 2 · LEAP sustainability（講者：林冠丞）

**第 18 頁 · 04 · Investment thesis 2 · LEAP sustainability**

> 標題：WoS outsourcing and full-process support continued LEAP growth  
> 中文：WoS 外包與全製程支撐 LEAP 持續成長

**English**

Our second thesis is that LEAP growth can last. The bear case has two concerns: that TSMC shifts work to its affiliate Xintec, and that full-process demand falls short. We think both are manageable.

**中文**

第二個論點是 LEAP 成長能持續。看空的觀點有兩個擔心：台積電把工作轉給旗下的精材，以及全製程需求不如預期。我們認為兩者都在可控範圍內。

<sub>34 字，約 15 秒</sub>

**第 19 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

First, TSMC and Xintec. **[Click 1]** ASE already handles most of TSMC's CoWoS back-end work: 65 percent in 2026 and 79 percent in 2027. **[Click 2]** We assume Xintec reaches about 19 percent by 2029, so ASE's share slips to 67 percent. **[Click 3]** But TSMC's total CoWoS volume keeps growing, so ASE's wafers still rise about 20 percent in 2028 and 6 percent in 2029. In short, ASE's share shrinks, but its volume keeps growing.

**中文**

先看台積電和精材。 **[點 1]** 台積電 CoWoS 的後段，日月光已經做了大半：2026 年 65%、2027 年 79%。 **[點 2]** 我們假設精材到 2029 年拿到約 19%，日月光占比降到 67%。 **[點 3]** 但台積電 CoWoS 總量持續成長，所以日月光片數 2028 年仍增約 20%、2029 年增約 6%。簡單說，日月光占比下降，但片數持續成長。

<sub>76 字，約 33 秒</sub>

**第 20 頁 · 4-2 Full-process customers**

> 標題：Full-process brings customers beyond TSMC, led by server CPUs  
> 中文：全製程帶來台積電以外的客戶，以伺服器 CPU 為主

**English**

Second, full-process demand. On the latest call, the CFO said ASE has multiple customers engaged, and that 2027 demand could be way higher than ASE can deliver. We estimate that two server CPUs, AMD's Venice and NVIDIA's Vera, account for about two thirds of 2027 full-process volume. **[Click 1]** Broadcom, AWS and Marvell make up the rest. This gives ASE a growth engine beyond TSMC.

**中文**

第二，全製程需求。最近一次法說會，財務長說已有多家客戶洽談，2027 年需求可能遠高於日月光能交付的量。我們估計 AMD Venice 和 NVIDIA Vera 兩顆伺服器 CPU 約占 2027 年全製程量的三分之二。 **[點 1]** 其餘是 Broadcom、AWS 和 Marvell。這讓日月光有了台積電以外的成長引擎。

<sub>65 字，約 28 秒</sub>

### 05 · Investment thesis 3 · Competitors（講者：林冠丞）

**第 21 頁 · 05 · Investment thesis 3 · Competitors**

> 標題：ASE is pulling away from peers  
> 中文：日月光正在拉開與同業的距離

**English**

Our third thesis is that ASE is pulling away from its peers. We look at three questions: how far ahead it is, who could really challenge it, and when.

**中文**

第三個論點是日月光正在拉開與同業的距離。我們看三個問題：領先多少、誰真的能挑戰、什麼時候。

<sub>29 字，約 12 秒</sub>

**第 22 頁 · 5-1 Market share**

> 標題：Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E  
> 中文：到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

**English**

We saw earlier that ASE earns higher margins than its peers. It is also gaining scale. **[Click 1]** This is global OSAT market share. **[Click 2]** ASE held about 25 percent through 2025. As LEAP ramps, we expect 36 percent by 2028. **[Click 3]** Amkor, the number two, falls from 14 to 10 percent. **[Click 4]** Most other peers lose share too.

**中文**

前面看過日月光的毛利率高於同業，規模也在拉開。 **[點 1]** 這是全球委外封測的市占。 **[點 2]** 日月光到 2025 年約 25%，隨 LEAP 放量，我們預期 2028 年到 36%。 **[點 3]** 第二名 Amkor 從 14% 降到 10%。 **[點 4]** 其他同業多數也在下滑。

<sub>62 字，約 27 秒</sub>

**第 23 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

But who could really challenge ASE in AI? We screen its five largest rivals. **[Click 1]** Huatian makes nearly two thirds of its sales in China. **[Click 2]** A domestic market, so we rule it out. **[Click 3]** JCET has 2.5D capability, but no disclosed link to TSMC. **[Click 4]** Different customers. **[Click 5]** TFME packages for AMD, but has disclosed no 2.5D work. **[Click 6]** A different product. **[Click 7]** Powertech gets about half its sales from memory. **[Click 8]** A different track. **[Click 9]** Amkor is in TSMC's 3DFabric alliance and has eleven 2.5D customers. **[Click 10]** So Amkor is the main rival, the only one competing head-on with ASE in AI.

**中文**

但 AI 業務上誰真的能挑戰日月光？我們篩選它的五大對手。 **[點 1]** 華天近三分之二營收在中國。 **[點 2]** 以內需市場為主，排除。 **[點 3]** 長電有 2.5D 能力，但沒揭露和台積電合作。 **[點 4]** 客戶不同。 **[點 5]** 通富替 AMD 封裝，但沒揭露 2.5D。 **[點 6]** 產品不同。 **[點 7]** 力成約一半營收來自記憶體。 **[點 8]** 路線不同。 **[點 9]** Amkor 在台積電 3DFabric 聯盟，2.5D 有 11 家客戶。 **[點 10]** 所以 Amkor 是主要對手，也是唯一在 AI 業務上和日月光正面競爭的一家。

<sub>114 字，約 49 秒</sub>

**第 24 頁 · 5-3 Threats**

> 標題：No threat hits before 2028; ASE's answer to Amkor is to stay ahead on capacity  
> 中文：2028 年前沒有威脅會發生；面對 Amkor，日月光靠產能維持領先

**English**

Next, when could each threat hit, and how would ASE respond? **[Click 1]** Xintec has the smallest impact; the CFO expects little change in share. **[Click 2]** SoIC is TSMC's in-house 3D stacking. If it replaced CoWoS, less work would be outsourced, but today SoIC chips still go into CoWoS packages, so we see it as a post-2030 issue. **[Click 3]** One broker expects Amkor to match ASE's AI capacity by end-2028. But in 2027 ASE has almost twice Amkor's capacity, and it is still expanding. **[Click 4]** The biggest risk is demand. But 2027 demand is above ASE's capacity, so a mild slowdown would absorb the excess first. **[Click 5]** On competition, Amkor is the one to watch, and ASE remains ahead.

**中文**

接著看各個威脅什麼時候會發生，日月光又怎麼應對？ **[點 1]** 精材影響最小，財務長預期市占不會有太大變化。 **[點 2]** SoIC 是台積電內部的 3D 堆疊。如果它取代 CoWoS，外包的工作會變少；但目前 SoIC 晶片仍要放進 CoWoS 封裝，所以我們看作 2030 年後的議題。 **[點 3]** 一家券商預期 Amkor 在 2028 年底的 AI 產能會追上日月光。但 2027 年日月光的產能接近 Amkor 的兩倍，而且還在擴。 **[點 4]** 最大的風險是需求。不過 2027 年需求仍高於日月光的產能，溫和放緩會先吃掉多出來的部分。 **[點 5]** 在競爭面，要盯的是 Amkor，而日月光仍然領先。

<sub>123 字，約 53 秒</sub>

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
+35% upside  
> 中文：目標價 657 元，上漲空間 35%

**English**

Valuation. EV to invested capital against ROIC gives a 12-month target of 657, 35 percent upside; the DCF cross-check gives 656.

**中文**

估值。EV/IC 對 ROIC 得到 12 個月目標價 657 元，上漲 35%；交叉驗證的 DCF 是 656 元。

<sub>21 字，約 9 秒</sub>

**第 29 頁 · 7-1 EV/IC vs ROIC**

> 標題：EV/IC tracks ROIC more closely than P/B tracks ROE  
> 中文：EV/IC 跟 ROIC 的連動，比 P/B 跟 ROE 更緊密

**English**

ASE is capital-heavy, so we value it on return on capital. **[Click 1]** This is forward EV to invested capital. **[Click 2]** And this is forward ROIC, with our forecast to 2028; the two lines move together. **[Click 3]** Their correlation is 0.55. So the multiple follows return: at our 2028 ROIC of 18 percent, the target EV to invested capital is 2.85 times. **[Click 4]** Price to book and ROE move together less, 0.52, because ROE uses net income, which also picks up non-operating items such as FX and asset-disposal gains. So EV/IC is our primary method.

**中文**

日月光是資本密集的公司，所以用資本報酬來估值。 **[點 1]** 這是預估 EV/IC。 **[點 2]** 這是預估 ROIC，延伸到我們 2028 年的預測；兩條線一起走。 **[點 3]** 兩者的相關係數是 0.55。所以倍數跟著報酬走：2028 年 ROIC 18%，目標 EV/IC 是 2.85 倍。 **[點 4]** P/B 和 ROE 的連動比較弱，相關係數 0.52，因為 ROE 用的是淨利，會受到匯兌、處分利益這些業外收入干擾。所以 EV/IC 是我們的主要方法。

<sub>99 字，約 42 秒</sub>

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

> 標題：EV/IC (NT$657) and DCF (NT$656) both sit well above the NT$485 share price  
> 中文：EV/IC（657 元）和 DCF（656 元）都明顯高於 485 元的股價

**English**

EV to invested capital gives 657. **[Click 1]** The DCF gives 656, and 587 to 737 with WACC half a point either way, all above 485.

**中文**

EV/IC 得到 657 元。 **[點 1]** DCF 得到 656 元；WACC 上下調 0.5 個百分點是 587 到 737 元，全部高於 485 元。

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

> 標題：A 2023 repeat cuts the target to NT$387 (−20%); our case is +35%  
> 中文：2023 年重演，目標價降到 387 元（−20%）；我們的情境是 +35%

**English**

We test the worst recent case: a repeat of 2023, the last downturn. Our case: mainstream ATM grows 15 percent in 2028 and full-process runs at 91 percent; ROIC is 18 percent and the target 657. **[Click 1]** A 2023 repeat: mainstream ATM falls 15 percent and full-process runs at 60 percent. Revenue is about 200 billion lower. And as in 2023, the lost sales take away about half their value in gross profit, so gross margin falls from 26.6 to 22.8 percent. ROIC falls to 12 percent, and the target to 387. **[Click 2]** That is 20 percent below today's price, against 35 percent upside in our case. The price implies a ROIC of 14.2 percent, between our 18 and the 12 of a 2023 year: the market already prices in more than half of a downturn.

**中文**

我們測試最近一次最糟的情況：2023 年重演，也就是上一次的衰退。我們的情境：2028 年主流 ATM 成長 15%，全製程稼動率 91%；ROIC 18%，目標價 657 元。 **[點 1]** 2023 年重演：主流 ATM 衰退 15%，全製程稼動率 60%，營收少約 2,000 億。而且就像 2023 年，少掉的營收大約一半是毛利，所以毛利率從 26.6% 掉到 22.8%。ROIC 降到 12%，目標價降到 387 元。 **[點 2]** 這比現價低 20%，而我們的情境有 35% 上漲空間。現價隱含的 ROIC 是 14.2%，介於我們的 18% 和 2023 年的 12% 之間：市場已經反映了超過一半的衰退。

<sub>138 字，約 59 秒</sub>
