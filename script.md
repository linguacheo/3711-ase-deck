# script：講稿（自動產生，請勿手動修改）

這份檔案由 `_build/make_script.py` 從 `index.html` 的講者備註產生，每次執行 `python -I _build/build_deck.py` 都會一起更新。
要改講稿，直接改 `script_edit.md`（格式見檔頭說明），重建後再提交。還沒搬進 `script_edit.md` 的頁面，講稿仍在 build 程式的 notes 裡（`build_deck.py`、`company_economics.py`、`gov_val.py`）。
目前收錄的段落：04、05、06、07。要把自己的段落放進來，在 `_build/make_script.py` 的 `INCLUDE` 加上段落編號，講者名字填在 `SPEAKERS`。
頁碼是整份簡報的頁碼。

中文對照：`script_edit.md` 裡的頁面，中英文寫在同一段。其他頁面的中文寫在 `_build/data/講稿_zh.json`，以投影片的 data-title 對應（就是每頁粗體「第 N 頁 · 」後面那串）；那些頁的英文改了，會標「中文需更新」，改好中文後，把那一頁的 `en` 欄位刪掉，重建時會重新記錄。

時間以每分鐘 140 個英文字估算；佔位頁（還沒寫講稿）不計。整場 15 分鐘。

## 各段時間

| 段落 | 講者 | 頁數 | 字數 | 估計時間 | 狀態 |
|---|---|---:|---:|---:|---|
| 04 Key point 2 · Duration | 林冠丞 | 3 | 228 | 1.6 分 | 已有講稿 |
| 05 Key point 3 · Competition | 林冠丞 | 4 | 438 | 3.1 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 331 | 2.4 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 5 | 447 | 3.2 分 | 已有講稿 |
| **已收段落合計** | | **15** | **1444** | **10.3 分** | |

## 數字對照

講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。

| 數字 | 頁 |
|---|---|
| NT$579 | 28, 31 |
| NT$632 | 23 |
| NT$656 | 30, 31 |
| NT$657 | 27, 29, 30, 31 |

## 逐頁講稿

### 04 · Key point 2 · Duration（講者：林冠丞）

**第 17 頁 · 04 · Key point 2 · Duration**

> 標題：TSMC likely keeps outsourcing; full-process could extend it  
> 中文：台積電很可能繼續外包；全製程可能讓這段期間更長

**English**

Our second key point is duration: we expect ASE to keep its new capacity fully loaded through at least 2028. The bear case rests on two concerns: that TSMC insources the back-end or shifts it to Xintec, and that full-process lacks firm orders. We address each in turn.

**中文**

第二個重點是持續性：我們預期日月光的新產能至少到 2028 年都能維持滿載。看空的論點有兩個：一是台積電把後段收回自做或轉給精材，二是全製程缺乏確定訂單。以下逐一說明。

<sub>48 字，約 21 秒</sub>

**第 18 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

First, TSMC. Click one: TSMC's CoWoS back-end volume, split between ASE and TSMC's in-house capacity. Click two: the only new entrant is Xintec, a TSMC affiliate. We assume it takes 7 percent of volume in 2028 and 19 percent in 2029, which lowers ASE's share from 79 to 67 percent. Click three: however, the pool expands with TSMC's capacity, so ASE's wafer volume still grows about 20 percent in 2028 and 6 percent in 2029. ASE cedes share, not volume, and volume is what drives utilisation.

**中文**

先看台積電。（點一下）這是台積電 CoWoS 的後段量，由日月光和台積電自有產能分攤。（點兩下）唯一的新進者是台積電轉投資的精材。我們假設它 2028 年取得 7% 的量、2029 年取得 19%，日月光的占比因此從 79% 降至 67%。（點三下）不過總量隨台積電產能擴大，日月光的片數 2028 年仍成長約 20%、2029 年約 6%。日月光讓出的是占比，不是片數；決定稼動率的是片數。

<sub>86 字，約 37 秒</sub>

**第 19 頁 · 4-2 Full-process customers**

> 標題：Server CPUs are about two thirds of 2027E full-process wafers  
> 中文：2027E 全製程片數約三分之二來自伺服器 CPU

**English**

