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
| 04 Key point 2 · Duration | 林冠丞 | 3 | 231 | 1.6 分 | 已有講稿 |
| 05 Key point 3 · Competition | 林冠丞 | 4 | 443 | 3.2 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 331 | 2.4 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 5 | 511 | 3.6 分 | 已有講稿 |
| 08 Back to conclusion | 黃杉彬 | 1 | 133 | 0.9 分 | 已有講稿 |
| **已收段落合計** | | **16** | **1649** | **11.8 分** | |

## 數字對照

講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。

| 數字 | 頁 |
|---|---|
| NT$579 | 31 |
| NT$656 | 30, 31 |
| NT$657 | 27, 29, 30, 31, 32 |

## 逐頁講稿

### 04 · Key point 2 · Duration（講者：林冠丞）

**第 17 頁 · 04 · Key point 2 · Duration**

> 標題：TSMC likely keeps outsourcing; full-process could extend it  
> 中文：台積電很可能繼續外包；全製程可能讓這段期間更長

**English**

Our second key point is duration: can ASE keep its new capacity full? Our base case is yes, at least through 2028. The bear case rests on two concerns: that TSMC takes the work back or shifts it to Xintec, and that full-process has no real orders behind it. We take them in turn.

**中文**

我們的第二個重點是持續性：日月光能不能讓新產能維持滿載？我們的基準情境是可以，至少到 2028 年。看空的論點主要有兩個：一是台積電把後段收回自做，或轉給精材；二是全製程只有題材，沒有訂單支撐。我們逐一來看。

<sub>54 字，約 23 秒</sub>

**第 18 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

Start with TSMC. Click one: this is TSMC's CoWoS back-end, split between ASE and TSMC's in-house capacity. Click two: the only new entrant is Xintec, a TSMC affiliate. We model it at 7 percent of volume in 2028 and 19 percent in 2029, which takes ASE's share from 79 percent to 67. Click three: but the pool keeps growing with TSMC's capacity, so ASE's wafer volume still rises, by about 20 percent in 2028 and 6 percent in 2029. ASE gives up share, not volume, and it is volume that fills the capacity.

**中文**

先看台積電。（點一下）這是台積電 CoWoS 的後段，由日月光和台積電自有產能分攤。（點兩下）唯一的新進者是台積電轉投資的精材。我們假設它 2028 年占 7%、2029 年占 19%，日月光的占比因此從 79% 降到 67%。（點三下）但總量隨台積電產能持續擴大，日月光的片數仍在成長：2028 年約 20%，2029 年約 6%。日月光讓出的是占比，不是片數；而填滿產能靠的是片數。

<sub>93 字，約 40 秒</sub>

**第 19 頁 · 4-2 Full-process customers**

> 標題：Server CPUs are about two thirds of 2027E full-process wafers  
> 中文：2027E 全製程片數約三分之二來自伺服器 CPU

**English**

The second concern is whether full-process demand is real. Click one: by our estimates, two server CPU programs, AMD's Venice and NVIDIA's Vera, account for roughly two thirds of 2027 full-process wafers. Click two: the balance comes from Broadcom, AWS and Marvell. This split is based on broker research, not confirmed orders, but these programs ramp through 2027 and 2028. Full-process brings in customers beyond TSMC, which diversifies demand and could extend the cycle. It is also where we are most exposed to competition.

**中文**

第二個疑慮是全製程的需求是否真實。（點一下）依我們的估計，AMD Venice 和 NVIDIA Vera 兩個伺服器 CPU 專案，約占 2027 年全製程片數的三分之二。（點兩下）其餘來自 Broadcom、AWS 和 Marvell。這個拆分依據券商研究，並非已確認的訂單，但這些專案都在 2027 到 2028 年放量。全製程把客戶延伸到台積電以外，分散了需求來源，也可能拉長這一輪週期。同時，這也是我們最容易受到競爭影響的地方。

<sub>84 字，約 36 秒</sub>

### 05 · Key point 3 · Competition（講者：林冠丞）

**第 20 頁 · 05 · Key point 3 · Competition**

> 標題：ASE is pulling away from peers  
> 中文：日月光正在拉開與同業的距離

**English**

Our third key point is competition: can peers shorten that duration? We look at how far ASE is ahead, which peers could realistically compete, and when that competition could bite.

**中文**

第三個重點是競爭：同業能不能縮短這段持續期？我們先看日月光領先多少，再看哪些同業真的能競爭，以及競爭什麼時候可能浮現。

