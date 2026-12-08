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

Our second key point is duration: we expect ASE to keep its new capacity fully loaded through at least 2028. The bear case rests on two concerns: that TSMC insources the back-end or shifts it to Xintec, and that full-process lacks firm orders. We address each in turn.

### 中文

第二個重點是持續性：我們預期日月光的新產能至少到 2028 年都能維持滿載。看空的論點有兩個：一是台積電把後段收回自做或轉給精材，二是全製程缺乏確定訂單。以下逐一說明。

## 4-1 Xintec

### 中文標題

在我們的模型裡，即使精材 2029E 拿下約 19%，日月光片數仍成長到 2029E

### English

First, TSMC. Click one: TSMC's CoWoS back-end volume, split between ASE and TSMC's in-house capacity. Click two: the only new entrant is Xintec, a TSMC affiliate. We assume it takes 7 percent of volume in 2028 and 19 percent in 2029, which lowers ASE's share from 79 to 67 percent. Click three: however, the pool expands with TSMC's capacity, so ASE's wafer volume still grows about 20 percent in 2028 and 6 percent in 2029. ASE cedes share, not volume, and volume is what drives utilisation.

### 中文

先看台積電。（點一下）這是台積電 CoWoS 的後段量，由日月光和台積電自有產能分攤。（點兩下）唯一的新進者是台積電轉投資的精材。我們假設它 2028 年取得 7% 的量、2029 年取得 19%，日月光的占比因此從 79% 降至 67%。（點三下）不過總量隨台積電產能擴大，日月光的片數 2028 年仍成長約 20%、2029 年約 6%。日月光讓出的是占比，不是片數；決定稼動率的是片數。

## 4-2 Full-process customers

### 中文標題

2027E 全製程片數約三分之二來自伺服器 CPU

### English

The second concern is whether full-process demand is real. Click one: we estimate that two server CPU programmes, AMD's Venice and NVIDIA's Vera, account for roughly two thirds of 2027 full-process wafers. Click two: Broadcom, AWS and Marvell make up the balance. This mix is based on broker research rather than confirmed orders, but all of these programmes ramp through 2027 and 2028. Full-process extends ASE's customer base beyond TSMC, which diversifies demand and could lengthen the cycle. It is also the segment most exposed to competition, which brings us to our third point.

### 中文

第二個疑慮是全製程的需求是否真實。（點一下）我們估計 AMD Venice 和 NVIDIA Vera 兩個伺服器 CPU 專案，約占 2027 年全製程片數的三分之二。（點兩下）其餘來自 Broadcom、AWS 和 Marvell。這個組合依據券商研究，並非已確認的訂單，但這些專案都在 2027 到 2028 年放量。全製程把客戶延伸到台積電以外，分散需求來源，也可能拉長這一輪週期。它同時是最容易受到競爭影響的業務，也就是我們的第三個重點。

## 05 · Key point 3 · Competition

### 中文標題

日月光正在拉開與同業的距離

### English

Our third key point is competition: can peers shorten that duration? We address three questions: how large ASE's lead is, which peers are credible competitors, and when that competition could materialise.

### 中文

第三個重點是競爭：同業能否縮短這段持續期？我們看三個問題：日月光領先多少、哪些同業具備實際競爭力，以及競爭何時可能浮現。

## 5-1 Market share

### 中文標題

到 2025 年持平在約 25%，2028E 日月光的全球 OSAT 市占增加 11 個百分點

### English

Slide 3-7 showed ASE's margin lead; this slide shows its scale lead. In our view, ASE's edge is capacity and qualification lock-in, not proprietary technology. Click one: global outsourced packaging and test market share by company. Click two: ASE's share was stable at around 25 percent through 2025; we forecast 36 percent by 2028 as LEAP ramps. Click three: Amkor, the number two, declines from 16 to 10 percent. LEAP contributes about 12 points of the gain, while mainstream revenue still grows about 75 percent by 2028. ASE is extending its lead in the fastest-growing segment, advanced packaging.

### 中文