The second concern is whether full-process demand is real. Click one: we estimate that two server CPU programmes, AMD's Venice and NVIDIA's Vera, account for roughly two thirds of 2027 full-process wafers. Click two: Broadcom, AWS and Marvell make up the balance. This mix is based on broker research rather than confirmed orders, but all of these programmes ramp through 2027 and 2028. Full-process extends ASE's customer base beyond TSMC, which diversifies demand and could lengthen the cycle. It is also the segment most exposed to competition, which brings us to our third point.

**中文**

第二個疑慮是全製程的需求是否真實。（點一下）我們估計 AMD Venice 和 NVIDIA Vera 兩個伺服器 CPU 專案，約占 2027 年全製程片數的三分之二。（點兩下）其餘來自 Broadcom、AWS 和 Marvell。這個組合依據券商研究，並非已確認的訂單，但這些專案都在 2027 到 2028 年放量。全製程把客戶延伸到台積電以外，分散需求來源，也可能拉長這一輪週期。它同時是最容易受到競爭影響的業務，也就是我們的第三個重點。

<sub>94 字，約 40 秒</sub>

### 05 · Key point 3 · Competition（講者：林冠丞）

**第 20 頁 · 05 · Key point 3 · Competition**

> 標題：ASE is pulling away from peers  
> 中文：日月光正在拉開與同業的距離

**English**

Our third key point is competition: can peers shorten that duration? We address three questions: how large ASE's lead is, which peers are credible competitors, and when that competition could materialise.

**中文**

第三個重點是競爭：同業能否縮短這段持續期？我們看三個問題：日月光領先多少、哪些同業具備實際競爭力，以及競爭何時可能浮現。

<sub>31 字，約 13 秒</sub>

**第 21 頁 · 5-1 Market share**

> 標題：Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E  
> 中文：到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

**English**

Slide 3-7 showed ASE's margin lead; this slide shows its scale lead. In our view, ASE's edge is capacity and qualification lock-in, not proprietary technology. Click one: global outsourced packaging and test market share by company. Click two: ASE's share was stable at around 25 percent through 2025; we forecast 36 percent by 2028 as LEAP ramps. Click three: Amkor, the number two, declines from 16 to 10 percent. LEAP contributes about 12 points of the gain, while mainstream revenue still grows about 75 percent by 2028. ASE is extending its lead in the fastest-growing segment, advanced packaging.

**中文**

3-7 頁看的是日月光的毛利領先，這頁看規模領先。我們認為日月光的優勢在產能和認證綁定，不是獨家技術。（點一下）全球委外封測市場的各公司市占。（點兩下）日月光的市占到 2025 年持平在約 25%；隨 LEAP 放量，我們預估 2028 年升至 36%。（點三下）第二大的 Amkor 從 16% 降至 10%。增量中約 12 個百分點來自 LEAP，主流封測營收到 2028 年也仍成長約 75%。日月光正在成長最快的先進封裝擴大領先。

<sub>98 字，約 42 秒</sub>

**第 22 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

Which peers could credibly take ASE's AI business? We screen the six largest OSATs by revenue. Click one: Huatian generates about two thirds of its revenue in China; it is primarily a domestic play. Click two: JCET has 2.5D in volume production, but its growth comes from Chinese AI customers and it discloses no TSMC relationship, so the customer bases do not overlap. Click three: TFME is AMD's main packager, but its disclosed work is large-substrate CPU packaging, not 2.5D; at AMD we see a division of labour with ASE rather than direct competition. Click four: Powertech overlaps partially, but memory is still about half of its revenue, and its AI strategy is panel-level fan-out, a different format that targets volume only from 2027. Click five: that leaves Amkor, a member of TSMC's packaging alliance, with 2.5D programmes at eleven customers and a US plant due in 2028. Amkor is the competitor we track on the next slide.

**中文**

哪些同業有能力拿走日月光的 AI 業務？我們篩選營收前六大的封測廠。（點一下）華天約三分之二的營收在中國，主要是內需市場。（點兩下）長電有 2.5D 量產，但成長來自中國本土 AI 客戶，也未揭露與台積電的合作，客戶群不重疊。（點三下）通富是 AMD 最主要的封測廠，但揭露的是 CPU 大尺寸載板封裝，不是 2.5D；在 AMD，我們看到的是和日月光分工，而不是直接競爭。（點四下）力成部分重疊，但記憶體仍約占一半營收，AI 布局押在面板級扇出型封裝，屬於不同的技術路線，2027 年才以量產為目標。（點五下）剩下的是 Amkor：台積電先進封裝聯盟成員，2.5D 有 11 家客戶，美國廠預計 2028 年投產。下一頁追蹤的就是 Amkor。

