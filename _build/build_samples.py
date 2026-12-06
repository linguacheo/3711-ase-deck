"""Build the style-sample decks (Slides/samples/*.html).

Same three slides in five visual styles so the team can compare.
Numbers come from 3711_Model_Final_latest_line.xlsx (12/06 evening; replaced the 12/02 latest.xlsx):
  LEAP by source  = Sales-buildup rows 10-14 (NT$mn) / FX (row 8 ÷ Market share row 7)
  OSAT share      = 3711_同業營收預測.xlsx「市占檢查」(as quoted in Outline.md 5-1)
Run:  python -I _build/build_samples.py   (from the Slides folder)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples"

# ---------------------------------------------------------------- data
YEARS = ["2025", "2026E", "2027E", "2028E"]
FX = [31.147, 31.760, 31.960, 31.960]
NT = {  # NT$mn, Sales-buildup CR:CU (3711_Model_Final_latest_line.xlsx, 12/06 evening)
    "WoS": [27799.1, 82735.7, 194384.7, 232675.0],
    "Test": [12522.7, 30117.5, 60057.5, 71757.4],
    "Full": [3616.2, 23177.3, 57719.8, 125744.0],
    "Other": [6152.6, 5699.1, 5813.1 + 15980, 5929.3 + 15980],  # other AP + CPO
}
SERIES = [("WoS", "oS for TSMC (WoS)", "c1"), ("Test", "Advanced test", "c2"),
          ("Full", "Full-process", "c3"), ("Other", "CPO & other", "c4")]
LEAP = {k: [v / 1000 / fx for v, fx in zip(vals, FX)] for k, vals in NT.items()}
TOTAL = [sum(LEAP[k][i] for k in LEAP) for i in range(4)]
GUIDE = {1: (4.0, "Guidance >4.0"), 2: (8.0, "Guidance ~8.0")}

SHARE = [("ASE", [25.5, 29.2, 34.1, 35.6]), ("Amkor", [13.8, 12.2, 10.8, 10.0]),
         ("JCET", [11.2, 9.5, 8.5, 8.2]), ("TFME", [8.1, 7.8, 7.4, 7.3])]


# ---------------------------------------------------------------- charts
def leap_chart():
    W, H, x0, x1, y0, y1, ymax = 1000, 600, 60, 800, 30, 540, 15
    sy = lambda v: y1 - (y1 - y0) * v / ymax
    bw, gap = 112, (x1 - x0) / 4
    cx = [x0 + gap * (i + .5) for i in range(4)]
    o = [f'<svg viewBox="0 0 {W} {H + 50}" role="img" aria-label="LEAP revenue by source, US$bn, 2025 to 2028E">']
    for v in (0, 5, 10, 15):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 14}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{y1}" y2="{y1}"/>')
    for i, y in enumerate(YEARS):
        o.append(f'<text class="axis" x="{cx[i]:.1f}" y="{y1 + 36}" text-anchor="middle">{y}</text>')
    for i in range(4):
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{i * .18:.2f}">')
        base = 0
        for key, name, cls in SERIES:
            v = LEAP[key][i]
            if v <= 0.001:
                continue
            o.append(f'<rect class="seg {cls}" x="{cx[i] - bw / 2:.1f}" y="{sy(base + v):.1f}" width="{bw}" '
                     f'height="{sy(base) - sy(base + v):.1f}"><title>{YEARS[i]} · {name}: US${v:.2f}bn</title></rect>')
            base += v
        o.append('</g>')
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.5 + i * .18:.2f}" x="{cx[i]:.1f}" '
                 f'y="{sy(TOTAL[i]) - 14:.1f}" text-anchor="middle">{TOTAL[i]:.1f}</text>')
    # direct labels beside the 2028E bar
    base = 0
    for key, name, cls in SERIES:
        v = LEAP[key][3]
        o.append(f'<text class="lab" data-step="1" data-fx="fade" data-delay="1.1" x="{cx[3] + bw / 2 + 16:.1f}" '
                 f'y="{sy(base + v / 2) + 6:.1f}">{name}</text>')
        base += v
    # company guidance
    for i, (g, lab) in GUIDE.items():
        y = sy(g)
        o.append(f'<g data-step="2" data-fx="fade" data-delay="{(i - 1) * .2:.1f}">'
                 f'<line class="guide" x1="{cx[i] - bw / 2 - 14:.1f}" x2="{cx[i] + bw / 2 + 14:.1f}" y1="{y:.1f}" y2="{y:.1f}"/>'
                 f'<text class="guide-lab" x="{cx[i] - bw / 2 - 20:.1f}" y="{y + 6:.1f}" text-anchor="end">{lab}</text></g>')
    gap27 = TOTAL[2] / 8.0 - 1
    o.append(f'<g class="callout" data-step="2" data-fx="pop" data-delay=".6">'
             f'<rect x="{cx[2] - 118:.1f}" y="{sy(TOTAL[2]) - 96:.1f}" width="236" height="40" rx="6"/>'
             f'<text x="{cx[2]:.1f}" y="{sy(TOTAL[2]) - 69:.1f}" text-anchor="middle">+{gap27 * 100:.0f}% vs guidance</text></g>')
    o.append('</svg>')
    legend = ''.join(f'<span><i style="background:var(--{c})"></i>{n}</span>' for _, n, c in SERIES)
    legend += '<span><i class="ln" style="background:var(--text-1)"></i>Company guidance (dashed)</span>'
    return '\n'.join(o), legend


def share_chart():
    W, H, x0, x1, y0, y1, ymax = 1000, 600, 60, 790, 30, 540, 40
    sx = lambda i: x0 + 30 + (x1 - x0 - 60) * i / 3
    sy = lambda v: y1 - (y1 - y0) * v / ymax
    o = [f'<svg viewBox="0 0 {W} {H + 50}" role="img" aria-label="Share of global OSAT market, 2025 to 2028E">']
    for v in (0, 10, 20, 30, 40):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 14}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}%</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{y1}" y2="{y1}"/>')
    for i, y in enumerate(YEARS):
        o.append(f'<text class="axis" x="{sx(i):.1f}" y="{y1 + 36}" text-anchor="middle">{y}</text>')
    # peers first (step 2) so ASE draws on top
    peer_y = {"Amkor": 0, "JCET": 0, "TFME": 0}
    for name, vals in SHARE[1:]:
        d = 'M' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in enumerate(vals))
        o.append(f'<path class="ln-peer" data-step="2" data-fx="draw" d="{d}"><title>{name}</title></path>')
        for i, v in enumerate(vals):
            o.append(f'<circle class="dot-peer" data-step="2" data-fx="fade" data-delay=".9" cx="{sx(i):.1f}" cy="{sy(v):.1f}" r="6">'
                     f'<title>{name} {YEARS[i]}: {v}%</title></circle>')
    # end labels: keep at least 26px apart
    ys, last = [], None
    for name, vals in sorted(SHARE[1:], key=lambda t: -t[1][3]):
        y = sy(vals[3]) + 7
        if last is not None and y - last < 26:
            y = last + 26
        ys.append((name, vals, y)); last = y
    for name, vals, y in ys:
        o.append(f'<text class="end-peer" data-step="2" data-fx="fade" data-delay="1" x="{sx(3) + 18:.1f}" y="{y:.1f}">{name} {vals[3]}%</text>')
    name, vals = SHARE[0]
    d = 'M' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in enumerate(vals))
    o.append(f'<path class="ln-main" data-step="1" data-fx="draw" d="{d}"><title>ASE</title></path>')
    for i, v in enumerate(vals):
        o.append(f'<circle class="dot-main" data-step="1" data-fx="pop" data-delay="{.25 * i + .2:.2f}" cx="{sx(i):.1f}" cy="{sy(v):.1f}" r="10">'
                 f'<title>ASE {YEARS[i]}: {v}%</title></circle>')
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.25 * i + .3:.2f}" x="{sx(i):.1f}" '
                 f'y="{sy(v) - 22:.1f}" text-anchor="middle">{v}%</text>')
    o.append(f'<text class="end-main" data-step="1" data-fx="fade" data-delay="1.1" x="{sx(3) + 18:.1f}" y="{sy(vals[3]) + 9:.1f}">ASE</text>')
    o.append('</svg>')
    legend = ('<span><i class="ln" style="background:var(--c1)"></i>ASE (ATM incl. LEAP)</span>'
              '<span><i class="ln" style="background:var(--muted)"></i>Listed peers</span>')
    return '\n'.join(o), legend


WAFER = None


def wafer_svg():
    o = ['<svg class="dv-art" viewBox="0 0 760 760" aria-hidden="true">',
         '<circle data-step="0" data-fx="draw" cx="380" cy="380" r="360"/>']
    import math
    s = 46
    k = 0
    for gx in range(-8, 8):
        for gy in range(-8, 8):
            x, y = 380 + gx * s, 380 + gy * s
            if all(math.hypot(px - 380, py - 380) < 340 for px in (x, x + s - 6) for py in (y, y + s - 6)):
                hot = ' hot' if (gx + gy * 3) % 7 == 0 else ''
                o.append(f'<rect class="die{hot}" data-step="0" data-fx="fade" data-delay="{.4 + (k % 23) * .03:.2f}" '
                         f'x="{x}" y="{y}" width="{s - 6}" height="{s - 6}"/>')
                k += 1
    o.append('</svg>')
    return '\n'.join(o)


# ---------------------------------------------------------------- slides
def slides():
    leap_svg, leap_leg = leap_chart()
    share_svg, share_leg = share_chart()
    full_cpo = (LEAP["Full"][2] + 0.5) / TOTAL[2]
    return f'''
<section class="slide s-divider" data-title="02 · Duration">
  <div class="dv">
    <div class="dv-num" data-step="0" data-fx="rise">02</div>
    <div>
      <p class="kicker" data-step="0" data-fx="fade">Key point 2 · Duration</p>
      <h1 class="h1" data-step="0" data-fx="rise" data-delay=".15">LEAP growth is durable</h1>
      <p class="lede" data-step="0" data-fx="rise" data-delay=".3">TSMC keeps outsourcing back-end work, and ASE takes most of it through 2028E.</p>
      <div class="stat dv-stat" data-step="1" data-fx="rise">
        <span class="big" data-step="1" data-fx="count" data-to="{TOTAL[3]:.1f}" data-dec="1" data-prefix="US$" data-suffix="bn">US${TOTAL[3]:.1f}bn</span>
        <span class="cap">LEAP revenue in 2028E,<br>{TOTAL[3] / TOTAL[0]:.0f}× the 2025 level</span>
      </div>
    </div>
  </div>
  {wafer_svg()}
  <div class="notes">Our second key point is about duration: can the AI packaging growth last? We think yes, through at least 2028. The short reason is that TSMC is building wafer capacity faster than back-end capacity, so it keeps outsourcing, and ASE wins most of that work. In our model LEAP reaches about 13.4 billion US dollars in 2028, roughly eight times the 2025 level. Next, where that growth comes from.</div>
</section>

<section class="slide s-chart" data-title="4-1 LEAP growth">
  <div class="top"><span class="kicker">Key point 2 · Duration</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">LEAP more than doubles in 2027E, and growth spreads beyond TSMC oS</h2>
  <div class="body">
    <figure class="fig">
      <figcaption class="figcap">LEAP revenue by source, US$bn</figcaption>
      {leap_svg}
      <div class="legend">{leap_leg}</div>
    </figure>
    <aside class="points">
      <div class="pt" data-step="1" data-fx="rise" data-delay=".9"><span class="n">1</span><div><b>US$4.7bn → US$10.5bn in 2027E (+{TOTAL[2] / TOTAL[1] * 100 - 100:.0f}%)</b><p>Driven by TSMC CoWoS volume: 1.16m → 2.09m wafers.</p></div></div>
      <div class="pt" data-step="2" data-fx="rise" data-delay=".9"><span class="n">2</span><div><b>We sit {(TOTAL[2] / 8 - 1) * 100:.0f}% above guidance</b><p>The gap is full-process (US$1.8bn vs. &gt;US$1bn guided) and advanced test.</p></div></div>
      <div class="pt" data-step="3" data-fx="rise"><span class="n">3</span><div><b>Beyond oS: full-process + CPO ≈ {full_cpo * 100:.0f}% of LEAP</b><p>End customers now order directly; LEAP reaches 42% of ATM by 2028E.</p></div></div>
    </aside>
  </div>
  <p class="src">Source: company guidance (3Q26 earnings call); team model (Sales-buildup rows 8–14), converted at ≈NT$32/US$. 2025 is actual.</p>
  <div class="notes">LEAP is the part of ASE that serves AI: advanced packaging and test. The bars are our model; the dashed marks are what management guided. Click one: LEAP goes from 4.7 billion dollars this year to 10.5 billion next year, because TSMC's CoWoS volume almost doubles. Click two: we are about 31 percent above guidance. Most of the gap is full-process, where we follow broker capacity data rather than the company's conservative number, and that is our main downside risk. Click three: growth is no longer only TSMC outsourcing. Full-process and CPO are about a fifth of LEAP in 2027, which means some orders now come from end customers directly.</div>
</section>

<section class="slide s-chart" data-title="5-1 Market share">
  <div class="top"><span class="kicker">Key point 3 · Competition</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">ASE gains 10 pp of global OSAT share by 2028E; Amkor and JCET lose the most</h2>
  <div class="body">
    <figure class="fig">
      <figcaption class="figcap">Share of global OSAT market, %</figcaption>
      {share_svg}
      <div class="legend">{share_leg}</div>
    </figure>
    <aside class="points">
      <div class="stat" data-step="3" data-fx="rise"><span class="big" data-step="3" data-fx="count" data-from="1.8" data-to="3.6" data-dec="1" data-suffix="×">3.6×</span><span class="cap">ASE vs. Amkor<br>revenue, 2028E (1.8× in 2025)</span></div>
      <div class="pt" data-step="1" data-fx="rise" data-delay="1"><span class="n">1</span><div><b>+10.2 pp in three years</b><p>All of it from LEAP (+11.6 pp); mainstream ATM loses 1.4 pp.</p></div></div>
      <div class="pt" data-step="2" data-fx="rise" data-delay="1"><span class="n">2</span><div><b>Amkor −3.8 pp, JCET −3.1 pp</b><p>China's top three fall from 24.3% to 20.7% combined.</p></div></div>
    </aside>
  </div>
  <p class="src">Source: Gartner (outsourced OSAT, 2024); 2025 extrapolated; 2026E+ = ASE ATM + 9 listed top-10 peers + others (team estimates).</p>
  <div class="notes">This is the competition point. The blue line is ASE's share of the global outsourced packaging and test market. It goes from 25.5 percent in 2025 to 35.6 percent in 2028. Click: the grey lines are the next three players; all of them lose share, Amkor and JCET the most. One thing to be precise about: the whole gain comes from LEAP. In mainstream packaging ASE is roughly flat against peers. So ASE's advantage is really how much of TSMC's CoWoS outsourcing it wins, and that is also where the threat comes from, which is the next slide. Click: by 2028 ASE is about 3.6 times Amkor's size.</div>
</section>
'''


# ---------------------------------------------------------------- styles
STYLES = [
    dict(key="A", file="A-sellside-navy.html", name="Sell-side Navy", theme="corporate-clean",
         blurb="機構研究報告風：白底、海軍藍，Inter 字型。冷靜可信，投影最安全。",
         css="""
