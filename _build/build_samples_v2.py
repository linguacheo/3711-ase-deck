"""Round-2 style samples: one full-width chart per slide, no bullet column.

The takeaways live in the action title, in-chart annotations (built step by step)
and the speaker notes. Data and the wafer art are reused from build_samples.py.
Run:  python -I _build/build_samples_v2.py   (from the Slides folder)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_samples import (YEARS, LEAP, TOTAL, SERIES, GUIDE, SHARE, STYLES as V1,  # noqa: E402
                           wafer_svg, page)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples"


def leap_chart():
    W, H, x0, x1, y0, y1, ymax = 1600, 560, 70, 1330, 40, 500, 15
    sy = lambda v: y1 - (y1 - y0) * v / ymax
    bw, gap = 170, (x1 - x0) / 4
    cx = [x0 + gap * (i + .5) for i in range(4)]
    o = [f'<svg viewBox="0 0 {W} {H + 40}" role="img" aria-label="LEAP revenue by source, US$bn, 2025 to 2028E">',
         '<defs><marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0,0 L10,5 L0,10 z" class="arrowhead"/></marker></defs>']
    for v in (0, 5, 10, 15):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 16}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{y1}" y2="{y1}"/>')
    for i, y in enumerate(YEARS):
        o.append(f'<text class="axis" x="{cx[i]:.1f}" y="{y1 + 38}" text-anchor="middle">{y}</text>')
    for i in range(4):
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{i * .18:.2f}">')
        base = 0
        for key, name, cls in SERIES:
            v = LEAP[key][i]
            if v > 0.001:
                o.append(f'<rect class="seg {cls}" x="{cx[i] - bw / 2:.1f}" y="{sy(base + v):.1f}" width="{bw}" '
                         f'height="{sy(base) - sy(base + v):.1f}"><title>{YEARS[i]} · {name}: US${v:.2f}bn</title></rect>')
            base += v
        o.append('</g>')
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.5 + i * .18:.2f}" x="{cx[i]:.1f}" '
                 f'y="{sy(TOTAL[i]) - 16:.1f}" text-anchor="middle">{TOTAL[i]:.1f}</text>')
    base = 0
    for key, name, cls in SERIES:
        v = LEAP[key][3]
        o.append(f'<text class="lab" data-step="1" data-fx="fade" data-delay="1.1" x="{cx[3] + bw / 2 + 18:.1f}" '
                 f'y="{sy(base + v / 2) + 7:.1f}">{name}</text>')
        base += v
    for i, (g, lab) in GUIDE.items():
        y = sy(g)
        o.append(f'<g data-step="2" data-fx="fade" data-delay="{(i - 1) * .2:.1f}">'
                 f'<line class="guide" x1="{cx[i] - bw / 2 - 16:.1f}" x2="{cx[i] + bw / 2 + 16:.1f}" y1="{y:.1f}" y2="{y:.1f}"/>'
                 f'<text class="guide-lab" x="{cx[i] - bw / 2 - 24:.1f}" y="{y + 6:.1f}" text-anchor="end">{lab}</text></g>')
    o.append(f'<g class="callout" data-step="2" data-fx="pop" data-delay=".6">'
             f'<rect x="{cx[2] - 125:.1f}" y="{sy(TOTAL[2]) - 104:.1f}" width="250" height="44" rx="6"/>'
             f'<text x="{cx[2]:.1f}" y="{sy(TOTAL[2]) - 75:.1f}" text-anchor="middle">+{(TOTAL[2] / 8 - 1) * 100:.0f}% vs guidance</text></g>')
    # YoY growth chips between the bars, near the baseline (step 3)
    for a_ in range(3):
        xa, xb = cx[a_] + bw / 2 + 14, cx[a_ + 1] - bw / 2 - 14
        y = y1 - 34
        g = TOTAL[a_ + 1] / TOTAL[a_] - 1
        big = a_ == 1
        o.append(f'<line class="anno-line" data-step="3" data-fx="draw" data-delay="{a_ * .15:.2f}" marker-end="url(#arw)" '
                 f'x1="{xa:.1f}" x2="{xb:.1f}" y1="{y}" y2="{y}"/>')
        o.append(f'<text class="{"anno-big" if big else "anno"}" data-step="3" data-fx="pop" data-delay="{.3 + a_ * .15:.2f}" '
                 f'x="{(xa + xb) / 2:.1f}" y="{y - 16}" text-anchor="middle">+{g * 100:.0f}%</text>')
    o.append(f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay=".8" x="{(cx[0] + cx[1]) / 2:.1f}" y="{y1 - 6}" text-anchor="middle">YoY</text>')
    o.append('</svg>')
    legend = ''.join(f'<span><i style="background:var(--{c})"></i>{n}</span>' for _, n, c in SERIES)
    legend += '<span><i class="ln dash"></i>Company guidance</span>'
    return '\n'.join(o), legend


def share_chart():
    W, H, x0, x1, y0, y1, ymax = 1600, 560, 70, 1280, 40, 500, 40
    sx = lambda i: x0 + 60 + (x1 - x0 - 120) * i / 3
    sy = lambda v: y1 - (y1 - y0) * v / ymax
    o = [f'<svg viewBox="0 0 {W} {H + 40}" role="img" aria-label="Share of global OSAT market, 2025 to 2028E">']
    for v in (0, 10, 20, 30, 40):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 16}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}%</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{y1}" y2="{y1}"/>')
    for i, y in enumerate(YEARS):
        o.append(f'<text class="axis" x="{sx(i):.1f}" y="{y1 + 38}" text-anchor="middle">{y}</text>')
    for name, vals in SHARE[1:]:
        d = 'M' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in enumerate(vals))
        o.append(f'<path class="ln-peer" data-step="2" data-fx="draw" d="{d}"><title>{name}</title></path>')
        for i, v in enumerate(vals):
            o.append(f'<circle class="dot-peer" data-step="2" data-fx="fade" data-delay=".9" cx="{sx(i):.1f}" cy="{sy(v):.1f}" r="7">'
                     f'<title>{name} {YEARS[i]}: {v}%</title></circle>')
    last = None
    for name, vals in sorted(SHARE[1:], key=lambda t: -t[1][3]):
        y = sy(vals[3]) + 7
        if last is not None and y - last < 28:
            y = last + 28
        last = y
        o.append(f'<text class="end-peer" data-step="2" data-fx="fade" data-delay="1" x="{sx(3) + 22:.1f}" y="{y:.1f}">{name} {vals[3]}%</text>')
    name, vals = SHARE[0]
    d = 'M' + ' L'.join(f'{sx(i):.1f},{sy(v):.1f}' for i, v in enumerate(vals))
    o.append(f'<path class="ln-main" data-step="1" data-fx="draw" d="{d}"><title>ASE</title></path>')
    for i, v in enumerate(vals):
        o.append(f'<circle class="dot-main" data-step="1" data-fx="pop" data-delay="{.25 * i + .2:.2f}" cx="{sx(i):.1f}" cy="{sy(v):.1f}" r="11">'
                 f'<title>ASE {YEARS[i]}: {v}%</title></circle>')
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.25 * i + .3:.2f}" x="{sx(i):.1f}" '
                 f'y="{sy(v) - 24:.1f}" text-anchor="middle">{v}%</text>')
    o.append(f'<text class="end-main" data-step="1" data-fx="fade" data-delay="1.1" x="{sx(3) + 22:.1f}" y="{sy(vals[3]) + 9:.1f}">ASE</text>')
    # ASE ÷ Amkor brackets (step 3)
    amk = SHARE[1][1]
    for i, side, big in ((0, 1, False), (3, -1, True)):
        bx = sx(i) + side * 46
        ya, yb = sy(vals[i]) + 16, sy(amk[i]) - 12
        r = vals[i] / amk[i]
        o.append(f'<path class="anno-line" data-step="3" data-fx="draw" '
                 f'd="M{bx - side * 10:.1f},{ya:.1f} H{bx:.1f} V{yb:.1f} H{bx - side * 10:.1f}"/>')
        tx = bx + side * 16
        anchor = 'start' if side > 0 else 'end'
        o.append(f'<g data-step="3" data-fx="pop" data-delay=".6">'
                 f'<text class="{"anno-big" if big else "anno"}" x="{tx:.1f}" y="{(ya + yb) / 2 + 4:.1f}" text-anchor="{anchor}">{r:.1f}×</text>'
                 f'<text class="anno-sub" x="{tx:.1f}" y="{(ya + yb) / 2 + 34:.1f}" text-anchor="{anchor}">ASE ÷ Amkor</text></g>')
    o.append('</svg>')
    legend = ('<span><i class="ln" style="background:var(--c1)"></i>ASE (ATM incl. LEAP)</span>'
              '<span><i class="ln" style="background:var(--muted)"></i>Listed peers</span>')
    return '\n'.join(o), legend


def slides():
    leap_svg, leap_leg = leap_chart()
    share_svg, share_leg = share_chart()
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
  <div class="notes">Our second key point is duration: can the AI packaging growth last? We think yes, through at least 2028. TSMC is adding wafer capacity faster than back-end capacity, so it keeps outsourcing, and ASE wins most of that work. In our model LEAP reaches about 13.4 billion US dollars in 2028, roughly eight times 2025.</div>
</section>

<section class="slide s-chart s-full" data-title="4-1 LEAP growth">
  <div class="top"><span class="kicker">Key point 2 · Duration</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">LEAP more than doubles in 2027E, 31% above company guidance</h2>
  <figure class="fig">
    <div class="figrow"><figcaption class="figcap">LEAP revenue by source, US$bn</figcaption><div class="legend">{leap_leg}</div></div>
    {leap_svg}
  </figure>
  <p class="src">Source: company guidance (3Q26 earnings call); team model (Sales-buildup rows 8–14), converted at ≈NT$32/US$. 2025 is actual.</p>
  <div class="notes">LEAP is ASE's AI business: advanced packaging and test. The bars are our model. Click one: LEAP grows from 4.7 billion dollars this year to 10.5 billion next year. Click two: the dashed marks are management guidance; we are about 31 percent above it, mostly because of full-process, which we size from broker capacity data. That is our main downside risk. Click three: growth is about 190 percent this year, 124 percent in 2027, then slows to 28 percent in 2028. Note the colours: oS for TSMC is still the base, but full-process and CPO grow fastest, so some orders now come from end customers directly.</div>
</section>

<section class="slide s-chart s-full" data-title="5-1 Market share">
  <div class="top"><span class="kicker">Key point 3 · Competition</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">ASE gains 10 pp of global OSAT share by 2028E; Amkor and JCET lose the most</h2>
  <figure class="fig">
    <div class="figrow"><figcaption class="figcap">Share of global OSAT market, %</figcaption><div class="legend">{share_leg}</div></div>
    {share_svg}
  </figure>
  <p class="src">Source: Gartner (outsourced OSAT, 2024); 2025 extrapolated; 2026E+ = ASE ATM + 9 listed top-10 peers + others (team estimates).</p>
  <div class="notes">This is competition. Click one: ASE's share of the global outsourced packaging and test market goes from 25.5 percent to 35.6 percent. Click two: the next three players all lose share, Amkor and JCET the most. Click three: ASE goes from 1.8 times Amkor's size to 3.6 times. Be precise here: the whole gain comes from LEAP; in mainstream packaging ASE is flat against peers. So ASE's edge is how much of TSMC's CoWoS outsourcing it wins, which is also where the threat comes from.</div>
</section>
'''


A_CSS = V1[0]["css"]
E_CSS = V1[4]["css"]
STYLES = [
    dict(key="A2", file="v2-A-sellside-navy.html", name="Sell-side Navy", theme="corporate-clean",
         blurb="A 改成整頁一張圖：白底、海軍藍、分隔頁左側深藍色塊。", css=A_CSS),
    dict(key="E2", file="v2-E-midnight-keynote.html", name="Midnight Keynote", theme="tokyo-night",
         blurb="E 改成整頁一張圖：深海軍藍底、青色主線發光、Space Grotesk 標題。", css=E_CSS),
    dict(key="F", file="v2-F-navy-band.html", name="Navy Band", theme="corporate-clean",
         blurb="A 和 E 的混合：標題放在深藍色帶裡，圖表留在白底上，投影安全又有份量。",
         css=A_CSS + """