<sub>158 字，約 68 秒</sub>

**第 23 頁 · 5-3 Threats**

> 標題：Xintec is already in our numbers; Amkor is the real test of our full-process forecast  
> 中文：精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

**English**

When could the remaining threats materialise? Click one: Xintec is already reflected in our estimates. Click two: Amkor, which one broker expects to match ASE's CoWoS-class capacity by end-2028. This is the larger risk: it is not in our numbers, and it targets full-process, where our forecast sits furthest above guidance. Click three: longer term, TSMC-led 3D stacking such as SoIC keeps more of the integration inside the fab; however, SoIC still sits on top of CoWoS today, so we view this as a post-2030 issue. Click four: the main risk outside competition is a slowdown in data-centre capex. Our base case already cuts 2028 full-process by 5 percent; a further 10 percent decline in ASE's TSMC volume would lower our target price to about NT$632, just below our 10 percent buy threshold. Hyperscaler capex is therefore a key indicator we monitor. Net, Amkor is the principal competitive risk through 2028.

**中文**

剩下的威脅何時可能浮現？（點一下）精材已反映在我們的預估中。（點兩下）Amkor：一家券商預期它在 2028 年底的類 CoWoS 產能將追上日月光。這是較大的風險：它不在我們的數字裡，而且衝擊的是全製程，也就是我們的預估高出指引最多的部分。（點三下）長期而言，台積電主導的 SoIC 等 3D 堆疊，會把更多整合步驟留在晶圓廠內；不過目前 SoIC 仍要搭配 CoWoS，因此我們視為 2030 年以後的議題。（點四下）競爭以外的主要風險是資料中心資本支出放緩。我們的基準情境已把 2028 年全製程下修 5%；若日月光承接的台積電量再少 10%，目標價會降至約 632 元，略低於 10% 的買進門檻。因此雲端大廠的資本支出是我們追蹤的關鍵指標。整體而言，2028 年前最主要的競爭風險是 Amkor。

<sub>151 字，約 65 秒</sub>

### 06 · Governance（講者：黃杉彬）

**第 24 頁 · 06 · Governance**

> 標題：Fair governance, stretched dividend  
> 中文：治理公平，股利吃緊

**English**

Before valuation, governance. We used the five governance questions from class. Four of them are fine. The one we flag is the dividend: ASE keeps a 70 percent payout while free cash flow is negative, so the dividend is paid with borrowed money.

**中文**

談估值之前，先看治理。我們用課堂上的五個治理問題逐一檢查，其中四題沒有問題。我們標記的是股利：自由現金流是負的，日月光仍維持 70% 的配息率，等於借錢發股利。

<sub>43 字，約 18 秒</sub>

**第 25 頁 · 6-1 Governance check**

> 標題：ASE passes four of five governance questions; the flag is a dividend above free cash flow  
> 中文：日月光五個治理問題過了四個；唯一的紅旗是股利高於自由現金流

**English**

Click one: the board and minority shareholders. The board has nine seats and three independent directors, which is what the articles require. Four of the nine seats belong to the Chang family: the chairman, his brother, his daughter and his son-in-law. So we call the board a watch item, not a red flag. The chairman controls 21.4 percent, there is one vote per share, the audit committee is all independent, and ASE files a full 20-F because its ADR trades in New York. Click two: there is no material pending litigation. The only case in the 20-F, the K7 wastewater fine from 2013, was settled in July 2024. ASE is private and family-controlled; no state or private-equity owner. Click three: the one flag is the dividend, which is the next slide.

**中文**

（點一下）先看董事會和小股東。董事會 9 席，其中 3 席獨立董事，符合公司章程的要求。9 席裡有 4 席是張家人：董事長、他的弟弟、女兒和女婿，所以我們把董事會列為「觀察」，不算紅旗。董事長掌控 21.4% 的股權，一股一票，審計委員會全由獨立董事組成；日月光的 ADR 在紐約掛牌，所以要交完整的 20-F 年報。（點兩下）沒有重大的未決訴訟。20-F 唯一揭露的案子是 2013 年 K7 廠的廢水罰款，已在 2024 年 7 月和解。日月光是家族控制的民營公司，沒有政府或私募基金股東。（點三下）唯一的紅旗是股利，下一頁說明。