:root{--c1:#1d4ed8;--c2:#0d9488;--c3:#d97706;--c4:#be5a8a;--muted:#a3acb9;--accent:#0a2540}
.slide .top{border-bottom:4px solid var(--accent)}
.slide .top .kicker{color:var(--accent-2)}
.s-divider{background:linear-gradient(90deg,var(--accent) 0 34%,var(--bg) 34%)}
.s-divider .dv{grid-template-columns:34% 1fr;gap:96px;margin-left:-88px}
.s-divider .dv-num{color:#fff;text-align:center;font-size:300px}
.pt .n{border-radius:4px}
"""),
    dict(key="B", file="B-editorial-paper.html", name="Editorial Paper", theme="editorial-serif",
         blurb="財經雜誌風：米白紙感、深酒紅，Playfair 襯線標題配 Inter 內文。有故事性。",
         css="""
:root{--c1:#8a2a1c;--c2:#c97a4a;--c3:#1f7fa8;--c4:#9a8a1e;--muted:#b9aa98;
  --font-sans:'Inter',sans-serif;--title-size:50px}
.h1,.h2,.action,.dv-num,.stat .big{font-family:'Playfair Display',serif}
.action{font-style:normal!important;font-weight:600}
.slide .top{border-bottom:1px solid var(--text-1)}
.slide .top .kicker{font-family:'Inter';color:var(--accent)}
.pt{border-top:1px solid var(--border-strong);padding-top:16px}
.pt .n{background:none;color:var(--accent);font-family:'Playfair Display';font-style:italic;font-size:40px;width:auto;height:auto}
.stat .big{font-weight:700;color:var(--accent)}
.s-divider .dv-num{font-style:italic;font-weight:400;font-size:300px}
.s-divider .h1{font-size:110px}
"""),
    dict(key="C", file="C-swiss-data.html", name="Swiss Data", theme="swiss-grid",
         blurb="瑞士網格：黑白加一個紅，數字超大、粗線分隔，重點欄放左邊。衝擊力最強。",
         css="""
:root{--c1:#d6001c;--c2:#ee5465;--c3:#7a0010;--c4:#f28a96;--muted:#9a9a9a;--title-size:52px}
.action{font-weight:800;letter-spacing:-.035em}
.body{grid-template-columns:1fr 1.75fr}
.body .points{order:-1}
.slide .top{border-bottom:3px solid #111}
.pt{grid-template-columns:1fr;gap:4px;border-top:2px solid #111;padding-top:12px}
.pt .n{background:none;color:var(--accent);font-size:20px;width:auto;height:auto;justify-content:start}
.pt b{font-size:28px;font-weight:800}
.stat{flex-direction:column;align-items:flex-start;gap:6px}
.stat .big{font-size:150px;color:var(--accent);letter-spacing:-.06em}
.fig svg .seg.c1{fill:#d6001c}.fig svg .seg.c2{fill:#ee5465}.fig svg .seg.c3{fill:#7a0010}.fig svg .seg.c4{fill:#f28a96}
.s-divider .dv-num{font-size:420px;letter-spacing:-.08em}
.s-divider .h1{font-weight:800;font-size:110px;letter-spacing:-.05em}
"""),
    dict(key="D", file="D-silicon-whiteprint.html", name="Silicon Whiteprint", theme="engineering-whiteprint",
         blurb="工程白圖：方格紙底、IBM Plex 等寬標籤、晶圓線稿。產業技術感最強。",
         css="""
:root{--c1:#1e5ac4;--c2:#00918f;--c3:#c42a10;--c4:#b07d0a;--muted:#9aa6bb;
  --font-sans:'IBM Plex Sans',sans-serif;--font-mono:'IBM Plex Mono',monospace;--font-display:'IBM Plex Sans',sans-serif}
.action{font-weight:600}
.slide .top .ticker,.figcap,.src,.legend{font-family:var(--font-mono)}
.fig{border:1px solid var(--border-strong);padding:20px 24px 16px;background:rgba(255,255,255,.88);position:relative}
.fig::before{content:'FIG.';position:absolute;top:-12px;left:16px;background:#fff;padding:0 8px;font:500 13px var(--font-mono);color:var(--accent-2);letter-spacing:.14em}
.pt .n{font-family:var(--font-mono);border-radius:0;background:none;color:var(--accent-2);border:1.5px solid var(--accent-2)}
.stat .big{font-family:var(--font-mono);font-weight:500}
.fig svg .axis{font-family:var(--font-mono)}
.s-divider .dv-art{display:block}
.s-divider .dv-num{font-family:var(--font-mono);font-weight:500;color:var(--accent-2)}
"""),
    dict(key="E", file="E-midnight-keynote.html", name="Midnight Keynote", theme="tokyo-night",
         blurb="深色發表會風：深海軍藍底、青色主線發光，Space Grotesk。螢幕上最亮眼，但投影機可能偏灰。",
         css="""
:root{--bg:#0b1220;--bg-soft:#111a2e;--surface:#121c31;--surface-2:#16223b;
  --text-1:#eef2fb;--text-2:#b3bdd3;--text-3:#7d89a6;--border:rgba(180,200,255,.14);--border-strong:rgba(180,200,255,.3);
  --accent:#1597d1;--accent-2:#38bdf8;--accent-ink:#04121c;
  --c1:#1597d1;--c2:#8b6cf0;--c3:#d48a0e;--c4:#2aa876;--muted:#55627f;
  --font-sans:'Inter',sans-serif;--font-display:'Space Grotesk',sans-serif}
.action,.h1{font-family:'Space Grotesk';font-weight:600}
.fig svg .ln-main{filter:drop-shadow(0 0 10px rgba(21,151,209,.7))}
.points .pt{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:18px 20px}
.pt .n{border-radius:50%}
.s-divider{background:radial-gradient(1200px 700px at 85% 90%,rgba(21,151,209,.28),transparent 60%),var(--bg)}
.s-divider .dv-art{display:block;opacity:.75}
.s-divider .dv-num{background:linear-gradient(160deg,#38bdf8,#8b6cf0);-webkit-background-clip:text;background-clip:text;color:transparent}
"""),
]


def page(st, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>3711 style sample {st["key"]} · {st["name"]}</title>
<link rel="stylesheet" href="../assets/fonts.css">
<link rel="stylesheet" href="../assets/base.css">
<link rel="stylesheet" id="theme-link" href="../assets/themes/{st["theme"]}.css">
<link rel="stylesheet" href="../assets/deck.css">
<style>{st["css"]}</style>
</head>
<body>
<div class="deck">
{body}
</div>
<script src="../assets/vendor/gsap.min.js"></script>
<script src="../assets/steps.js"></script>
<script src="../assets/runtime.js"></script>
</body>
</html>
'''


def index():
    cards = ''.join(f'''
  <a class="card" href="{s["file"]}">
    <iframe src="{s["file"]}?preview=2" loading="lazy" tabindex="-1"></iframe>
    <div class="meta"><b>{s["key"]} · {s["name"]}</b><span>{s["blurb"]}</span></div>
  </a>''' for s in STYLES)
    return f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>3711 簡報風格樣張</title>
<link rel="stylesheet" href="../assets/fonts.css">
<style>
body{{margin:0;padding:48px 56px;font-family:Inter,'Microsoft JhengHei',sans-serif;background:#f3f4f6;color:#111}}
h1{{margin:0 0 6px;font-size:28px}} p.sub{{margin:0 0 32px;color:#555}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:28px}}
.card{{display:block;background:#fff;border-radius:10px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 10px rgba(0,0,0,.08)}}
.card:hover{{box-shadow:0 6px 24px rgba(0,0,0,.16)}}
iframe{{width:1920px;height:1080px;border:0;transform:scale(.3);transform-origin:0 0;pointer-events:none;display:block;margin-bottom:-756px}}
.card{{width:576px}} .meta{{padding:14px 18px 18px;display:flex;flex-direction:column;gap:4px}} .meta span{{color:#555;font-size:14px}}
</style></head><body>
<h1>日月光（3711）期末簡報：風格樣張</h1>
<p class="sub">每個樣張都是同樣三頁（Duration 分隔頁、4-1 LEAP、5-1 市占）。點進去後用 → 逐步播放動畫，按 F 全螢幕、S 開簡報者模式。</p>
<div class="grid">{cards}
</div></body></html>'''


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    body = slides()
    for st in STYLES:
        (OUT / st["file"]).write_text(page(st, body), encoding="utf-8")
    (OUT / "index.html").write_text(index(), encoding="utf-8")
    print("LEAP US$bn", [round(t, 2) for t in TOTAL], {k: [round(x, 2) for x in v] for k, v in LEAP.items()})
    print("wrote", [s["file"] for s in STYLES])