3-7 頁看的是日月光的毛利領先，這頁看規模領先。我們認為日月光的優勢在產能和認證綁定，不是獨家技術。（點一下）全球委外封測市場的各公司市占。（點兩下）日月光的市占到 2025 年持平在約 25%；隨 LEAP 放量，我們預估 2028 年升至 36%。（點三下）第二大的 Amkor 從 16% 降至 10%。增量中約 12 個百分點來自 LEAP，主流封測營收到 2028 年也仍成長約 75%。日月光正在成長最快的先進封裝擴大領先。

## 5-2 Peer screen

### 中文標題

前六大封測廠中，Amkor 看來是日月光 AI 業務唯一的正面對手

### English

Which peers could credibly take ASE's AI business? We screen the six largest OSATs by revenue. Click one: Huatian generates about two thirds of its revenue in China; it is primarily a domestic play. Click two: JCET has 2.5D in volume production, but its growth comes from Chinese AI customers and it discloses no TSMC relationship, so the customer bases do not overlap. Click three: TFME is AMD's main packager, but its disclosed work is large-substrate CPU packaging, not 2.5D; at AMD we see a division of labour with ASE rather than direct competition. Click four: Powertech overlaps partially, but memory is still about half of its revenue, and its AI strategy is panel-level fan-out, a different format that targets volume only from 2027. Click five: that leaves Amkor, a member of TSMC's packaging alliance, with 2.5D programmes at eleven customers and a US plant due in 2028. Amkor is the competitor we track on the next slide.

### 中文

哪些同業有能力拿走日月光的 AI 業務？我們篩選營收前六大的封測廠。（點一下）華天約三分之二的營收在中國，主要是內需市場。（點兩下）長電有 2.5D 量產，但成長來自中國本土 AI 客戶，也未揭露與台積電的合作，客戶群不重疊。（點三下）通富是 AMD 最主要的封測廠，但揭露的是 CPU 大尺寸載板封裝，不是 2.5D；在 AMD，我們看到的是和日月光分工，而不是直接競爭。（點四下）力成部分重疊，但記憶體仍約占一半營收，AI 布局押在面板級扇出型封裝，屬於不同的技術路線，2027 年才以量產為目標。（點五下）剩下的是 Amkor：台積電先進封裝聯盟成員，2.5D 有 11 家客戶，美國廠預計 2028 年投產。下一頁追蹤的就是 Amkor。

## 5-3 Threats

### 中文標題

精材已在我們的數字裡；Amkor 才是全製程預估真正的考驗

### English

When could the remaining threats materialise? Click one: Xintec is already reflected in our estimates. Click two: Amkor, which one broker expects to match ASE's CoWoS-class capacity by end-2028. This is the larger risk: it is not in our numbers, and it targets full-process, where our forecast sits furthest above guidance. Click three: longer term, TSMC-led 3D stacking such as SoIC keeps more of the integration inside the fab; however, SoIC still sits on top of CoWoS today, so we view this as a post-2030 issue. Click four: the main risk outside competition is a slowdown in data-centre capex. Our base case already cuts 2028 full-process by 5 percent; a further 10 percent decline in ASE's TSMC volume would lower our target price to about NT$632, just below our 10 percent buy threshold. Hyperscaler capex is therefore a key indicator we monitor. Net, Amkor is the principal competitive risk through 2028.

### 中文

剩下的威脅何時可能浮現？（點一下）精材已反映在我們的預估中。（點兩下）Amkor：一家券商預期它在 2028 年底的類 CoWoS 產能將追上日月光。這是較大的風險：它不在我們的數字裡，而且衝擊的是全製程，也就是我們的預估高出指引最多的部分。（點三下）長期而言，台積電主導的 SoIC 等 3D 堆疊，會把更多整合步驟留在晶圓廠內；不過目前 SoIC 仍要搭配 CoWoS，因此我們視為 2030 年以後的議題。（點四下）競爭以外的主要風險是資料中心資本支出放緩。我們的基準情境已把 2028 年全製程下修 5%；若日月光承接的台積電量再少 10%，目標價會降至約 632 元，略低於 10% 的買進門檻。因此雲端大廠的資本支出是我們追蹤的關鍵指標。整體而言，2028 年前最主要的競爭風險是 Amkor。
