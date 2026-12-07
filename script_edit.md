# script_edit：可以直接編輯的講稿

<!--
這份檔案可以直接改。改完在 Slides 資料夾執行：python -I _build/build_deck.py
投影片的講者備註（簡報者模式按 S 看得到）和 script.md 會一起更新。

規則：
- 一頁一段，開頭是「## 」加上投影片的 data-title，要和 script.md 裡「第 N 頁 · 」後面那串一字不差。
- 每段底下寫「### 中文標題」（投影片標題的中文，只出現在 script.md）、「### English」和「### 中文」。換行會合併成一段，不用擔心排版。
- 這裡有寫的頁面，以這份為準；沒寫的頁面，照舊用 build 程式裡的講稿。
- 「Click one / two …」和「（點一下）（點兩下）…」的次數要等於該頁的動畫步驟數；對不上時，重建會印出提醒。
- 只改自己負責的段落。要把自己的段落搬進來，照同樣格式加一段即可。
這段說明是註解，不會出現在講稿裡。
-->

## 04 · Key point 2 · Duration

### 中文標題

台積電很可能繼續外包；全製程可能讓這段期間更長

### English

Our second key point is duration: can ASE keep its new capacity full? Our base case is yes, at least through 2028. The bear case rests on two concerns: that TSMC brings the work back in-house or shifts it to Xintec, and that full-process is a narrative without orders behind it. On the first, TSMC has flagged tight back-end capacity on three earnings calls and is expanding its work with OSAT partners, and any new supplier faces a qualification cycle measured in quarters.

### 中文

我們的第二個重點是持續性：日月光能不能讓新產能維持滿載？我們的基準情境是可以，至少到 2028 年。看空的論點主要有兩個：一是台積電把後段收回自做，或轉給精材；二是全製程只有題材，沒有訂單支撐。就第一點而言，台積電在三次法說會都提到後段產能吃緊，並擴大與封測夥伴的合作；新供應商的認證也要以季計算。

## 4-1 Xintec

### 中文標題

在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

### English

Start with TSMC. Click one: this is TSMC's CoWoS back-end, split between ASE and TSMC's in-house capacity. Click two: the only new entrant is Xintec, a TSMC affiliate. We model it at 7 percent of volume in 2028 and 19 percent in 2029, which takes ASE's share from 79 percent to 67. Click three: but the pool keeps growing with TSMC's capacity, so ASE's wafer volume still rises, by about 20 percent in 2028 and 6 percent in 2029. ASE gives up share, not volume, and it is volume that fills the capacity.

### 中文

先看台積電。（點一下）這是台積電 CoWoS 的後段，由日月光和台積電自有產能分攤。（點兩下）唯一的新進者是台積電轉投資的精材。我們假設它 2028 年占 7%、2029 年占 19%，日月光的占比因此從 79% 降到 67%。（點三下）但總量隨台積電產能持續擴大，日月光的片數仍在成長：2028 年約 20%，2029 年約 6%。日月光讓出的是占比，不是片數；而填滿產能靠的是片數。

## 4-2 Full-process customers

### 中文標題

2027E 全製程片數約三分之二來自伺服器 CPU

### English

The second concern is whether full-process demand is real. Click one: by our estimates, two server CPU programs, AMD's Venice and NVIDIA's Vera, account for roughly two thirds of 2027 full-process wafers. Click two: the balance comes from Broadcom, AWS and Marvell. This split is based on broker research, not confirmed orders, but these programs ramp through 2027 and 2028. Full-process brings in customers beyond TSMC, which diversifies demand and could extend the cycle. It is also where we are most exposed to competition.

### 中文

第二個疑慮是全製程的需求是否真實。（點一下）依我們的估計，AMD Venice 和 NVIDIA Vera 兩個伺服器 CPU 專案，約占 2027 年全製程片數的三分之二。（點兩下）其餘來自 Broadcom、AWS 和 Marvell。這個拆分依據券商研究，並非已確認的訂單，但這些專案都在 2027 到 2028 年放量。全製程把客戶延伸到台積電以外，分散了需求來源，也可能拉長這一輪週期。同時，這也是我們最容易受到競爭影響的地方。

## 05 · Key point 3 · Competition

### 中文標題

日月光正在拉開與同業的距離

### English

Our third key point is competition: can peers shorten that duration? We look at how far ASE is ahead, which peers could realistically compete, and when that competition could bite.

### 中文

第三個重點是競爭：同業能不能縮短這段持續期？我們先看日月光領先多少，再看哪些同業真的能競爭，以及競爭什麼時候可能浮現。

## 5-1 Market share

### 中文標題

到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

### English

