"""Build the presentation deck: Slides/index.html

Style: "J · Navy Card" content slides + H-style section dividers (see build_samples_v3.py, key "J+").
Sections 02-03 use company_economics_pptx.py; 04-05 use this file and the legacy
company_economics.py charts; 06-07 are in gov_val.py.
Sections 01, 08 and the appendix retain their title-only placeholders for teammates.

Numbers come from 3711_Model_Final_latest_line.xlsx (12/06 evening, price NT$579) and Outline.md; sources are cited on each slide.
Run:  python -I _build/build_deck.py   (from the Slides folder)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_samples  # noqa: E402
from build_samples import TOTAL, wafer_svg  # noqa: E402

# One colour meaning across the deck: c1 blue = ASE oS (WoS), c2 teal = ASE full-process, c3 orange = Xintec,
# grey = TSMC in-house / peers; c5 violet and c4 pink appear only in 4-4 LEAP growth (advanced test, CPO & other).
# Stack order validated with dataviz validate_palette.js (light, all checks pass).
build_samples.SERIES[:] = [("WoS", "oS for TSMC (WoS)", "c1"), ("Full", "Full-process", "c2"),
                           ("Test", "Advanced test", "c5"), ("Other", "CPO & other", "c4")]
from build_samples_v2 import leap_chart  # noqa: E402
from build_samples_v3 import STYLES as V3  # noqa: E402
import gov_val  # noqa: E402  sections 06 Governance + 07 Valuation/DCF
import company_economics  # noqa: E402  legacy charts used in section 04 and appendix
import company_economics_pptx  # noqa: E402  exact user-provided chapters 02-03

ROOT = Path(__file__).resolve().parent.parent
STYLE_CSS = next(s for s in V3 if s["key"] == "J+")["css"]

W, H = 1600, 560
AXIS_Y1 = 500

# ------------------------------------------------------------------ model data (Sales-buildup / Market share)
COWOS_YEARS = ["2024", "2025", "2026E", "2027E", "2028E"]
COWOS_TOTAL = [300, 675, 1155.6, 2090, 2580]            # Market share r24 (Fubon 24-26E, MS 27E, 28E from MS year-end capacity)
COWOS_ASE = [0, 255, 750, 1655, 1981.0]                 # Sales-buildup r66
COWOS_INHOUSE = [300, 420, 405.6, 420, 420]             # r84
COWOS_XINTEC = [0, 0, 0, 15, 179.0]                     # r86
FX27 = 31.96
WOS_REV27, FULL_REV27 = 194384.7, 57719.8               # NT$mn, r10 / r11
WOS_W27, FULL_W27 = 1655, 258                           # '000 wafers, r66 / r67
OTHER_COW27 = 477                                       # r83: CoWoS-class with non-TSMC CoW (Amkor, ASE, UMC…)


def svg_open(label, extra_defs=""):
    return [f'<svg viewBox="0 0 {W} {H + 40}" role="img" aria-label="{label}">'
            '<defs><marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="arrowhead"/></marker>' + extra_defs + '</defs>']


def brace_share(x, ytop, ybot, share, step, delay, sub=(), cls=""):
    """Curly brace spanning a bar segment (ytop..ybot), with the share to its right.
    sub: tuple -> caption lines under the share (fits between bars); str -> caption on the same line (last bar)."""
    w, ym = 16, (ytop + ybot) / 2
    gap = min(7, (ybot - ytop) * .22)        # stacked braces stop short of each other instead of touching
    y1, y2 = ytop + gap, ybot - gap
    d = (f"M{x:.1f},{y1:.1f} C{x + w:.1f},{y1:.1f} {x:.1f},{ym:.1f} {x + w:.1f},{ym:.1f} "
         f"C{x:.1f},{ym:.1f} {x + w:.1f},{y2:.1f} {x:.1f},{y2:.1f}")
    tx = x + w + 12
    out = f'<g data-step="{step}" data-fx="fade" data-delay="{delay:.2f}"><path class="brace {cls}" d="{d}"/>'
    if isinstance(sub, str):
        out += (f'<text class="share-br {cls}" x="{tx:.1f}" y="{ym + 10:.1f}">{share * 100:.0f}%'
                f'<tspan class="anno-sub" dx="10">{sub}</tspan></text>')
    else:
        ty = min(ym, ybot - 58) if sub else ym + 16   # short segments: lift a captioned label above the segment's bottom
        out += f'<text class="share-br {cls}" x="{tx:.1f}" y="{ty - 6:.1f}">{share * 100:.0f}%</text>'
        for k, line in enumerate(sub):
            out += f'<text class="anno-sub" x="{tx:.1f}" y="{ty + 22 + k * 26:.1f}">{line}</text>'
    return out + '</g>'


def y_axis(o, x0, x1, sy, ticks, fmt=str):
    for v in ticks:
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 16}" y="{sy(v) + 7:.1f}" text-anchor="end">{fmt(v)}</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{AXIS_Y1}" y2="{AXIS_Y1}"/>')


# ------------------------------------------------------------------ 4-1 TSMC in-house flat, ASE takes the growth
def outsourcing_chart():
    yrs = COWOS_YEARS[:4]
    x0, x1, y0, ymax = 90, 1330, 40, 2400
    sy = lambda v: AXIS_Y1 - (AXIS_Y1 - y0) * v / ymax
    bw, gap = 170, (x1 - x0) / 4
    cx = [x0 + gap * (i + .5) for i in range(4)]
    o = svg_open("TSMC CoWoS wafers by who does the back-end (oS), 2024 to 2027E")
    y_axis(o, x0, x1, sy, (0, 500, 1000, 1500, 2000), lambda v: f"{v:,}")
    inhouse = [COWOS_INHOUSE[i] + COWOS_XINTEC[i] for i in range(4)]
    for i, y in enumerate(yrs):
        o.append(f'<text class="axis" x="{cx[i]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{y}</text>')
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{i * .18:.2f}">')
        o.append(f'<rect class="seg peer" x="{cx[i] - bw / 2:.1f}" y="{sy(inhouse[i]):.1f}" width="{bw}" height="{AXIS_Y1 - sy(inhouse[i]):.1f}">'
                 f'<title>{y} · TSMC in-house: {inhouse[i]:,.0f}k</title></rect>')
        if COWOS_ASE[i]:
            o.append(f'<rect class="seg c1" x="{cx[i] - bw / 2:.1f}" y="{sy(inhouse[i] + COWOS_ASE[i]):.1f}" width="{bw}" '
                     f'height="{sy(inhouse[i]) - sy(inhouse[i] + COWOS_ASE[i]):.1f}"><title>{y} · ASE oS: {COWOS_ASE[i]:,.0f}k</title></rect>')
        o.append('</g>')
        tot = inhouse[i] + COWOS_ASE[i]
        ty = sy(tot) + 36 if i == 0 else sy(tot) - 16
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.5 + i * .18:.2f}" x="{cx[i]:.1f}" y="{ty:.1f}" text-anchor="middle">{tot:,.0f}</text>')
    # direct labels beside the last bar
    # step 2: in-house is flat (dashed line across the in-house tops)
    yl = sy(420)
    o.append(f'<line class="flatline" data-step="2" data-fx="draw" data-delay=".35" x1="{cx[1] - bw / 2 - 10:.1f}" x2="{cx[3] + bw / 2 + 10:.1f}" y1="{yl:.1f}" y2="{yl:.1f}"/>')
    o.append(f'<text class="anno" data-step="2" data-fx="fade" data-delay="0" x="{cx[1] - bw / 2 - 24:.1f}" y="{yl + 9:.1f}" text-anchor="end">In-house ≈ flat</text>')
    # step 3: ASE share of TSMC CoWoS
    for i in range(1, 4):
        share = COWOS_ASE[i] / (inhouse[i] + COWOS_ASE[i])
        tot = inhouse[i] + COWOS_ASE[i]
        o.append(brace_share(cx[i] + bw / 2 + 10, sy(tot), sy(inhouse[i]), share, 3, (i - 1) * .2))
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>Outsourced to ASE (oS)</span>'
              '<span><i style="background:var(--muted)"></i>TSMC in-house (incl. Xintec)</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 4-3 two ways to take part
def two_ways_chart():
    """Left: who places the order with ASE (order chain). Right: ASE revenue per wafer on one scale."""
    o = svg_open("Two ways ASE takes part in CoWoS-class demand, 2027E")
    rpw_wos = WOS_REV27 * 1e6 / (WOS_W27 * 1e3) / FX27
    rpw_full = FULL_REV27 * 1e6 / (FULL_W27 * 1e3) / FX27
    bx0, scale = 900, 560 / 8000                      # revenue-per-wafer bars, US$
    nh = 112                                           # node height
    o.append('<text class="colhead" x="40" y="30">Who places the order with ASE</text>'
             f'<text class="colhead" x="{bx0}" y="30">ASE revenue per wafer, 2027E</text>'
             '<line class="divider-line" x1="40" x2="1590" y1="318" y2="318"/>')

    def node(x, y, w, title, sub, cls):
        tcls = "on-dark" if cls in ("c1", "c2") else ""
        return (f'<rect class="node {cls}" x="{x}" y="{y}" width="{w}" height="{nh}" rx="12"/>'
                f'<text class="node-t {tcls}" x="{x + w / 2}" y="{y + 50}" text-anchor="middle">{title}</text>'
                f'<text class="node-s {tcls}" x="{x + w / 2}" y="{y + 84}" text-anchor="middle">{sub}</text>')

    def arrow(x1, x2, y, cls, label):
        return (f'<line class="flow {cls}" x1="{x1}" x2="{x2 - 14}" y1="{y}" y2="{y}"/>'
                f'<path class="flow-head {cls}" d="M{x2 - 16},{y - 10} L{x2},{y} L{x2 - 16},{y + 10} z"/>'
                f'<text class="flow-lab {cls}" x="{(x1 + x2) / 2}" y="{y - 16}" text-anchor="middle">{label}</text>')

    rows = [
        dict(y=80, step=1, name="TSMC-outsourced oS", cls="c1", rpw=rpw_wos, wafers=WOS_W27, rev=WOS_REV27 / FX27,
             chain=lambda y: (node(40, y, 210, "AI chip firm", "end customer", "cust")
                              + arrow(256, 336, y + nh / 2, "grey", "orders")
                              + node(336, y, 190, "TSMC", "CoW step", "peer")
                              + arrow(532, 612, y + nh / 2, "grey", "orders")
                              + node(612, y, 190, "ASE", "oS step only", "c1"))),
        dict(y=362, step=2, name="Full-process", cls="c2", rpw=rpw_full, wafers=FULL_W27, rev=FULL_REV27 / FX27,
             chain=lambda y: (node(40, y, 210, "AMD*", "end customer", "cust")
                              + arrow(256, 336, y + nh / 2, "main", "orders")
                              + node(336, y, 466, "ASE", "CoW + oS, both steps", "c2"))),
    ]
    for r in rows:
        y, ny = r["y"], r["y"] + 34
        bl = r["rpw"] * scale
        o.append(f'<g data-step="{r["step"]}" data-fx="rise">'
                 f'<text class="lane-name" x="40" y="{y + 12}">{r["name"]}</text>' + r["chain"](ny) + '</g>')
        o.append(f'<rect class="mbar {r["cls"]}" data-step="{r["step"]}" data-fx="grow-x" data-delay=".3" '
                 f'x="{bx0}" y="{ny + 14}" width="{bl:.1f}" height="64" rx="4"/>'
                 f'<text class="rpw" data-step="{r["step"]}" data-fx="fade" data-delay=".8" x="{bx0 + bl + 18:.1f}" y="{ny + 60}">'
                 f'US${r["rpw"] / 1000:.1f}k</text>'
                 f'<text class="lane-sub" data-step="{r["step"]}" data-fx="fade" data-delay=".9" x="{bx0}" y="{ny + 112}">'
                 f'{r["wafers"]:,}k wafers → US${r["rev"] / 1000:.1f}bn revenue</text>')
    # step 3: same scale, 1.9x
    x37 = bx0 + rpw_wos * scale
    x70 = bx0 + rpw_full * scale
    yb = rows[1]["y"] + 34
    o.append(f'<g data-step="3" data-fx="fade">'
             f'<line class="flatline" x1="{x37:.1f}" x2="{x37:.1f}" y1="{rows[0]["y"] + 34 + 128}" y2="{yb + 86}"/>'
             f'<line class="anno-line" x1="{x37:.1f}" x2="{x70:.1f}" y1="{yb - 6}" y2="{yb - 6}"/>'
             f'<line class="anno-line" x1="{x37:.1f}" x2="{x37:.1f}" y1="{yb - 16}" y2="{yb + 4}"/>'
             f'<line class="anno-line" x1="{x70:.1f}" x2="{x70:.1f}" y1="{yb - 16}" y2="{yb + 4}"/></g>'
             f'<text class="anno-big" data-step="3" data-fx="pop" data-delay=".2" x="{(x37 + x70) / 2:.1f}" y="{yb - 22}" '
             f'text-anchor="middle">{rpw_full / rpw_wos:.1f}×</text>')
    o.append('</svg>')
    return '\n'.join(o), '', rpw_wos, rpw_full


# ------------------------------------------------------------------ 4-6 TAM layers (2027E)
def tam_chart():
    o = svg_open("CoWoS-class wafers in 2027E by layer and by who does the back-end")
    x0, scale = 380, 900 / 2090
    rows = [
        dict(y=90, step=1, name="TSMC CoW", sub="CoWoS, 2,090k wafers",
             segs=[("ASE oS", WOS_W27, "c1"), ("TSMC in-house", 420, "peer"), ("Xintec", 15, "c3")]),
        dict(y=320, step=2, name="Non-TSMC CoW", sub="CoWoS-class, 477k wafers",
             segs=[("ASE full-process", FULL_W27, "c2"), ("Amkor, UMC & others", OTHER_COW27 - FULL_W27, "peer")]),
    ]
    for r in rows:
        y, s = r["y"], r["step"]
        o.append(f'<text class="lane-name" x="40" y="{y + 44}">{r["name"]}</text>'
                 f'<text class="lane-sub" x="40" y="{y + 80}">{r["sub"]}</text>')
        x = x0
        o.append(f'<g data-step="{s}" data-fx="grow-x">')
        for name, v, cls in r["segs"]:
            w = v * scale
            o.append(f'<rect class="seg {cls}" x="{x:.1f}" y="{y}" width="{w:.1f}" height="110"><title>{name}: {v:,}k</title></rect>')
            if w > 120:
                o.append(f'<text class="seg-lab{" on-dark" if cls != "peer" else ""}" x="{x + 16:.1f}" y="{y + 46}">{name}</text>'
                         f'<text class="seg-val{" on-dark" if cls != "peer" else ""}" x="{x + 16:.1f}" y="{y + 84}">{v:,}k</text>')
            x += w
        o.append('</g>')
        if r["step"] == 1:
            o.append(f'<text class="lab" data-step="1" data-fx="fade" data-delay=".8" x="{x + 14:.1f}" y="{y + 64}">Xintec 15k</text>')
        else:
            for k, (name, v, cls) in enumerate(r["segs"]):
                o.append(f'<g data-step="2" data-fx="fade" data-delay=".6"><rect class="seg {cls}" x="{x + 24:.1f}" y="{y + 22 + k * 40}" width="16" height="16" rx="3"/>'
                         f'<text class="lab" x="{x + 50:.1f}" y="{y + 37 + k * 40}">{name} {v:,}k</text></g>')
        tot = sum(v for _, v, _ in r["segs"])
        share = r["segs"][0][1] / tot
        o.append(f'<text class="anno-big" data-step="3" data-fx="pop" data-delay="{(s - 1) * .25:.2f}" x="{x0 + tot * scale + (150 if s == 1 else 400):.1f}" y="{y + 72}">{share * 100:.0f}%</text>')
        o.append(f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay="{(s - 1) * .25 + .2:.2f}" x="{x0 + tot * scale + (150 if s == 1 else 400):.1f}" y="{y + 104}">ASE share</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x0}" y1="60" y2="460"/>')
    o.append('</svg>')
    return '\n'.join(o), ''  # every segment is labelled in the chart; no second legend


# ------------------------------------------------------------------ 5-2a Xintec enters, ASE wafers still grow (2026E-2029E)
# 2029E is beyond the valuation year: model Sales-buildup column CV (r82 = 260 kwpm x 12, r84 flat, r86 = 50 kwpm x 12, r66 = rest)
COWOS_29 = dict(total=3120, ase=2100, inhouse=420, xintec=600)


def xintec_chart():
    yrs = ["2026E", "2027E", "2028E", "2029E"]
    total = COWOS_TOTAL[2:] + [COWOS_29["total"]]
    ase = COWOS_ASE[2:] + [COWOS_29["ase"]]
    inh = COWOS_INHOUSE[2:] + [COWOS_29["inhouse"]]
    xin = COWOS_XINTEC[2:] + [COWOS_29["xintec"]]
    n = len(yrs)
    x0, x1, y0, ymax = 90, 1250, 40, 3500
    sy = lambda v: AXIS_Y1 - (AXIS_Y1 - y0) * v / ymax
    bw, gap = 170, (x1 - x0) / n
    cx = [x0 + gap * (k + .5) for k in range(n)]
    o = svg_open("TSMC CoWoS back-end by supplier, 2026E to 2029E")
    y_axis(o, x0, x1, sy, (0, 500, 1000, 1500, 2000, 2500, 3000, 3500), lambda v: f"{v:,}")
    for k in range(n):
        o.append(f'<text class="axis" x="{cx[k]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{yrs[k]}</text>')
        base = 0
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{k * .15:.2f}">')
        for name, v, cls in (("TSMC in-house", inh[k], "peer"), ("ASE oS", ase[k], "c1")):
            o.append(f'<rect class="seg {cls}" x="{cx[k] - bw / 2:.1f}" y="{sy(base + v):.1f}" width="{bw}" height="{sy(base) - sy(base + v):.1f}">'
                     f'<title>{yrs[k]} · {name}: {v:,.0f}k</title></rect>')
            base += v
        o.append('</g>')
        o.append(f'<text class="seg-val on-dark" data-step="1" data-fx="fade" data-delay="{.6 + k * .15:.2f}" x="{cx[k]:.1f}" '
                 f'y="{sy(inh[k] + ase[k] / 2) + 10:.1f}" text-anchor="middle">{int(ase[k] + .5):,}k</text>')
        xv = xin[k]
        if xv >= 100:   # 2027E (15k) is too thin to draw
            o.append(f'<rect class="seg c3" data-step="2" data-fx="grow-y" x="{cx[k] - bw / 2:.1f}" y="{sy(base + xv):.1f}" width="{bw}" '
                     f'height="{sy(base) - sy(base + xv):.1f}"><title>{yrs[k]} · Xintec: {xv:,.0f}k</title></rect>')
            o.append(f'<text class="seg-val in-xin" data-step="2" data-fx="fade" data-delay=".5" x="{cx[k]:.1f}" '
                     f'y="{sy(base + xv / 2) + 7:.1f}" text-anchor="middle">{xv:.0f}k</text>')
            o.append(brace_share(cx[k] + bw / 2 + 10, sy(base + xv), sy(base), xv / total[k], 2, .5, cls="xin"))
        else:
            xv = 0
        tot = base + xv
        o.append(f'<text class="val" data-step="2" data-fx="fade" data-delay=".6" x="{cx[k]:.1f}" y="{sy(tot) - 16:.1f}" text-anchor="middle">{total[k]:,.0f}</text>')
        o.append(brace_share(cx[k] + bw / 2 + 10, sy(inh[k] + ase[k]), sy(inh[k]), ase[k] / total[k], 2, .3 + k * .15))
    # step 3: ASE wafers keep growing, 2027E -> 2028E -> 2029E
    ya = sy(150)   # low, beside the in-house segments, clear of the share braces
    for k in (1, 2):
        g = ase[k + 1] / ase[k] - 1
        xm = (cx[k] + cx[k + 1]) / 2
        o.append(f'<line class="anno-line" data-step="3" data-fx="draw" marker-end="url(#arw)" x1="{cx[k] + bw / 2 + 12:.1f}" x2="{cx[k + 1] - bw / 2 - 12:.1f}" y1="{ya:.1f}" y2="{ya:.1f}"/>')
        o.append(f'<text class="anno-big" data-step="3" data-fx="pop" data-delay=".4" x="{xm:.1f}" y="{ya - 18:.1f}" text-anchor="middle">+{g * 100:.0f}%</text>')
    xg = (cx[0] + cx[1]) / 2   # in the empty gap before the first arrow
    o.append(f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay=".6" x="{xg:.1f}" y="{ya - 30:.1f}" text-anchor="middle">ASE</text>'
             f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay=".6" x="{xg:.1f}" y="{ya:.1f}" text-anchor="middle">wafers</text>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>ASE oS</span>'
              '<span><i style="background:var(--c3)"></i>Xintec (TSMC group)</span>'
              '<span><i style="background:var(--muted)"></i>TSMC in-house</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 5-2b threat map
def threat_chart():
    o = svg_open("Competitive threats to ASE by timing and impact")
    x0, x1, y0, y1 = 220, 1420, 40, 480
    cols = ["2027", "2028", "2029", "2030+"]
    rows = ["High", "Medium", "Low"]
    cw, rh = (x1 - x0) / 4, (y1 - y0) / 3
    o.append(f'<rect class="zone" x="{x0 + cw}" y="{y0}" width="{x1 - x0 - cw}" height="{2 * rh}" data-step="0" data-fx="fade"/>')
    o.append(f'<text class="zone-lab" x="{x1 - 16}" y="{y0 + 34}" text-anchor="end">Watch zone</text>')
    for k in range(5):
        o.append(f'<line class="gridline" x1="{x0 + k * cw:.1f}" x2="{x0 + k * cw:.1f}" y1="{y0}" y2="{y1}"/>')
    for k in range(4):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{y0 + k * rh:.1f}" y2="{y0 + k * rh:.1f}"/>')
    for k, c in enumerate(cols):
        o.append(f'<text class="axis" x="{x0 + (k + .5) * cw:.1f}" y="{y1 + 38}" text-anchor="middle">{c}</text>')
    for k, r in enumerate(rows):
        o.append(f'<text class="axis" x="{x0 - 20}" y="{y0 + (k + .5) * rh + 7:.1f}" text-anchor="end">{r}</text>')
    o.append(f'<text class="axis-title" x="40" y="{y0 + 20}">Impact on ASE</text>'
             f'<text class="axis-title" x="{x1}" y="{y1 + 76}" text-anchor="end">When it could bite →</text>')
    X = lambda t: x0 + (t - 2027 + .5) * cw
    Y = lambda lvl: y0 + (2 - lvl + .5) * rh   # lvl 0 low, 1 medium, 2 high
    pts = [
        (1, 2028.75, 1.0, "Xintec enters TSMC oS", "7% of 2028E, ~19% of 2029E; in our model", "c3"),
        (2, 2028.0, 2.25, "Amkor matches CoWoS-class capacity", "Our 2028E full-process leaves it little volume", "peer"),
        (3, 2027.25, 0.0, "JCET, TFME, PTI", "2.5D in progress; little TSMC work", "peer"),
        (4, 2029.9, 1.7, "Shift to SoIC / CoPoS", "TSMC-led 3D; harder for OSATs", "peer"),
    ]
    for step, t, lvl, name, sub, cls in pts:
        cxp, cyp = X(t), Y(lvl)
        right = t < 2029.5
        tx = cxp + 30 if right else cxp - 30
        anc = "start" if right else "end"
        o.append(f'<g data-step="{step}" data-fx="pop" data-delay="0">'
                 f'<circle class="pt {cls}" cx="{cxp:.1f}" cy="{cyp:.1f}" r="18"/>'
                 f'<text class="pt-name" x="{tx:.1f}" y="{cyp - 2:.1f}" text-anchor="{anc}">{name}</text>'
                 f'<text class="pt-sub" x="{tx:.1f}" y="{cyp + 28:.1f}" text-anchor="{anc}">{sub}</text></g>')
    o.append('</svg>')
    return '\n'.join(o), ''


# ------------------------------------------------------------------ 5-1 global OSAT share, 2023-2028E (100% stacked, as in the model)
SHARE_YEARS = ["2023", "2024", "2025", "2026E", "2027E", "2028E"]
# Market share rows 59-68 (% of global OSAT); rows 63-67 folded into one segment, as the model chart's small slices are unreadable on a slide
SHARE_STACK = [
    ("ASE", [25.04, 23.848, 25.48, 29.19, 34.09, 35.63], "c1"),
    ("Amkor", [16.18, 15.01, 13.81, 12.17, 10.83, 10.01], "p1"),
    ("JCET", [10.43, 11.88, 11.23, 9.52, 8.48, 8.16], "p2"),
    ("TFME", [7.83, 7.89, 8.07, 7.84, 7.37, 7.28], "p3"),
    ("Rest of top 10", [15.77, 16.05, 16.03, 17.16, 16.78, 16.99], "p4"),   # PTI, Huatian, Hana Micron, KYEC, ChipMOS
    ("Outside top 10", [24.74, 25.33, 25.38, 24.12, 22.45, 21.92], "p5"),
]


def share_chart():
    o = svg_open("Share of global OSAT market by company, 2023 to 2028E")
    x0, x1, y0, ymax = 70, 1210, 40, 100
    n = len(SHARE_YEARS)
    gap = (x1 - x0) / n
    bw = 124
    cx = [x0 + gap * (k + .5) for k in range(n)]
    sy = lambda v: AXIS_Y1 - (AXIS_Y1 - y0) * v / ymax
    y_axis(o, x0, x1, sy, (0, 25, 50, 75, 100), lambda v: f"{v}%")
    for k, y in enumerate(SHARE_YEARS):
        o.append(f'<text class="axis" x="{cx[k]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{y}</text>')
    # actual | forecast divider
    xf = (cx[2] + cx[3]) / 2
    o.append(f'<line class="fcline" x1="{xf:.1f}" x2="{xf:.1f}" y1="{y0 - 30}" y2="{AXIS_Y1 + 50}"/>'
             f'<text class="zone-lab muted" x="{xf - 14:.1f}" y="{y0 - 12}" text-anchor="end">Actual</text>'
             f'<text class="zone-lab" x="{xf + 14:.1f}" y="{y0 - 12}">Forecast</text>')
    for k in range(n):
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{k * .12:.2f}">')
        base = 0
        for name, vals, cls in SHARE_STACK:
            v = vals[k]
            o.append(f'<rect class="seg {cls}" x="{cx[k] - bw / 2:.1f}" y="{sy(base + v):.1f}" width="{bw}" '
                     f'height="{sy(base) - sy(base + v):.1f}"><title>{SHARE_YEARS[k]} · {name}: {v:.1f}%</title></rect>')
            base += v
        o.append('</g>')
    # names beside the last bar
    base = 0
    for name, vals, cls in SHARE_STACK:
        v = vals[-1]
        o.append(f'<text class="lab{" lab-main" if cls == "c1" else ""}" data-step="1" data-fx="fade" data-delay=".9" '
                 f'x="{cx[-1] + bw / 2 + 18:.1f}" y="{sy(base + v / 2) + 7:.1f}">{name}</text>')
        base += v
    # step 2: ASE share in every bar
    ase = SHARE_STACK[0][1]
    for k, v in enumerate(ase):
        o.append(f'<text class="seg-val on-dark" data-step="2" data-fx="pop" data-delay="{k * .1:.2f}" x="{cx[k]:.1f}" '
                 f'y="{sy(v / 2) + 9:.1f}" text-anchor="middle">{v:.1f}%</text>')
    # step 3: every peer segment's share
    for k in range(n):
        base = ase[k]
        for name, vals, cls in SHARE_STACK[1:]:
            v = vals[k]
            dark = cls in ("p1", "p2")
            o.append(f'<text class="seg-pct{" on-dark" if dark else ""}" data-step="3" data-fx="fade" data-delay="{k * .08:.2f}" '
                     f'x="{cx[k]:.1f}" y="{sy(base + v / 2) + 7:.1f}" text-anchor="middle">{v:.1f}%</text>')
            base += v
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>ASE (ATM incl. LEAP)</span>'
              '<span><i style="background:var(--p1)"></i>Listed peers, darkest = largest</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ slides
def chart_slide(title_attr, kicker, title, cap, svg, legend, src, notes):
    leg = f'<div class="legend">{legend}</div>' if legend else ''
    return f'''
<section class="slide s-chart s-full" data-title="{title_attr}">
  <div class="top"><span class="kicker">{kicker}</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">{title}</h2>
  <figure class="fig">
    <div class="figrow"><figcaption class="figcap">{cap}</figcaption>{leg}</div>
    {svg}
  </figure>
  <p class="src">{src}</p>
  <div class="notes">{notes}</div>
</section>'''


def divider(num, kicker, title, lede, stat_html, notes, art=True):
    return f'''
<section class="slide s-divider" data-title="{num} · {kicker}">
  <div class="dv">
    <div class="dv-num" data-step="0" data-fx="rise">{num}</div>
    <div>
      <p class="kicker" data-step="0" data-fx="fade">{kicker}</p>
      <h1 class="h1" data-step="0" data-fx="rise" data-delay=".15">{title}</h1>
      <p class="lede" data-step="0" data-fx="rise" data-delay=".3">{lede}</p>
      {stat_html}
    </div>
  </div>
  {wafer_svg() if art else ''}
  <div class="notes">{notes}</div>
</section>'''


def placeholder(num, kicker, title, note):
    return f'''
<section class="slide s-divider s-todo" data-title="{num} · {kicker}">
  <div class="dv">
    <div class="dv-num">{num}</div>
    <div>
      <p class="kicker">{kicker}</p>
      <h1 class="h1">{title}</h1>
      <p class="lede">{note}</p>
      <span class="todo-tag">To be completed by ____</span>
    </div>
  </div>
  <div class="notes">Placeholder. See Outline.md for the draft content of this section.</div>
</section>'''


def build():
    leap_svg, leap_leg = leap_chart()
    share_svg, share_leg = share_chart()
    out_svg, out_leg = outsourcing_chart()
    two_svg, two_leg, rpw_wos, rpw_full = two_ways_chart()
    tam_svg, tam_leg = tam_chart()
    xin_svg, xin_leg = xintec_chart()
    thr_svg, _ = threat_chart()
    K1, K2, K3 = "Key point 1 · Economics", "Key point 2 · Duration", "Key point 3 · Competition"
    S = []
    # Section 01 follows Outline.md (2026/12/06 evening; 02-03 adapt the supplied English PPTX): BUY at NT$579, TP NT$657; thesis = "new capacity earns ~18%, the price implies 16.4%"
    S.append(placeholder("01", "Conclusion", "ASE Technology (3711 TT): BUY, target price NT$657 (+13%)",
                         "ASE's new capacity should earn ~18% on capital; at NT$579 the market prices 16.4%, as if full-process misses management's own guidance. "
                         "Each key point: what the market fears, what we see, and what the price misses."))
    S.append(placeholder("01", "1-2 · Market consensus","At NT$579 the market prices a 16.4% return on capital; we expect 18.1%",
                         "Market-implied 2028E ROIC (EV/IC ÷ 15.7× median) 16.4% vs. our 18.1%: +1.8 pp ≈ NT$78. The price implies 2028E full-process of ~US$1.5bn, below the 2.0 guided (our 3.9); at guidance ASE is still worth ~NT$595. "
                         "Earnings in line with the street; brokers also rate it a buy, on P/E (NT$755–820)."))
    leap_slide = chart_slide("4-4 LEAP growth", K2, "LEAP more than doubles in 2027E; we are 31% above guidance, mostly on full-process",
                         "LEAP revenue by source, US$bn", leap_svg, leap_leg,
                         "Source: company guidance (3Q26 earnings call); team model (Sales-buildup rows 8–14), converted at ≈NT$32/US$. 2025 is actual.",
                         "LEAP is ASE's AI business: advanced packaging and test. The bars are our model. Click one: LEAP grows from 4.5 billion dollars this year to 10.5 billion next year. "
                         "Click two: the dashed marks are management guidance; we are about 31 percent above it, mostly because of full-process. Full-process is one of our key drivers: it is the fastest-growing part of LEAP, and it is where our view differs from management and from the market. "
                         "Click three: growth is about 180 percent this year, 134 percent in 2027, then slows to 35 percent in 2028. oS for TSMC is still the base, but full-process and CPO grow fastest.")
    tsmc_slide = chart_slide("4-1 TSMC outsources", K2, "TSMC keeps in-house back-end flat; almost all CoWoS growth goes to ASE",
                         "TSMC CoWoS wafers by who does the back-end (oS), '000 wafers", out_svg, out_leg,
                         "Source: TSMC earnings calls (2Q24, 2Q26, 3Q26: back-end capacity short, expanding OSAT cooperation); Fubon (2024–26E), Morgan Stanley (2027E); team model (Sales-buildup rows 66, 80, 82, 84).",
                         "The first line is oS for TSMC. Why do we believe it lasts? Because TSMC is not taking the back-end back. Click one: these are TSMC's CoWoS wafers, split by who does the final on-substrate step. "
                         "Click two: TSMC's own back-end stays at about 400 thousand wafers a year. TSMC said in three earnings calls that back-end capacity is short and it is expanding work with OSAT partners; its capex goes to front-end wafers. "
                         "Click three: so ASE's share of the back-end rises from about 40 percent in 2025 to about 80 percent in 2027. Switching is also slow: a new supplier must be qualified with TSMC and the customer, which takes quarters.")
    _, _, dur = company_economics.build_sections(chart_slide, divider, COWOS_ASE)
    company_html, economics_html = company_economics_pptx.build_sections(divider)
    S.extend([company_html, economics_html])
    S.append(divider("04", K2, "Capacity fills; full-process tops guidance",
                     "TSMC keeps outsourcing as its CoWoS capacity grows. At NT$579 the market assumes full-process misses guidance; even at guidance ASE is worth ~NT$595.",
                     '',
                     "Our second key point is duration: will the new capacity be filled? We think yes, through at least 2028. "
                     "TSMC is adding wafer capacity faster than back-end capacity, so it keeps outsourcing, and ASE wins most of that work. In 2028 we assume TSMC ships what its CoWoS capacity allows, about 2.6 million wafers. "
                     "Where do we differ from the market? Full-process. In 2028 it is close to 60 percent of LEAP growth in our model, and we expect it to beat management guidance clearly. Today's price implies it does not even reach guidance. If it only meets guidance, our model still gives about 595, above today's price; at our forecast it gives 657. That asymmetry is the core of our buy. "
                     "Six slides: why TSMC keeps outsourcing, why full-process grows, how the two compare per wafer, what that adds up to, what it does to margins, and whether it fits the market."))
    S.extend([tsmc_slide, dur["full"]])   # 4-2 Full-process growth is built in company_economics.py
    S.append(chart_slide("4-3 Two ways in", K2, f"Full-process earns ~{rpw_full / rpw_wos:.1f}× per wafer, and the price assumes it misses guidance",
                         "Two ways ASE takes part in CoWoS-class demand, 2027E", two_svg, two_leg,
                         "Source: team model (Sales-buildup rows 10, 11, 66, 67); revenue ÷ wafers at ≈NT$32/US$. *Customer named in broker reports, not confirmed by AMD. Target sensitivity (notes): team model recalculated, EV/IC-ROIC; market-implied full-process interpolated.",
                         "Now put the two lines side by side. Click one: oS. The AI chip firm orders from TSMC, and TSMC passes the on-substrate step to ASE, so TSMC decides who gets the work: about 3,700 dollars a wafer, on 1.65 million wafers. "
                         "Click two: full-process. ASE does both steps and the customer orders directly: only about 260 thousand wafers, but about 7 thousand dollars each instead of 3.7. "
                         "Click three: so dependence on TSMC starts to spread, but slowly: TSMC-decided LEAP goes from about 80 to 76 percent. This is why full-process is a key driver. In our model it more than doubles again in 2028, to about 560 thousand wafers: roughly 28 percent of LEAP and close to 60 percent of LEAP growth. If it only follows management guidance, about 2 billion dollars in 2028, our model still gives about 595 Taiwan dollars, 3 percent above today's price. We expect about 3.9 billion, worth 657. Today's price implies only about 1.5 billion, below management's own guidance. So the trade is about 13 percent up against about 3 percent down if management's guidance is right. That asymmetry is why we rate it a buy. If full-process tracks below about 3.3 billion, we would move to hold. Keep this in mind: full-process is the one place we are above guidance, and it is where the competition section comes back to."))
    S.extend([leap_slide, dur["mix"]])   # 4-5 Mix and margins is built in company_economics.py
    S.append(chart_slide("4-6 TAM", K2, "ASE does 79% of TSMC's CoWoS <span style=\"white-space:nowrap\">back-end</span> in 2027E, and 54% of the rest",
                         "CoWoS-class wafers in 2027E, '000 wafers (bar length = wafers)", tam_svg, tam_leg,
                         "Source: team model (Sales-buildup rows 66, 67, 82, 83); TSMC CoWoS total from Morgan Stanley (10/30), non-TSMC CoW from Goldman Sachs / Morgan Stanley.",
                         "This is the TAM check our professor asks for: does the revenue forecast fit inside the market? Click one: TSMC's CoWoS in 2027, 2.09 million wafers. ASE does the back-end for 1.65 million, TSMC keeps 420 thousand, and Xintec starts with 15 thousand. "
                         "Click two: CoWoS-class packaging where the chip-on-wafer is not done by TSMC, about 480 thousand wafers, shared by ASE full-process, Amkor, UMC and others. "
                         "Click three: ASE's share is 79 percent of the first layer and 54 percent of the second. The forecast is ambitious, but it fits the market."))
    S.append(divider("05", K3, "ASE is pulling away from peers",
                     "The gap is widening because of LEAP. Xintec is already in our numbers; Amkor is the test for full-process.",
                     '',
                     "Our third key point is competition: what could cut the duration short? Duration rests on two revenue lines, oS for TSMC and full-process, and each has one threat: Xintec on oS, Amkor on full-process. Two slides: share, then those threats."))
    S.append(chart_slide("5-1 Market share", K3, "Flat at ~25% through 2025, ASE gains 10 pp of global OSAT share by 2028E",
                         "Share of global OSAT market by company, % (bars sum to 100%)", share_svg, share_leg,
                         "Source: team model (Market share rows 59–68); Gartner (outsourced OSAT, 2023–24); 2025 extrapolated; 2026E+ = ASE ATM + 9 listed top-10 peers + others (team estimates). Rest of top 10 = PTI, Huatian, Hana Micron, KYEC, ChipMOS.",
                         "Click one: the whole global outsourced packaging and test market, split by company; each bar adds up to 100 percent. ASE is the blue block at the bottom. Click two: ASE's share. From 2023 to 2025 it is flat at about 24 to 25 percent; then, as LEAP ramps, it climbs to 35.6 percent in 2028. Click three: every company's share. Amkor, the number two, shrinks from 16 to 10 percent; JCET also loses about two points; the rest barely move. "
                         "So ASE goes from 1.5 times Amkor's size in 2023 to 3.6 times in 2028. Be precise here: the whole gain comes from LEAP; in mainstream packaging ASE is flat against peers. "
                         "So ASE's edge is how much of TSMC's CoWoS outsourcing it wins, which is also where the threat comes from."))
    S.append(chart_slide("5-2a Xintec", K3, f"Xintec reaches ~{COWOS_29['xintec'] / COWOS_29['total'] * 100:.0f}% of TSMC's <span style=\"white-space:nowrap\">back-end</span> by 2029E, yet ASE's wafers still grow",
                         "TSMC CoWoS back-end by supplier, '000 wafers", xin_svg, xin_leg,
                         "Source: team model (Sales-buildup rows 66, 77, 80, 82, 84–86); 2026E total from Fubon, 2027E from Morgan Stanley (10/30), 2028E from Morgan Stanley year-end capacity (200→260 kwpm), 2029E = 260 kwpm × 12 (model column CV, beyond the valuation year); Xintec capacity (40→50 kwpm) is a single US-broker estimate. ASE CFO: Xintec will not change share materially (3Q26 call).",
                         "The first threat is Xintec, a TSMC group company, entering the on-substrate step. Click one: TSMC's CoWoS back-end by supplier. "
                         f"Click two: Xintec appears in 2028 with about 180 thousand wafers, 7 percent, and in 2029, at full capacity, about {COWOS_29['xintec']:.0f} thousand, {COWOS_29['xintec'] / COWOS_29['total'] * 100:.0f} percent. ASE's share falls from 79 percent in 2027 to 77 and then {COWOS_29['ase'] / COWOS_29['total'] * 100:.0f} percent. "
                         f"Click three: but because the total keeps growing with TSMC's capacity, and we assume TSMC keeps its own back-end flat, ASE's wafer volume still rises, about {(COWOS_ASE[4] / COWOS_ASE[3] - 1) * 100:.0f} percent in 2028 and {(COWOS_29['ase'] / COWOS_ASE[4] - 1) * 100:.0f} percent in 2029. So the honest statement is: share falls, volume does not. 2029 is beyond our valuation year, so it does not change the target price, but it is when Xintec starts to matter, so we track it."))
    S.append(chart_slide("5-2b Threats", K3, "Xintec is already in our numbers; Amkor is the real test of our full-process forecast",
                         "Competitive threats by timing and impact on ASE (team view)", thr_svg, "",
                         "Source: ASE 3Q26 call (p.21–22); GF Securities (Amkor vs. ASE CoWoS-class capacity, 4Q27–4Q28); Amkor investor day; broker reports. Placement is the team's judgement.",
                         "To close the competition point, here is when each threat could bite. Click one: Xintec, 7 percent in 2028 and about 19 percent in 2029, already in our numbers. Click two: Amkor, which one broker expects to match ASE's CoWoS-class capacity by the end of 2028. This one matters more than Xintec, because it is not in our numbers. In 2028 we have ASE taking about 560 thousand of roughly 730 thousand CoWoS-class wafers made outside TSMC, which leaves only about 160 thousand for Amkor and everyone else. If Amkor's new capacity fills up, our full-process forecast, the one place we are above guidance, is what gives; below about 3.3 billion dollars we would move to hold. "
                         "Click three: the other peers. JCET has 2.5D in production, TFME is AMD's main packager, but they get little TSMC CoWoS work. Low impact. "
                         "Click four: the long-term one is the shift to 3D packaging like SoIC, which TSMC leads and OSATs find harder to enter. So Xintec is small and already in our numbers; Amkor is the threat to watch in 2028, and it hits exactly where our view differs from the market; 3D comes later."))
    gov_html, val_html = gov_val.build_sections(chart_slide, divider)   # sections 06-07: see gov_val.py
    S.append(gov_html)
    S.append(val_html)
    S.append(placeholder("08", "Back to conclusion", "BUY, NT$657: what would change our view",
                         "To hold (< ~NT$637): 2028E full-process below ~US$3.3bn, TSMC 2028E CoWoS ~7% below our capacity estimate, or ~200k more back-end kept by TSMC and other OSATs. "
                         "To sell (< NT$579): full-process only at guidance and CoWoS −10%. Upside: ATM margin at guidance, NT$686."))
    S.append(placeholder("A", "Appendix", "Financial statements, sales build-up, mainstream ATM, sensitivity",
                         "Three statements must go in the appendix."))
    S.append(dur["os"])   # A-1 oS growth (company_economics.py)
    return '\n'.join(S)


EXTRA_CSS = """
.fig svg .seg.peer,.fig svg .box.peer,.fig svg .pt.peer{fill:var(--muted)}
.fig svg .flatline{stroke:var(--text-1);stroke-width:2.5;stroke-dasharray:10 7;fill:none}
.fig svg .chip rect{fill:#fff;stroke:var(--c1);stroke-width:2}
.fig svg .chip text{font-size:20px;font-weight:700;fill:var(--c1)}
.fig svg .chip-main rect{fill:var(--c1)}.fig svg .chip-main text{fill:#fff}
.fig svg .colhead{font-size:18px;font-weight:600;fill:var(--text-3);letter-spacing:.06em;text-transform:uppercase}
.fig svg .lane-name{font-size:30px;font-weight:700;fill:var(--text-1)}
.fig svg .lane-sub{font-size:20px;fill:var(--text-2)}
.fig svg .box.c1{fill:var(--c1)}
.fig svg .box-step{font-size:34px;font-weight:800}.fig svg .box-who{font-size:22px}
.fig svg .box-step.c1,.fig svg .box-who.c1{fill:#fff}
.fig svg .box-step.peer,.fig svg .box-who.peer{fill:var(--text-1)}
.fig svg .mbar.c1{fill:var(--c1)}.fig svg .mbar.c2{fill:var(--c2)}
.fig svg .mval{font-size:26px;font-weight:700;fill:var(--text-1)}
.fig svg .divider-line{stroke:var(--grid);stroke-width:1.5}
.fig svg .callout-bg{fill:var(--text-1)}.fig svg .callout-tx{fill:#fff;font-size:20px;font-weight:700}
.fig svg .seg-lab{font-size:21px;font-weight:600;fill:var(--text-1)}
.fig svg .seg-val{font-size:24px;font-weight:800;fill:var(--text-1)}
.fig svg .on-dark{fill:#fff}
.fig svg .zone{fill:color-mix(in srgb,var(--c1) 6%,transparent)}
.fig svg .zone-lab{font-size:18px;font-weight:600;fill:var(--c1);letter-spacing:.08em;text-transform:uppercase}
.fig svg .axis-title{font-size:19px;font-weight:600;fill:var(--text-3)}
.fig svg .pt{stroke:#fff;stroke-width:4}
.fig svg .pt.c2{fill:var(--c2)}.fig svg .pt.c3{fill:var(--c3)}.fig svg .pt.c4{fill:var(--c4)}
.fig svg .pt-name{font-size:24px;font-weight:700;fill:var(--text-1)}
.fig svg .pt-sub{font-size:19px;fill:var(--text-2)}
.s-todo .dv-num{color:var(--text-3)!important}
.fig svg .node.cust{fill:#fff;stroke:var(--text-3);stroke-width:2}
.fig svg .node.peer{fill:var(--muted)}.fig svg .node.c1{fill:var(--c1)}.fig svg .node.c2{fill:var(--c2)}
.fig svg .node-t{font-size:28px;font-weight:800;fill:var(--text-1)}
.fig svg .node-s{font-size:21px;fill:var(--text-2)}
.fig svg .node-t.on-dark,.fig svg .node-s.on-dark{fill:#fff}
.fig svg .flow{stroke-width:4}.fig svg .flow.grey{stroke:var(--text-3)}.fig svg .flow.main{stroke:var(--text-1)}
.fig svg .flow-head.grey{fill:var(--text-3)}.fig svg .flow-head.main{fill:var(--text-1)}
.fig svg .flow-lab{font-size:21px;font-weight:600}.fig svg .flow-lab.grey{fill:var(--text-3)}.fig svg .flow-lab.main{fill:var(--text-1)}
.fig svg .seg.p1{fill:#5b6b80}.fig svg .seg.p2{fill:#7f8ea2}.fig svg .seg.p3{fill:#a3afbf}.fig svg .seg.p4{fill:#c5cdd8}.fig svg .seg.p5{fill:#e1e6ec}
:root{--p1:#5b6b80}.fig svg .fcline{stroke:var(--text-3);stroke-width:1.5;stroke-dasharray:6 6}.fig svg .seg-pct{font-size:20px;font-weight:600;fill:var(--text-1)}.fig svg .seg-pct.on-dark{fill:#fff}
.fig svg .lab.lab-main{font-weight:700;fill:var(--text-1)}
.fig svg .fczone{fill:color-mix(in srgb,var(--c1) 5%,transparent)}.fig svg .zone-lab.muted{fill:var(--text-3)}
.fig svg .share-br{font-size:30px;font-weight:800;fill:var(--c1)}
.fig svg .brace{fill:none;stroke:var(--c1);stroke-width:2.5}.fig svg .brace.xin{stroke:var(--c3)}.fig svg .brace.grey{stroke:var(--text-3)}
.fig svg .share-br tspan.anno-sub{font-weight:400;fill:var(--text-2);letter-spacing:0}.fig svg .share-br.xin{fill:#b45309}.fig svg .seg-val.in-xin{font-size:20px;fill:var(--text-1)}.fig svg .share-br.grey{fill:var(--text-2)}
.fig svg .rpw{font-size:40px;font-weight:800;fill:var(--text-1);letter-spacing:-.02em}
:root{--c5:#8b5cf6}
.fig svg .c5{fill:var(--c5)}.fig svg .mbar.navy{fill:var(--accent)}
/* projection sizes: nothing inside a chart card below 21px */
.figcap{font-size:22px}
.legend{font-size:21px}.legend i{width:16px;height:16px}
.fig svg .colhead{font-size:21px}.fig svg .lane-sub{font-size:23px}
.fig svg .chip text{font-size:22px}.fig svg .callout-tx{font-size:22px}
.fig svg .zone-lab{font-size:21px}.fig svg .axis-title{font-size:22px}
.fig svg .pt-sub{font-size:22px}.fig svg .anno-sub{font-size:23px;fill:var(--text-2)}
.s-full .fig svg .guide-lab{font-size:22px}
.s-divider .dv-stat .cap{font-size:28px}
/* one text column for every divider and placeholder, whatever the number's width */
.s-divider .dv{grid-template-columns:380px 1fr!important;gap:56px!important}
.s-divider .h1,.slide .action{text-wrap:balance}
.s-divider .lede{text-wrap:pretty}
.s-todo .todo-tag{color:var(--text-2);border-color:var(--text-3)}
.s-todo .h1{font-size:64px!important;max-width:22ch}
"""


def page(body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ASE Technology (3711 TT) · Final presentation</title>
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" id="theme-link" href="assets/themes/corporate-clean.css">
<link rel="stylesheet" href="assets/deck.css">
<style>{STYLE_CSS}{EXTRA_CSS}{gov_val.EXTRA_CSS}{company_economics.EXTRA_CSS}{company_economics_pptx.EXTRA_CSS}</style>
</head>
<body>
<div class="deck">
{body}
</div>
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/steps.js"></script>
<script src="assets/runtime.js"></script>
</body>
</html>
'''


def unique_marker_ids(html):
    """Each chart defines marker #arw; give every <svg> its own id so arrowheads never resolve to a hidden slide."""
    parts = html.split('<svg ')
    for k in range(1, len(parts)):
        parts[k] = parts[k].replace('id="arw"', f'id="arw{k}"').replace('url(#arw)', f'url(#arw{k})')
    return '<svg '.join(parts)


if __name__ == "__main__":
    (ROOT / "index.html").write_text(unique_marker_ids(page(build())), encoding="utf-8")
    print("wrote index.html")
    import make_script  # noqa: E402  講稿.md from the speaker notes
    make_script.main()