<sub>131 字，約 56 秒</sub>

**第 26 頁 · 6-2 Dividends vs FCF**

> 標題：Since 2024 dividends exceed free cash flow, so ASE borrows to pay them  
> 中文：2024 年起股利超過自由現金流，日月光借錢發股利

**English**

Does ASE pay more than it can? Click one: the navy bars are cash dividends paid: about 29 billion this year, 66 billion in 2027 and 109 billion in 2028. Click two: the orange line is the payout ratio. Since 2024 ASE has paid about 70 percent of last year's profit, and our model keeps it there. So dividends rise only because earnings rise; the payout itself is not higher than before. Click three: the teal bars are free cash flow. Until 2023 it covered the dividend easily. From 2024 it does not, because the AI capex cycle takes the operating cash: minus 168 billion this year and minus 133 billion next year. Click four: so from 2024 ASE borrows to pay the dividend, and net debt goes from 116 to 619 billion by 2028. Net debt to equity stays below one times, so this is affordable, but it is a risk if the AI cycle turns.

**中文**

日月光發的股利超過它的能力嗎？（點一下）深藍色長條是實際發放的現金股利：今年約 290 億元，2027 年 660 億元，2028 年 1,090 億元。（點兩下）橘色線是配息率。2024 年起日月光大約配出前一年獲利的 70%，我們的模型也維持在這個水準。所以股利增加只是因為獲利增加，配息率本身沒有比以前高。（點三下）綠色長條是自由現金流。2023 年以前都足以支應股利；2024 年起就不夠了，因為 AI 擴產的資本支出吃掉了營業現金流：今年是負 1,680 億元，明年是負 1,330 億元。（點四下）所以 2024 年起日月光是借錢發股利，淨負債從 1,160 億元升到 2028 年的 6,190 億元。淨負債對股東權益仍低於 1 倍，負擔得起；但萬一 AI 景氣反轉，這就是風險。

<sub>157 字，約 67 秒</sub>

### 07 · Valuation（講者：黃杉彬）

**第 27 頁 · 07 · Valuation**

> 標題：NT$657 target,
+13% upside  
> 中文：目標價 657 元，上漲空間 13%

**English**

Now valuation. Our primary method is return-based: EV to invested capital against ROIC. It gives a 12-month target of 657 dollars, 13 percent above today's price of 579. The DCF, our cross-check, gives 656. Four slides: why this multiple, how we get 657, the DCF, and all methods side by side.

**中文**

接著是估值。我們的主要方法是報酬率法：EV/IC 對 ROIC，得到 12 個月目標價 657 元，比目前股價 579 元高 13%。交叉驗證的 DCF 得到 656 元。接下來四頁：為什麼用這個倍數、657 元怎麼算出來、DCF，以及兩種方法並排比較。

<sub>51 字，約 22 秒</sub>

**第 28 頁 · 7-1 EV/IC vs ROIC**

> 標題：EV/IC moves with ROIC; at NT$579 the market pays 16.3× ROIC, just above the 15.7× median  
> 中文：EV/IC 跟著 ROIC 走；股價 579 元時，市場付的是 ROIC 的 16.3 倍，略高於 15.7 倍的中位數

**English**

Why EV to invested capital? ASE is a capital-heavy company, and the market pays for the return it earns on that capital. Click one: the blue line is forward EV over invested capital. The median since 2019 is 1.3 times; today it is 2.9 times. Click two: the teal line is forward ROIC. It moved from about 10 percent to 17 percent, so the higher multiple is backed by higher returns. Click three: that is why we value the ratio between the two. Over seven years the market paid a median 15.7 times ROIC; at 579 it pays 16.3 times, a little above history, so the stock is no longer cheap on this measure; the upside comes from ROIC rising to about 18 percent in 2028.

**中文**