Slide 3-7 showed ASE's margin lead; this is its scale lead. Click one: global outsourced packaging and test, by company. Click two: ASE's share held at around 25 percent through 2025 and rises to 36 percent by 2028 as LEAP ramps. Click three: Amkor, the number two, falls from 16 to 10 percent, so ASE goes from 1.5 times Amkor's size to 3.7 times. The gain is driven by LEAP, about 12 points, and mainstream revenue still grows about 75 percent by 2028. ASE is widening its lead where the industry is growing fastest: advanced packaging.

### 中文

（點一下）全球委外封測市場，依公司拆分。（點兩下）日月光的市占到 2025 年大致維持在 25% 左右，隨 LEAP 放量，2028 年升至 36%。（點三下）第二大的 Amkor 從 16% 降到 10%，日月光的規模因此從 Amkor 的 1.5 倍擴大到 3.7 倍。增量主要來自 LEAP，約 12 個百分點；主流封裝營收到 2028 年也仍成長約 75%。日月光正是在產業成長最快的先進封裝拉開差距。

## 5-2 Peer screen

### 中文標題

前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

### English

So who could realistically take ASE's AI work? These are the six largest OSATs by revenue, and we screen them one at a time. Click one: Huatian sells about two thirds of its output in China, so it is largely a domestic play. Click two: JCET has 2.5D in production, but its growth is coming from Chinese AI customers and it discloses no link to TSMC, so the customer base is different. Click three: TFME is AMD's main packager, but what it discloses is large CPU substrate packaging, not 2.5D; at AMD it looks more like a division of labour with ASE than a contest for the same orders. Click four: Powertech overlaps in part, but memory is still about half its sales, and its AI bet is panel-level fan-out, a different format that only targets volume from 2027. Click five: that leaves Amkor, a member of TSMC's packaging alliance, with 2.5D work for eleven customers and a US plant coming in 2028. This is the competitor we track on the next slide.

### 中文

那麼，誰真的有能力拿走日月光的 AI 訂單？這是營收前六大的封測廠，我們逐一篩選。（點一下）華天約三分之二的營收在中國，主要是內需市場。（點兩下）長電有 2.5D 量產，但成長來自中國本土 AI 客戶，年報也沒有提到台積電，客戶群不同。（點三下）通富是 AMD 最主要的封測廠，但揭露的是 CPU 的大尺寸載板封裝，不是 2.5D；在 AMD 比較像是和日月光分工，而不是搶同一張訂單。（點四下）力成有部分重疊，但記憶體仍約占一半營收，AI 押的是面板級扇出型封裝，屬於不同的技術路線，2027 年才以量產為目標。（點五下）剩下的是 Amkor：台積電先進封裝聯盟成員、2.5D 有 11 家客戶，美國廠 2028 年投產。這是我們下一頁要追蹤的對手。

## 5-3 Threats

### 中文標題

精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

### English

So when could the remaining threats materialise? Click one: Xintec, already reflected in our estimates. Click two: Amkor, which one broker expects to match ASE's CoWoS-class capacity by the end of 2028. This is the bigger risk: it is not in our numbers, and it targets full-process, where we sit furthest above guidance. Click three: longer term, TSMC-led 3D stacking such as SoIC keeps more of the integration inside the fab; but today SoIC still sits on top of CoWoS, so this is a post-2030 question. Click four: one risk that is not about competition is a slowdown in data-centre spending. Our base case already trims 2028 full-process by 5 percent; if ASE's TSMC volume also fell 10 percent, the target would drop to about 632, just below our 10 percent buy threshold, so we will keep a close eye on hyperscaler capex. Net, on competition, Amkor is the key risk to monitor through 2028.

### 中文

那剩下的威脅什麼時候可能浮現？（點一下）精材，已反映在我們的預估中。（點兩下）Amkor，一家券商預期它在 2028 年底的類 CoWoS 產能將追上日月光。這是較大的風險：它不在我們的數字裡，而且直接衝擊全製程，也就是我們高出指引最多的部分。（點三下）較長期來看，台積電主導的 SoIC 等 3D 堆疊技術，會把更多整合步驟留在晶圓廠內完成；不過目前 SoIC 仍要搭配 CoWoS 使用，所以這是 2030 年以後的議題。（點四下）另一個風險和競爭無關，是資料中心支出放緩。我們的基準情境已經把 2028 年全製程下修 5%；如果日月光承接的台積電量再少 10%，目標價會降到約 632 元，略低於 10% 的買進門檻，所以我們會密切留意雲端大廠的資本支出。整體而言，就競爭來說，2028 年前最需要追蹤的是 Amkor。