.s-chart .top,.s-chart .action{position:relative;z-index:1;color:#fff;border:0}
.s-chart::before{content:'';position:absolute;left:0;right:0;top:0;height:268px;background:linear-gradient(120deg,#0a2540 60%,#12355c)}
.s-chart .top{border-bottom:1px solid rgba(255,255,255,.2)}
.s-chart .top .kicker{color:#7cc4ff}.s-chart .top .ticker{color:rgba(255,255,255,.6)}
.s-chart .action{color:#fff;margin-bottom:64px}
.s-divider{background:#0a2540}
.s-divider .dv{grid-template-columns:auto 1fr;margin-left:0}
.s-divider .dv-num{color:#7cc4ff;font-size:260px;text-align:left}
.s-divider .h1,.s-divider .big{color:#fff}.s-divider .lede,.s-divider .cap{color:rgba(255,255,255,.72)}
.s-divider .kicker{color:#7cc4ff}
.s-divider .dv-art{display:block;opacity:.5}
.s-divider .dv-art circle{stroke:rgba(255,255,255,.25)}
.s-divider .dv-art .die{fill:rgba(124,196,255,.08);stroke:rgba(124,196,255,.25)}
.s-divider .dv-art .die.hot{fill:rgba(124,196,255,.45)}
"""),
    dict(key="G", file="v2-G-graphite-amber.html", name="Graphite & Amber", theme="tokyo-night",
         blurb="深色但不偏藍：石墨灰底、琥珀色主角，比 E 沉穩，像交易終端機。",
         css="""
:root{--bg:#16181d;--bg-soft:#1c1f26;--surface:#1f232b;--surface-2:#252a33;
  --text-1:#f2f0ea;--text-2:#bdb8ad;--text-3:#8a857b;--border:rgba(255,240,210,.12);--border-strong:rgba(255,240,210,.28);
  --accent:#e0a020;--accent-2:#e0a020;--accent-ink:#16181d;
  --c1:#c9870c;--c2:#1597d1;--c3:#2aa876;--c4:#a35fe0;--muted:#5d6270;
  --font-sans:'Inter',sans-serif;--font-display:'Inter',sans-serif}
.action,.h1{font-weight:700;letter-spacing:-.03em}
.slide .top{border-bottom:1px solid var(--border-strong)}
.fig svg .ln-main{stroke:#e0a020}.fig svg .dot-main{fill:#e0a020}
.fig svg .anno-big{fill:#e0a020}
.s-divider .dv-num{color:#e0a020;font-weight:300;font-size:300px}
.s-divider .dv-art{display:block;opacity:.6}
.s-divider .dv-art .die{fill:rgba(224,160,32,.05);stroke:rgba(224,160,32,.2)}
.s-divider .dv-art .die.hot{fill:rgba(224,160,32,.45)}
"""),
    dict(key="H", file="v2-H-ice-slate.html", name="Ice Slate", theme="corporate-clean",
         blurb="淺灰藍底、圖表放在白色卡片上、青綠色主角。比 A 柔和，像顧問公司的報告。",
         css="""
:root{--bg:#eef2f6;--surface:#ffffff;--text-1:#0f2433;--text-2:#46606f;--text-3:#7f95a3;
  --accent:#0f766e;--accent-2:#0f766e;--accent-ink:#ffffff;
  --c1:#0d9488;--c2:#1d4ed8;--c3:#d97706;--c4:#be5a8a;--muted:#a7b4bf}
.slide .top{border-bottom:0;margin-bottom:6px}
.action{font-weight:700;color:var(--text-1)}
.s-full .fig{background:#fff;border-radius:14px;padding:22px 30px 12px;box-shadow:0 1px 2px rgba(15,36,51,.06),0 8px 28px rgba(15,36,51,.07)}
.src{border-top:0}
.s-divider .dv-num{color:var(--accent);font-weight:200;font-size:300px}
.s-divider .dv-art{display:block;opacity:.8}
"""),
    dict(key="I", file="v2-I-daylight-keynote.html", name="Daylight Keynote", theme="corporate-clean",
         blurb="E 的字型與漸層搬到白底：Space Grotesk、天藍主角、漸層數字。有發表會感但投影安全。",
         css="""
:root{--bg:#ffffff;--text-1:#0b1220;--text-2:#475569;--text-3:#94a3b8;
  --accent:#0284c7;--accent-2:#0284c7;--accent-ink:#ffffff;
  --c1:#0284c7;--c2:#d97706;--c3:#9d4edd;--c4:#0f9d76;--muted:#b6c0cc;
  --font-sans:'Inter',sans-serif;--font-display:'Space Grotesk',sans-serif}
.action,.h1{font-family:'Space Grotesk';font-weight:600;letter-spacing:-.02em}
.slide .top{border-bottom:0}
.slide .top .kicker{background:linear-gradient(90deg,#0284c7,#7c3aed);-webkit-background-clip:text;background-clip:text;color:transparent}
.fig svg .anno-big{fill:#0284c7}
.s-divider{background:radial-gradient(900px 600px at 90% 100%,rgba(2,132,199,.12),transparent 60%),#fff}
.s-divider .dv-num{background:linear-gradient(160deg,#0284c7,#7c3aed);-webkit-background-clip:text;background-clip:text;color:transparent}
.s-divider .dv-art{display:block;opacity:.8}
"""),
]


def index():
    def cards(sts, page_no):
        return ''.join(f'''
  <a class="card" href="{s["file"]}">
    <iframe src="{s["file"]}?preview={page_no}" loading="lazy" tabindex="-1"></iframe>
    <div class="meta"><b>{s["key"]} · {s["name"]}</b><span>{s["blurb"]}</span></div>
  </a>''' for s in sts)
    return f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>3711 簡報風格樣張</title>
<link rel="stylesheet" href="../assets/fonts.css">
<style>
body{{margin:0;padding:48px 56px;font-family:Inter,'Microsoft JhengHei',sans-serif;background:#f3f4f6;color:#111}}
h1{{margin:0 0 6px;font-size:28px}} h2{{margin:48px 0 6px;font-size:22px}} p.sub{{margin:0 0 24px;color:#555}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,576px);gap:28px}}
.card{{display:block;width:576px;background:#fff;border-radius:10px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 10px rgba(0,0,0,.08)}}
.card:hover{{box-shadow:0 6px 24px rgba(0,0,0,.16)}}
iframe{{width:1920px;height:1080px;border:0;transform:scale(.3);transform-origin:0 0;pointer-events:none;display:block;margin-bottom:-756px}}
.meta{{padding:14px 18px 18px;display:flex;flex-direction:column;gap:4px}} .meta span{{color:#555;font-size:14px}}
</style></head><body>
<h1>日月光（3711）期末簡報：風格樣張</h1>
<p class="sub">點進去後用 → 逐步播放動畫，F 全螢幕，S 簡報者模式。每個樣張三頁：Duration 分隔頁、4-1 LEAP、5-1 市占。</p>
<h2>第二輪（12/03）：一頁一張圖、沒有列點</h2>
<p class="sub">縮圖是 4-1；下一排同樣的風格顯示 5-1。</p>
<div class="grid">{cards(STYLES, 2)}</div>
<div class="grid" style="margin-top:28px">{cards(STYLES, 3)}</div>
<h2>第一輪：圖＋右側列點</h2>
<div class="grid">{cards(V1, 2)}</div>
</body></html>'''


if __name__ == "__main__":
    body = slides()
    for st in STYLES:
        (OUT / st["file"]).write_text(page(st, body), encoding="utf-8")
    (OUT / "index.html").write_text(index(), encoding="utf-8")
    print("wrote", [s["file"] for s in STYLES])
