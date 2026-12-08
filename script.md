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
| 04 Investment thesis 2 · LEAP sustainability | 林冠丞 | 3 | 315 | 2.2 分 | 已有講稿 |
| 05 Investment thesis 3 · Competitors | 林冠丞 | 4 | 509 | 3.6 分 | 已有講稿 |
| 06 Governance | 黃杉彬 | 3 | 331 | 2.4 分 | 已有講稿 |
| 07 Valuation | 黃杉彬 | 6 | 666 | 4.8 分 | 已有講稿 |
| 08 Back to conclusion | 黃杉彬 | 1 | 139 | 1.0 分 | 已有講稿 |
| **已收段落合計** | | **17** | **1960** | **14.0 分** | |

## 數字對照

講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。

| 數字 | 頁 |
|---|---|
| NT$484 | 32 |
| NT$579 | 31 |
| NT$656 | 30, 31 |
| NT$657 | 27, 29, 30, 31, 33 |

## 逐頁講稿

### 04 · Investment thesis 2 · LEAP sustainability（講者：林冠丞）

**第 17 頁 · 04 · Investment thesis 2 · LEAP sustainability**

> 標題：TSMC likely keeps outsourcing; full-process could extend it  
> 中文：台積電很可能繼續外包；全製程可能讓這段期間更長

**English**

Our second investment thesis is that LEAP growth lasts: we expect ASE's new capacity to stay full through at least 2028. Bears have two concerns: that TSMC brings this work back in-house or hands it to its affiliate Xintec, and that full-process demand is not backed by real orders. We take each in turn.

**中文**

第二個投資論點是 LEAP 成長的持續性：我們預期日月光的新產能至少到 2028 年都會滿載。看空的人有兩個擔心：一是台積電把這段工作收回自己做，或交給轉投資的精材；二是全製程的需求沒有實際訂單支撐。以下逐一說明。

<sub>54 字，約 23 秒</sub>

**第 18 頁 · 4-1 Xintec**

> 標題：In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~19%  
> 中文：在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

**English**

First, TSMC. On its last three earnings calls TSMC said its back-end capacity is short and that it will work more with outside packaging firms; most of its spending goes to wafer fabs, not packaging. So the question is not whether TSMC takes this work back, but how much goes to Xintec. Click one: this is the back-end of TSMC's CoWoS, the final packaging step for AI chips, split between ASE and TSMC itself. Click two: the only new player is Xintec, a TSMC affiliate. We assume it takes 7 percent of the work in 2028 and 19 percent in 2029, so ASE's share falls from 79 to 67 percent. Click three: but the total keeps growing with TSMC's capacity, so ASE still ships about 20 percent more wafers in 2028 and 6 percent more in 2029. ASE gives up share, not volume, and volume is what keeps its factories full.

**中文**

先看台積電。台積電最近三次法說會都說後段產能不足，要擴大和封測廠合作；它的資本支出大多投在晶圓廠，不在封裝。所以問題不是台積電會不會收回，而是精材會分走多少。（點一下）這是台積電 CoWoS 的後段，也就是 AI 晶片最後的封裝步驟，由日月光和台積電自己分著做。（點兩下）唯一的新進者是台積電轉投資的精材。我們假設它 2028 年拿走 7%、2029 年拿走 19%，日月光的占比因此從 79% 降到 67%。（點三下）但總量隨台積電擴產持續變大，日月光的出貨片數 2028 年仍多約 20%、2029 年多約 6%。日月光讓出的是占比，不是片數；讓工廠滿載的是片數。

<sub>151 字，約 65 秒</sub>

**第 19 頁 · 4-2 Full-process customers**

> 標題：Server CPUs are about two thirds of ASE’s 2027E full-process wafers  
> 中文：日月光 2027E 全製程片數約三分之二來自伺服器 CPU

**English**

The second concern is whether full-process demand is real. Full-process means ASE handles the whole packaging job and takes orders directly from chip designers, not through TSMC. Click one: we estimate that two server CPUs, AMD's Venice and NVIDIA's Vera, make up about two thirds of 2027 full-process volume. Click two: the rest comes from Broadcom, AWS and Marvell. This split comes from broker research, not confirmed orders, but all of these products ramp in 2027 and 2028. Full-process gives ASE customers beyond TSMC, which spreads its risk and could make this growth phase last longer. It is also where competition matters most, which brings us to our third point.

**中文**

第二個擔心是全製程的需求是否真實。全製程是指整段封裝都由日月光做，訂單直接來自晶片設計公司，不經過台積電。（點一下）我們估計 AMD Venice 和 NVIDIA Vera 兩款伺服器 CPU，約占 2027 年全製程量的三分之二。（點兩下）其餘來自 Broadcom、AWS 和 Marvell。這個拆分來自券商研究，不是已確認的訂單，但這些產品都在 2027 到 2028 年放量。全製程讓日月光有台積電以外的客戶，分散風險，也可能讓這一輪成長走得更久。這也是競爭最關鍵的地方，也就是我們的第三個重點。