為什麼用 EV/IC？日月光是資本密集的公司，市場買單的是它投入資本能賺到的報酬。（點一下）藍線是未來 12 個月的 EV/IC，2019 年以來的中位數是 1.3 倍，現在是 2.9 倍。（點兩下）綠線是未來 12 個月的 ROIC，從約 10% 升到 17%，所以倍數變高是有報酬率支撐的。（點三下）因此我們看兩者的比值。過去七年市場付的中位數是 ROIC 的 15.7 倍；以 579 元計算是 16.3 倍，略高於歷史水準，所以從這個指標看股價已經不便宜；上漲空間來自 2028 年 ROIC 升到約 18%。

<sub>126 字，約 54 秒</sub>

**第 29 頁 · 7-2 EV/IC target**

> 標題：2028E ROIC of 18% × the 15.7× median gives a target EV/IC of 2.85× and NT$657  
> 中文：2028E ROIC 18% × 15.7 倍中位數，得到目標 EV/IC 2.85 倍和 657 元

**English**

Here is how we get the number. Click one: our model has ROIC of 18.1 percent in 2028, which is the next twelve months at the end of 2027. Multiply by the 15.7 times historical median and the target EV to invested capital is 2.85 times. Click two: invested capital in 2028 is 1.3 trillion, so enterprise value is 3.7 trillion. Click three: we subtract 619 billion of net debt and divide by 4.69 billion shares. The target price is 657 dollars, 13 percent above 579.

**中文**

目標價這樣算。（點一下）模型預估 2028 年的 ROIC 是 18.1%，也就是 2027 年底往後看 12 個月。乘上歷史中位數 15.7 倍，目標 EV/IC 是 2.85 倍。（點兩下）2028 年的投入資本是 1.3 兆元，所以企業價值是 3.7 兆元。（點三下）扣掉 6,190 億元的淨負債，再除以 46.9 億股，目標價是 657 元，比 579 元高 13%。

<sub>86 字，約 37 秒</sub>

**第 30 頁 · 7-3 DCF**

> 標題：DCF gives NT$656, in line with NT$657 from EV/IC; 83% of the value is in the terminal year  
> 中文：DCF 得到 656 元，和 EV/IC 的 657 元一致；83% 的價值來自終值

**English**

The DCF is our cross-check. The assumptions are in the caption: WACC 8.0 percent, terminal growth 2 percent, and in the final year capex equals depreciation. Click one: free cash flow to the firm. 2027 is still negative because of capex of 400 billion; it turns positive in 2028 and grows as capex fades to 11 percent of sales. Click two: enterprise value is 3.1 trillion, and 83 percent of it is terminal value, so the DCF is very sensitive to long-run assumptions. That is why it is a cross-check, not the main method. Click three: the 12-month DCF value is 656 dollars, within one dollar of the 657 from EV to invested capital.

**中文**

DCF 是我們的交叉驗證。主要假設寫在圖說：WACC 8.0%、永續成長率 2%，最後一年資本支出等於折舊。（點一下）這是公司自由現金流。2027 年因為 4,000 億元的資本支出仍是負的；2028 年轉正，之後資本支出降到營收的 11%，現金流逐年增加。（點兩下）企業價值 3.1 兆元，其中 83% 是終值，所以 DCF 對長期假設非常敏感，這也是它只當交叉驗證、不當主要方法的原因。（點三下）DCF 的 12 個月目標價是 656 元，和 EV/IC 的 657 元相差不到 1 元。

<sub>114 字，約 49 秒</sub>

**第 31 頁 · 7-4 Methods**

> 標題：EV/IC (NT$657) and DCF (NT$656) both sit well above the NT$579 share price  
> 中文：EV/IC（657 元）和 DCF（656 元）都明顯高於 579 元的股價

**English**

Both methods on one line. The dashed line is the share price, 579. Click one: our primary method, EV to invested capital, gives 657. Click two: the DCF gives 656. Moving WACC by half a point either way gives 587 to 737, so even the low end is above today's price. Two independent methods land within one dollar of each other, so our 12-month target is 657, 13 percent upside.

**中文**

兩種方法放在同一條線上。虛線是股價 579 元。（點一下）主要方法 EV/IC 得到 657 元。（點兩下）DCF 得到 656 元。WACC 上下調 0.5 個百分點，區間是 587 到 737 元，連最低點都高於目前股價。兩種獨立的方法相差不到 1 元，所以我們的 12 個月目標價是 657 元，上漲空間 13%。

<sub>70 字，約 30 秒</sub>