<sub>30 字，約 13 秒</sub>

**第 21 頁 · 5-1 Market share**

> 標題：Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E  
> 中文：到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

**English**

Slide 3-7 showed ASE's margin lead; this is its scale lead. Click one: global outsourced packaging and test, by company. Click two: ASE's share held at around 25 percent through 2025 and rises to 36 percent by 2028 as LEAP ramps. Click three: Amkor, the number two, falls from 16 to 10 percent. The gain is driven by LEAP, about 12 points, and mainstream revenue still grows about 75 percent by 2028. ASE is widening its lead where the industry is growing fastest: advanced packaging.

**中文**

（點一下）全球委外封測市場，依公司拆分。（點兩下）日月光的市占到 2025 年大致維持在 25% 左右，隨 LEAP 放量，2028 年升至 36%。（點三下）第二大的 Amkor 從 16% 降到 10%。增量主要來自 LEAP，約 12 個百分點；主流封裝營收到 2028 年也仍成長約 75%。日月光正是在產業成長最快的先進封裝拉開差距。

<sub>85 字，約 36 秒</sub>

**第 22 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

So who could realistically take ASE's AI work? These are the six largest OSATs by revenue, and we screen them one at a time. Click one: Huatian sells about two thirds of its output in China, so it is largely a domestic play. Click two: JCET has 2.5D in production, but its growth is coming from Chinese AI customers and it discloses no link to TSMC, so the customer base is different. Click three: TFME is AMD's main packager, but what it discloses is large CPU substrate packaging, not 2.5D; at AMD it looks more like a division of labour with ASE than a contest for the same orders. Click four: Powertech overlaps in part, but memory is still about half its sales, and its AI bet is panel-level fan-out, a different format that only targets volume from 2027. Click five: that leaves Amkor, a member of TSMC's packaging alliance, with 2.5D work for eleven customers and a US plant coming in 2028. This is the competitor we track on the next slide.

**中文**

那麼，誰真的有能力拿走日月光的 AI 訂單？這是營收前六大的封測廠，我們逐一篩選。（點一下）華天約三分之二的營收在中國，主要是內需市場。（點兩下）長電有 2.5D 量產，但成長來自中國本土 AI 客戶，年報也沒有提到台積電，客戶群不同。（點三下）通富是 AMD 最主要的封測廠，但揭露的是 CPU 的大尺寸載板封裝，不是 2.5D；在 AMD 比較像是和日月光分工，而不是搶同一張訂單。（點四下）力成有部分重疊，但記憶體仍約占一半營收，AI 押的是面板級扇出型封裝，屬於不同的技術路線，2027 年才以量產為目標。（點五下）剩下的是 Amkor：台積電先進封裝聯盟成員、2.5D 有 11 家客戶，美國廠 2028 年投產。這是我們下一頁要追蹤的對手。

<sub>173 字，約 74 秒</sub>

**第 23 頁 · 5-3 Threats**

> 標題：Xintec is already in our numbers; Amkor is the real test of our full-process forecast  
> 中文：精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

**English**

So when could the remaining threats materialise? Click one: Xintec, already reflected in our estimates. Click two: Amkor, which one broker expects to match ASE's CoWoS-class capacity by the end of 2028. This is the bigger risk: it is not in our numbers, and it targets full-process, where we sit furthest above guidance. Click three: longer term, TSMC-led 3D stacking such as SoIC keeps more of the integration inside the fab; but today SoIC still sits on top of CoWoS, so this is a post-2030 question. Click four: one risk that is not about competition is a slowdown in data-centre spending. Our base case already trims 2028 full-process by 5 percent; if ASE's TSMC volume also fell 10 percent, the target would drop to about 632, just below our 10 percent buy threshold, so we will keep a close eye on hyperscaler capex. Net, on competition, Amkor is the key risk to monitor through 2028.

**中文**

那剩下的威脅什麼時候可能浮現？（點一下）精材，已反映在我們的預估中。（點兩下）Amkor，一家券商預期它在 2028 年底的類 CoWoS 產能將追上日月光。這是較大的風險：它不在我們的數字裡，而且直接衝擊全製程，也就是我們高出指引最多的部分。（點三下）較長期來看，台積電主導的 SoIC 等 3D 堆疊技術，會把更多整合步驟留在晶圓廠內完成；不過目前 SoIC 仍要搭配 CoWoS 使用，所以這是 2030 年以後的議題。（點四下）另一個風險和競爭無關，是資料中心支出放緩。我們的基準情境已經把 2028 年全製程下修 5%；如果日月光承接的台積電量再少 10%，目標價會降到約 632 元，略低於 10% 的買進門檻，所以我們會密切留意雲端大廠的資本支出。整體而言，就競爭來說，2028 年前最需要追蹤的是 Amkor。