<sub>110 字，約 47 秒</sub>

### 05 · Investment thesis 3 · Competitors（講者：林冠丞）

**第 20 頁 · 05 · Investment thesis 3 · Competitors**

> 標題：ASE is pulling away from peers  
> 中文：日月光正在拉開與同業的距離

**English**

Our third investment thesis is competition: can rivals cut this growth short? We look at three things: how far ASE is ahead, which rivals could really compete, and when that could happen.

**中文**

第三個投資論點是競爭：對手能不能讓這段成長提早結束？我們看三件事：日月光領先多少、哪些對手真的能競爭，以及什麼時候可能發生。

<sub>32 字，約 14 秒</sub>

**第 21 頁 · 5-1 Market share**

> 標題：Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E  
> 中文：到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

**English**

Slide 3-7 showed that ASE earns higher margins than its peers; this slide shows it is also pulling ahead in size. In our view, ASE wins because it has the capacity and is already approved by its customers, not because it owns unique technology. Click one: market share in outsourced chip packaging and testing, by company. Click two: ASE held about 25 percent through 2025; we expect 36 percent by 2028 as its AI packaging business, LEAP, grows. Click three: Amkor, the number two, drops from 16 to 10 percent. About 12 points of ASE's gain come from LEAP, and its traditional business still grows about 75 percent by 2028. ASE is pulling ahead in the fastest-growing part of the market.

**中文**

3-7 頁看到日月光的毛利比同業高，這頁看到它的規模也在拉開。我們認為日月光贏在有產能、而且已經通過客戶認證，不是靠獨家技術。（點一下）全球委外封測市場，各公司的市占。（點兩下）日月光到 2025 年大致維持在 25%；隨著 AI 封裝業務 LEAP 成長，我們預估 2028 年升到 36%。（點三下）第二大的 Amkor 從 16% 降到 10%。日月光增加的市占約 12 個百分點來自 LEAP，傳統業務到 2028 年也仍成長約 75%。日月光正在市場成長最快的地方拉開差距。

<sub>121 字，約 52 秒</sub>

**第 22 頁 · 5-2 Peer screen**

> 標題：Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work  
> 中文：前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

**English**

Which rivals could actually take ASE's AI business? We check the six largest packaging companies one by one. Click one: Huatian makes about two thirds of its sales in China and serves mostly local customers. Click two: so it mainly serves the domestic market, and we take it out. Click three: JCET already produces 2.5D packages, the type used for AI chips, but it reports no work with TSMC and its growth comes from Chinese AI customers. Click four: it serves different customers. Click five: TFME is AMD's main packager, but mostly for large CPUs, with no 2.5D disclosed. Click six: a different product; at AMD it works alongside ASE rather than against it. Click seven: Powertech still makes about half its sales from memory, and its AI bet, panel-level fan-out, only aims for volume from 2027. Click eight: a different track, so it is out too. Click nine: that leaves Amkor: a TSMC packaging partner, with 2.5D work for eleven customers and a US plant opening in 2028. Click ten: Amkor is the main rival, and the one we watch on the next slide.

**中文**

哪些對手真的能拿走日月光的 AI 業務？我們把前六大封測廠逐一檢查。（點一下）華天約三分之二的營收在中國，客戶多是本土廠商。（點兩下）所以它主要做內需市場，先排除。（點三下）長電已經量產 2.5D，也就是 AI 晶片用的封裝，但沒有揭露和台積電合作，成長來自中國本土 AI 客戶。（點四下）客戶群不同，排除。（點五下）通富是 AMD 最主要的封測廠，但以大型 CPU 為主，沒有揭露 2.5D。（點六下）產品不同；在 AMD，它和日月光是分工，不是互搶。（點七下）力成仍約一半營收來自記憶體，AI 押的是面板級扇出型封裝，2027 年才打算量產。（點八下）路線不同，也排除。（點九下）剩下的是 Amkor：台積電的封裝合作夥伴，2.5D 有 11 家客戶，美國廠 2028 年投產。（點十下）Amkor 是主要對手，也是下一頁要看的對象。

<sub>185 字，約 79 秒</sub>

**第 23 頁 · 5-3 Threats**

> 標題：Xintec is already in our numbers; Amkor is the real test of our full-process forecast  
> 中文：精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

**English**

So when could these threats show up? Click one: Xintec is already in our numbers. Click two: longer term, TSMC's newer 3D stacking technology, SoIC, keeps more of the work inside TSMC; but today SoIC is still used together with CoWoS, so we see this as an issue after 2030. Click three: the main risk outside competition is a slowdown in data-centre spending. It would hit full-process and mainstream packaging and testing first; TSMC's CoWoS volume is capacity-constrained, so we hold it. Our base case already trims 2028 full-process by 5 percent, and the Risk section shows what a deeper cut does to the target price. So we watch the big cloud companies' capital spending closely. Click four: that leaves Amkor, which one broker expects to match ASE's AI packaging capacity by the end of 2028. This is the bigger risk: it is not in our numbers, and it competes for full-process, where our forecast is furthest above company guidance. So Amkor is the main competitive risk to watch through 2028.

**中文**

那這些威脅什麼時候可能出現？（點一下）精材已經算在我們的數字裡。（點兩下）長期來看，台積電較新的 3D 堆疊技術 SoIC，會把更多工作留在台積電自己手上；但目前 SoIC 仍要和 CoWoS 一起用，所以我們看作 2030 年以後的議題。（點三下）競爭以外，主要的風險是資料中心支出放緩。它會先影響全製程和主流封測；台積電 CoWoS 量受產能限制，我們維持不變。我們的基準情境已經把 2028 年全製程下修 5%，更大幅度的下修對目標價的影響，會在風險段說明。所以我們會密切追蹤雲端大廠的資本支出。（點四下）剩下的是 Amkor：一家券商預期它到 2028 年底的 AI 封裝產能會追上日月光。這是比較大的風險：它不在我們的數字裡，而且搶的是全製程，也就是我們的預估比公司指引高最多的部分。所以 2028 年前最需要注意的競爭風險是 Amkor。

<sub>171 字，約 73 秒</sub>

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

**第 32 頁 · 7-5 Risk: 2023 stress test**

> 標題：If 2023 repeats, the target falls to ~NT$484; mainstream ATM, not full-process, drives the risk  
> 中文：如果 2023 年重演，目標價會掉到約 484 元；主要風險來自主流 ATM，不是全製程

**English**

Before we close, the risks. We stress-test the two parts of our forecast that are not capacity-constrained, and we use the last real downturn, 2023, as the guide. Click one: across the top is mainstream packaging and testing growth in 2028, from our plus 15 percent down to minus 20. Down the side is how full the new full-process lines run, from our 91 percent down to 50. Green is BUY, amber HOLD, red SELL. Click two: in 2023, ASE's ATM revenue fell 15 percent and its key equipment ran at about 60 percent. If both happen again in 2028, the target falls to about 484, 16 percent below today's price. Click three: the colours show what drives the rating. If mainstream ATM merely stops growing, we are at HOLD, 590. Full-process alone, even at 50 percent utilization, still gives 605, above today's price. So the thing to watch is mainstream demand, not only AI.

**中文**

結論之前，先看風險。我們對預估裡「不受產能限制」的兩塊做壓力測試，並以上一次真實的衰退，也就是 2023 年，作為參考。（點一下）橫軸是 2028 年主流封測營收的成長率，從我們預估的 +15% 一路到 −20%；縱軸是新的全製程產線稼動率，從我們預估的 91% 到 50%。綠色是買進、黃色持有、紅色賣出。（點兩下）2023 年日月光 ATM 營收衰退 15%，關鍵設備稼動率約 60%。如果 2028 年兩者同時重演，目標價會掉到約 484 元，比現價低 16%。（點三下）顏色告訴我們真正決定評等的是主流 ATM：只要它不再成長，我們就變成持有，590 元；全製程單獨發生，即使稼動率只有 50%，仍有 605 元，高於現價。所以要盯的是主流需求，不只是 AI。

<sub>155 字，約 66 秒</sub>

### 08 · Back to conclusion（講者：黃杉彬）

**第 33 頁 · 08 · Back to conclusion**

> 標題：BUY, NT$657 (+13%): ASE's new capacity earns more than the price implies  
> 中文：買進，目標價 657 元（+13%）：日月光新產能的報酬，高於股價隱含的水準

**English**

Back to our conclusion: BUY, with a 12-month target of 657, 13 percent above 579. Click one: on this bar, above 637 is BUY, between 579 and 637 HOLD, and below 579 SELL. Our target sits in the BUY zone. Click two: first, economics. ASE's new capacity should earn about 18 percent on capital, while today's price implies only 16.4. Click three: second, duration. TSMC's own back-end is short, so it keeps sending work to ASE, and full-process brings customers beyond TSMC. Click four: third, competition. LEAP lets ASE gain about 11 points of global share by 2028, and Amkor is the one rival to watch. Click five: what we watch: mainstream packaging and testing demand, where a repeat of 2023 would take the target to about 484, and a dividend that is still funded with debt. Thank you.

**中文**

回到我們的結論：買進，12 個月目標價 657 元，比 579 元高 13%。（點一下）這條是評等區間：高於 637 元是買進，579 到 637 元是持有，低於 579 元是賣出；我們的目標價落在買進區。（點兩下）第一，經濟效益：日月光新產能的資本報酬率約 18%，但現在股價只反映 16.4%。（點三下）第二，持續性：台積電自己的後段產能不足，會繼續委外給日月光；全製程還帶來台積電以外的客戶。（點四下）第三，競爭：LEAP 讓日月光到 2028 年多拿約 11 個百分點的全球市占，唯一要注意的對手是 Amkor。（點五下）我們會持續觀察兩件事：主流封測的需求，如果 2023 年重演，目標價會掉到約 484 元；以及仍靠借錢支付的股利。謝謝。

<sub>139 字，約 60 秒</sub>