<sub>155 字，約 66 秒</sub>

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

> 標題：EV/IC is in line with ROIC; P/B is already ahead of ROE  
> 中文：EV/IC 和 ROIC 同步；P/B 已經跑在 ROE 前面

**English**

Why EV to invested capital? ASE is capital-heavy, and the market pays for the return it earns on that capital. The top chart is EV to invested capital against ROIC; the bottom one is price to book against ROE. Click one: the blue line is forward EV over invested capital. The median since 2019 is 1.3 times; today it is 2.9 times. Click two: the teal line is forward ROIC. It moved from about 10 percent to 17 percent, and the dashed part is our model, 18 percent by 2028. So the higher multiple is backed by higher returns. Click three: the market has paid a median 15.7 times ROIC; at 579 it pays 16.3 times, close to history. Applied to our 2028 ROIC, the median gives 2.85 times at the end of 2027, our 12-month target. Click four: price to book against ROE tells the same story, but on book value the stock is already full: 15.9 times ROE against a 12.3 times median. ROE is lifted by the debt we saw in 6-2, and ROIC is not, so we use EV to invested capital as the primary method.

**中文**

為什麼用 EV/IC？日月光是資本密集的公司，市場買單的是它投入資本能賺到的報酬。上面是 EV/IC 對 ROIC，下面是股價淨值比 P/B 對 ROE。（點一下）藍線是未來 12 個月的 EV/IC，2019 年以來的中位數是 1.3 倍，現在是 2.9 倍。（點兩下）綠線是未來 12 個月的 ROIC，從約 10% 升到 17%；虛線是我們模型的預估，2028 年到 18%。所以倍數變高是有報酬率支撐的。（點三下）市場過去給的中位數是 ROIC 的 15.7 倍；以 579 元計算是 16.3 倍，和歷史差不多。把中位數套到 2028 年的 ROIC，2027 年底的 EV/IC 是 2.85 倍，也就是我們 12 個月的目標。（點四下）P/B 對 ROE 也是同樣的關係，但以淨值來看股價已經不便宜：現在是 ROE 的 15.9 倍，中位數只有 12.3 倍。ROE 被 6-2 看到的負債墊高了，ROIC 不會，所以我們用 EV/IC 當主要方法。

<sub>190 字，約 81 秒</sub>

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

### 08 · Back to conclusion（講者：黃杉彬）

**第 32 頁 · 08 · Back to conclusion**

> 標題：BUY, NT$657: what would change our view  
> 中文：買進，目標價 657 元：什麼情況會改變我們的看法

**English**

Back to our conclusion: BUY, with a 12-month target of 657, 13 percent above 579. Here is what would change our view. Click one: this bar is the share price. Above 637, which is 10 percent upside, we stay BUY; between 579 and 637 we would move to HOLD; below 579, to SELL. Click two: any one of three things would move us to HOLD: full-process revenue in 2028 below about 3.3 billion US dollars, TSMC's 2028 CoWoS about 7 percent below our capacity estimate, or about 200 thousand more back-end wafers kept by TSMC and other OSATs. Click three: we would turn SELL only if full-process just meets company guidance and CoWoS is 10 percent lower. Click four: on the upside, if the ATM margin reaches company guidance, the value is 686.

**中文**

回到我們的結論：買進，12 個月目標價 657 元，比 579 元高 13%。接下來說明什麼情況會改變我們的看法。（點一下）這條是股價區間：高於 637 元，也就是上漲空間 10% 以上，我們維持買進；在 579 到 637 元之間會改成持有；低於 579 元則改成賣出。（點兩下）以下三件事只要發生一件，我們就改成持有：2028 年全製程營收低於約 33 億美元；台積電 2028 年 CoWoS 比我們估的產能低約 7%；或台積電和其他封測廠多留下約 20 萬片後段。（點三下）只有在全製程只達到公司指引、而且 CoWoS 再少 10% 的情況下，我們才會改成賣出。（點四下）往上看，如果 ATM 毛利率達到公司指引，價值是 686 元。

<sub>133 字，約 57 秒</sub>
