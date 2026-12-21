"""Build the presentation deck: Slides/index.html

Style: "J · Navy Card" content slides + H-style section dividers (see build_samples_v3.py, key "J+").
Sections 02-03 and A-8..A-11 use thesis_native.py (native rebuild of the user PPTX, 12/09); 04-05 use this file and the legacy
company_economics.py charts; 06-07 are in gov_val.py.
Sections 02-03 follow ASE_Investment_Thesis_Final.pptx; ASE_Appendix.pptx is appended
after the existing A-1 to A-7 backup pages. Other sections retain teammate content.

Numbers come from 3711_Model_Final_latest_line.xlsx (12/06 evening, price NT$579) and Outline.md; sources are cited on each slide.
Run:  python -I _build/build_deck.py   (from the Slides folder)
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_samples  # noqa: E402
from build_samples import TOTAL, wafer_svg  # noqa: E402

# One colour meaning across the deck: c1 blue = ASE oS (WoS), c2 teal = ASE full-process, c3 orange = Xintec,
# grey = TSMC in-house / peers.
# Stack order validated with dataviz validate_palette.js (light, all checks pass).
build_samples.SERIES[:] = [("WoS", "oS for TSMC (WoS)", "c1"), ("Full", "Full-process", "c2"),
                           ("Test", "Advanced test", "c5"), ("Other", "CPO & other", "c4")]
from build_samples_v3 import STYLES as V3  # noqa: E402
import gov_val  # noqa: E402  sections 06 Governance + 07 Valuation/DCF
import company_economics  # noqa: E402  legacy charts used in section 04 and appendix
import thesis_native  # noqa: E402  chapters 02-03 and A-8..A-11, rebuilt natively from the user PPTX (12/09)
import conclusion  # noqa: E402  user-provided chapter 01 summary with blue charts
import non_leap_appendix  # noqa: E402  A-14 mainstream demand capabilities and product examples
import annual_revenue_appendix  # noqa: E402  A-13 annual revenue with adjacent YoY columns
import lin_appendix  # noqa: E402  A-18 to A-22 Q&A backup for 04-05 (12/18, user)
import fin_statements_appendix  # noqa: E402  A-1 to A-3 three financial statements from Output Fin. (C) (12/15)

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


# ------------------------------------------------------------------ A-3 full-process sensitivity (appendix)
# Recalculated 12/07 in Excel on a copy of 3711_Model_Final_latest_line.xlsx: only Sales-buildup CU167 (2028E full-process
# shipment factor, base 0.95; drives BX67:CA67) changed, full recalculation; target = Valuation J94 (EV/IC-ROIC, 2028 column).
# CU167 per point: implied 0.3688 (solved for NT$579), 2028E wafers = 2027E 0.4361, guidance path (US$2.0bn x 31.96) 0.4829,
# 0.80, base 0.95. Revenue = Sales-buildup CU11 in NT$100m (億元).
PRICE = 579
FULL_SENS = [   # (2028E full-process revenue, NT$100m; target price, NT$; key)
    (488, 579, "implied"), (577, 589, ""), (639, 595, "guide"), (1059, 636, "hold"), (1257, 657, "ours")]


def full_sens_chart():
    o = svg_open("Target price against 2028E full-process revenue, team model recalculated")
    x0, x1, y0 = 120, 1330, 40
    xmin, xmax, ymin, ymax = 0.5, 4.5, 540, 680
    sx = lambda v: x0 + (x1 - x0) * (v - xmin) / (xmax - xmin)
    sy = lambda v: AXIS_Y1 - (AXIS_Y1 - y0) * (v - ymin) / (ymax - ymin)
    y_axis(o, x0, x1, sy, (540, 560, 580, 600, 620, 640, 660, 680), lambda v: f"{v}")
    for v in (0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5):
        o.append(f'<text class="axis" x="{sx(v):.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{v:g}</text>')
    o.append(f'<text class="axis-title" x="{x1 + 28}" y="{AXIS_Y1 + 38}">US$bn</text>')
    pts = {k: (r / FX27 / 10, tp) for r, tp, k in FULL_SENS if k}
    # step 0: today's price
    o.append(f'<line class="flatline" x1="{x0}" x2="{x1}" y1="{sy(PRICE):.1f}" y2="{sy(PRICE):.1f}"/>'
             f'<text class="lab lab-main" x="{x1}" y="{sy(PRICE) + 34:.1f}" text-anchor="end">Today NT${PRICE}</text>')
    # step 1: the model line, and what today's price implies
    d = " ".join(f"{'M' if k == 0 else 'L'}{sx(r / FX27 / 10):.1f},{sy(tp):.1f}" for k, (r, tp, _) in enumerate(FULL_SENS))
    o.append(f'<path class="sens-line" data-step="1" data-fx="draw" d="{d}"/>')
    for r, tp, _ in FULL_SENS:
        o.append(f'<circle class="sens-dot" data-step="1" data-fx="fade" data-delay=".6" cx="{sx(r / FX27 / 10):.1f}" cy="{sy(tp):.1f}" r="7"/>')

    def callout(key, step, name, sub, cls, dx, dy, anc="start"):
        v, tp = pts[key]
        cx, cy = sx(v), sy(tp)
        return (f'<g data-step="{step}" data-fx="pop"><circle class="pt {cls}" cx="{cx:.1f}" cy="{cy:.1f}" r="16"/>'
                f'<text class="pt-name" x="{cx + dx:.1f}" y="{cy + dy:.1f}" text-anchor="{anc}">{name}</text>'
                f'<text class="pt-sub" x="{cx + dx:.1f}" y="{cy + dy + 30:.1f}" text-anchor="{anc}">{sub}</text></g>')
    v, _ = pts["implied"]
    o.append(callout("implied", 1, f"Price implies ~US${v:.1f}bn", "below the guidance path", "navy", 0, 56))
    v, tp = pts["guide"]
    o.append(callout("guide", 2, f"Guidance path ~US${v:.1f}bn → NT${tp}", f"+{(tp / PRICE - 1) * 100:.0f}%: over US$1bn in 2027, doubled", "peer", -26, -44, "end"))
    v, tp = pts["hold"]
    o.append(f'<g data-step="3" data-fx="fade"><line class="fcline" x1="{sx(v):.1f}" x2="{sx(v):.1f}" y1="{y0}" y2="{AXIS_Y1}"/>'
             f'<text class="pt-sub" x="{sx(v) - 14:.1f}" y="{y0 + 24}" text-anchor="end">Below ~US${v:.1f}bn: hold</text></g>')
    v, tp = pts["ours"]
    o.append(callout("ours", 3, f"Ours US${v:.1f}bn → NT${tp}", f"+{(tp / PRICE - 1) * 100:.0f}%", "c2", 28, 8))
    o.append('</svg>')
    return '\n'.join(o), ''


# ------------------------------------------------------------------ 4-3 Xintec enters, ASE wafers still grow (2026E-2029E)
# 2029E is beyond the valuation year: model Sales-buildup column CV (r82 = 260 kwpm x 12, r84 flat, r86 = 50 kwpm x 12, r66 = rest)
COWOS_29 = dict(total=3120, ase=2100, inhouse=420, xintec=600)


def xintec_chart():
    yrs = ["2026E", "2027E", "2028E", "2029E"]
    total = COWOS_TOTAL[2:] + [COWOS_29["total"]]
    ase = COWOS_ASE[2:] + [COWOS_29["ase"]]
    inh = COWOS_INHOUSE[2:] + [COWOS_29["inhouse"]]
    xin = COWOS_XINTEC[2:] + [COWOS_29["xintec"]]
    n = len(yrs)
    x0, x1, y0, ymax = 90, 1480, 40, 3500   # 12/08: widened from 1250 to fill the card
    sy = lambda v: AXIS_Y1 - (AXIS_Y1 - y0) * v / ymax
    bw, gap = 170, (x1 - x0) / n
    cx = [x0 + gap * (k + .5) for k in range(n)]
    o = svg_open("TSMC CoWoS back-end by supplier, 2026E to 2029E")
    y_axis(o, x0, x1, sy, (0, 500, 1000, 1500, 2000, 2500, 3000, 3500), lambda v: f"{v:,}")
    for k in range(n):
        o.append(f'<text class="axis" x="{cx[k]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{yrs[k]}</text>')
        base = 0
        o.append(f'<g data-step="1" data-fx="grow-y" data-delay="{k * .05:.2f}">')
        for name, v, cls in (("TSMC in-house", inh[k], "peer"), ("ASE WoS", ase[k], "c1")):
            o.append(f'<rect class="seg {cls}" x="{cx[k] - bw / 2:.1f}" y="{sy(base + v):.1f}" width="{bw}" height="{sy(base) - sy(base + v):.1f}">'
                     f'<title>{yrs[k]} · {name}: {v:,.0f}k</title></rect>')
            base += v
        o.append('</g>')
        o.append(f'<text class="seg-val on-dark" data-step="1" data-fx="fade" data-delay="{.6 + k * .05:.2f}" x="{cx[k]:.1f}" '
                 f'y="{sy(inh[k] + ase[k] / 2) + 10:.1f}" text-anchor="middle">{int(ase[k] + .5):,}k</text>')
        xv = xin[k]
        if xv >= 100:   # 2027E (15k) is too thin to draw
            o.append(f'<rect class="seg c3" data-step="2" data-fx="grow-y" data-delay="{(k - 2) * .1:.2f}" data-dur=".6" x="{cx[k] - bw / 2:.1f}" y="{sy(base + xv):.1f}" width="{bw}" '
                     f'height="{sy(base) - sy(base + xv):.1f}"><title>{yrs[k]} · Xintec: {xv:,.0f}k</title></rect>')
            o.append(f'<text class="seg-val in-xin" data-step="2" data-fx="fade" data-delay=".6" x="{cx[k]:.1f}" '
                     f'y="{sy(base + xv / 2) + 7:.1f}" text-anchor="middle">{xv:.0f}k</text>')
            o.append(brace_share(cx[k] + bw / 2 + 10, sy(base + xv), sy(base), xv / total[k], 2, .7, cls="xin"))
        else:
            xv = 0
        tot = base + xv
        o.append(f'<text class="val" data-step="{2 if xv else 1}" data-fx="fade" data-delay=".7" x="{cx[k]:.1f}" y="{sy(tot) - 16:.1f}" text-anchor="middle">{total[k]:,.0f}</text>')
        # 12/13 (user): ASE's share shows with the bars where Xintec has no slice yet (2026E-27E); 2028E-29E with Xintec on click 2
        o.append(brace_share(cx[k] + bw / 2 + 10, sy(inh[k] + ase[k]), sy(inh[k]), ase[k] / total[k],
                             2 if xv else 1, .2 + k * .05 if xv else .7 + k * .05))
    # step 3: ASE wafers keep growing, 2027E -> 2028E -> 2029E
    ya = sy(150)   # low, beside the in-house segments, clear of the share braces
    for k in (1, 2):
        g = ase[k + 1] / ase[k] - 1
        xm = (cx[k] + cx[k + 1]) / 2
        o.append(f'<line class="anno-line" data-step="3" data-fx="draw" marker-end="url(#arw)" x1="{cx[k] + bw / 2 + 12:.1f}" x2="{cx[k + 1] - bw / 2 - 12:.1f}" y1="{ya:.1f}" y2="{ya:.1f}"/>')
        o.append(f'<text class="anno-big" data-step="3" data-fx="pop" data-delay=".4" x="{xm:.1f}" y="{ya - 18:.1f}" text-anchor="middle">+{g * 100:.0f}%</text>')
    xg = (cx[0] + cx[1]) / 2   # in the empty gap before the first arrow
    o.append(f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay="0" x="{xg:.1f}" y="{ya - 30:.1f}" text-anchor="middle">ASE</text>'
             f'<text class="anno-sub" data-step="3" data-fx="fade" data-delay="0" x="{xg:.1f}" y="{ya:.1f}" text-anchor="middle">wafers</text>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>ASE WoS</span>'
              '<span><i style="background:var(--c3)"></i>Xintec (TSMC group)</span>'
              '<span><i style="background:var(--muted)"></i>TSMC in-house</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 5-2 peer screen (TrendForce top six; revenue = 1-3Q26 actuals)
# ASE ATM: model Sales-buildup BP19:BR19 / quarterly FX BP102:BR102; LEAP: BP8:BR8 / same FX.
# Peers: 3711_同業營收預測.xlsx 輸入 D5:D8 (RMB / 7.129, NT$ / 31.167, the FX the model uses for 2026E peers); Amkor C13:C15.
PEERS = [  # name, 1-3Q26 revenue US$bn, verdict, description (two lines of (text, bold) parts), step (0 = always shown)
    ("ASE (ATM)", 12.2, "Benchmark", ([("TSMC WoS + full-process", 1)], [("LEAP US$2.8bn in 1–3Q26", 0)]), 0),
    ("Amkor", 5.6, "Main rival", ([("In TSMC 3DFabric", 1), ("; 2.5D for 11 customers", 0)], [("US plant from 2028", 0)]), 5),
    ("JCET", 4.3, "Different customers", ([("2.5D ramping, but ", 0), ("no TSMC orders disclosed", 1)], [("growth is domestic", 0)]), 2),
    ("TFME", 3.5, "Different product", ([("Packages for AMD, but", 0)], [("no 2.5D disclosed", 1)]), 3),
    ("Huatian", 2.4, "Domestic market", ([("63.5% of sales in China", 1)], [("mostly local customers", 0)]), 1),
    ("Powertech", 2.2, "Different track", ([("Memory ~48% of sales", 1)], [("panel-level fan-out only from 2027", 0)]), 4),
]


def peer_chart():
    """12/10: back to two clicks per peer, one peer at a time (user presents them one by one).
    First click: what the company does; second: strike (or navy for Amkor) and verdict."""
    o = svg_open("TrendForce top six OSATs by 1-3Q26 revenue, screened one by one against ASE's AI packaging")
    xn, xb, xd, xv = 24, 190, 700, 1250   # name, bar start, description, verdict
    scale = 400 / PEERS[0][1]
    y0, rh, bh = 62, 80, 40
    t_verdict = .2                       # verdict appears this long after the strike starts (12/20, user: faster)
    o.append(f'<text class="colhead" x="{xb}" y="44">1–3Q26 revenue, US$bn</text>'
             f'<text class="colhead" x="{xd}" y="44">What it does</text>'
             f'<text class="colhead" x="{xv}" y="44">Verdict</text>')
    for k, (name, rev, verdict, desc, step) in enumerate(PEERS):
        yt = y0 + k * rh
        yc = yt + rh / 2
        w = rev * scale
        ase, rival = step == 0, step == 5
        s1, s2 = 2 * step - 1, 2 * step   # click 1: what it does; click 2: strike (or navy) + verdict
        out = not ase and not rival
        if k:
            o.append(f'<line class="divider-line" x1="0" x2="1600" y1="{yt:.0f}" y2="{yt:.0f}"/>')
        if rival:
            o.append(f'<rect class="ps-zone-rival" data-step="{s2}" data-fx="fade" data-dur=".3" x="2" y="{yt + 3:.0f}" width="1596" height="{rh - 6}" rx="10"/>')
        o.append(f'<text class="pt-name{" lab-ase" if ase else ""}" x="{xn}" y="{yc + 9:.0f}">{name}</text>')
        o.append(f'<rect class="seg {"c1" if ase else "p1"}" x="{xb}" y="{yc - bh / 2:.0f}" width="{w:.1f}" height="{bh}"><title>{name}: US${rev:.1f}bn</title></rect>')
        o.append(f'<text class="mval" x="{xb + w + 14:.1f}" y="{yc + 9:.0f}">{rev:.1f}</text>')
        if rival:
            o.append(f'<rect class="seg ps-rival" data-step="{s2}" data-fx="fade" data-dur=".3" x="{xb}" y="{yc - bh / 2:.0f}" width="{w:.1f}" height="{bh}"/>')
        if out:   # beat 2: fade name, bar and value, grey the bar, draw a line through them
            xe = xb + w + 80
            o.append(f'<g data-step="{s2}" data-fx="fade" data-dur=".3">'
                     f'<rect class="seg p4" x="{xb}" y="{yc - bh / 2:.0f}" width="{w:.1f}" height="{bh}"/>'
                     f'<rect class="ps-veil" x="0" y="{yt + 1:.0f}" width="{xe + 10:.0f}" height="{rh - 2}"/></g>')
            # 12/09 polish: the strike runs through the name only, thinner, so name and value stay readable
            o.append(f'<line class="ps-strike" data-step="{s2}" data-fx="draw" data-delay="0" data-dur=".25" x1="{xn - 4}" x2="{xn + len(name) * 14 + 2:.0f}" y1="{yc + 1:.0f}" y2="{yc + 1:.0f}"/>')
        # beat 1: what it does
        lines = ''.join(f'<text class="ps-reason" x="{xd}" y="{yc + dy:.0f}">'
                        + ''.join(f'<tspan class="ps-key">{t}</tspan>' if b else t for t, b in parts) + '</text>'
                        for dy, parts in zip((-6, 24), desc))
        # beat 3: verdict in its own column
        vcls = "ps-verdict " + ("ps-ase" if ase else "ps-main" if rival else "ps-out")
        verd = f'<text class="{vcls}" x="{xv}" y="{yc + 9:.0f}">{verdict}</text>'
        if ase:
            o.append(lines + verd)
        else:
            o.append(f'<g data-step="{s1}" data-fx="rise" data-dur=".3">{lines}</g>')
            o.append(f'<g data-step="{s2}" data-fx="{"pop" if rival else "rise"}" data-delay="{.15 if rival else t_verdict}" data-dur=".3">{verd}</g>')
    o.append('</svg>')
    return '\n'.join(o), ''


# ------------------------------------------------------------------ 5-3 threat map
def threat_chart():
    """12/10 (user): one row per threat, in speaking order; the dot marks when it starts and the line runs on from there.
    Amkor comes last and is framed as on 5-2; orange = Xintec as on 4-1; the hollow dot is not competition."""
    o = svg_open("Threats to ASE by timing and impact")
    o.append('<defs><linearGradient id="th-fade" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#425466"/>'
             '<stop offset=".3" stop-color="#425466"/><stop offset="1" stop-color="#425466" stop-opacity="0"/></linearGradient></defs>')
    xt, xa, x1, y0, rh = 180, 800, 1580, 64, 128
    cw = (x1 - xa) / 4
    X = lambda t: xa + (t - 2027) * cw   # calendar time: 2028.0 = start of 2028
    o.append(f'<text class="axis-title" x="20" y="44">Impact on ASE</text>'
             f'<text class="axis-title" x="{x1}" y="8" text-anchor="end">When it could bite →</text>')
    for k, c in enumerate(("2027", "2028", "2029", "2030+")):
        o.append(f'<text class="axis th-yr" x="{xa + (k + .5) * cw:.1f}" y="44" text-anchor="middle">{c}</text>')
    for k in range(5):
        o.append(f'<line class="gridline" x1="{xa + k * cw:.1f}" x2="{xa + k * cw:.1f}" y1="{y0}" y2="{y0 + 4 * rh}"/>'
                 f'<line class="gridline th-row" x1="0" x2="1600" y1="{y0 + k * rh}" y2="{y0 + k * rh}"/>')
    # 12/13 (user): rows sorted from least to most severe; rough levels only; demand is sized in Risk 7-5.
    rows = [
        ("Low", 2028.0, "Xintec enters TSMC WoS", [], "var(--c3)"),
        ("Low", 2030.0, "Shift to SoIC 3D stacking", [], "#64748b"),
        ("Medium", 2028.9, "Amkor matches ASE's AI capacity", [], "var(--text-1)"),
        ("High", 2028.0, "Data-centre demand slows", [], "hollow"),
    ]
    for k, (impact, t, name, sub, col) in enumerate(rows):
        y, st, rival, hollow = y0 + k * rh, k + 1, name.startswith("Amkor"), col == "hollow"
        yc, xs = y + rh / 2, X(t) + (16 if t == int(t) else 0)   # a threat that starts with the year sits just inside its column
        if rival:
            # 12/13 (user): the Amkor frame comes last (click 5), after all four rows are on
            o.append(f'<g data-step="{len(rows) + 1}" data-fx="fade" data-delay="0"><rect class="th-box" x="3" y="{y + 5}" width="1594" height="{rh - 10}" rx="12"/></g>')
        y1 = yc - 6 - (len(sub) - 1) * 16 if sub else yc + 9   # 12/13 (user): names only, no sub-lines
        imp = impact.split("|")   # a label too wide for the column takes two lines
        hi = " hi" if impact in ("Medium", "High") else ""
        imp = (f'<text class="th-imp" x="20" y="{yc - 6:.0f}">{imp[0]}</text><text class="th-imp" x="20" y="{yc + 24:.0f}">{imp[1]}</text>'
               if len(imp) == 2 else f'<text class="th-imp{hi}" x="20" y="{yc + 9:.0f}">{impact}</text>')
        g = (imp +
             f'<text class="th-name{" main" if rival else ""}" x="{xt}" y="{y1:.0f}">{name}</text>')
        for q, ln in enumerate(sub):
            g += f'<text class="th-sub" x="{xt}" y="{y1 + 36 + q * 31:.0f}">{ln}</text>'
        o.append(f'<g data-step="{st}" data-fx="fade" data-delay="0">{g}</g>')
        o.append(f'<rect data-step="{st}" data-fx="grow-x" data-delay=".3" x="{xs:.1f}" y="{yc - 4:.1f}" width="{x1 - xs:.1f}" height="8" rx="4" style="fill:{"url(#th-fade)" if hollow else col}"/>')
        dot = "fill:#fff;stroke:#425466;stroke-width:4" if hollow else f"fill:{col}"
        o.append(f'<circle data-step="{st}" data-fx="fade" data-delay=".15" cx="{xs:.1f}" cy="{yc:.1f}" r="16" style="{dot}"/>')
    o.append('</svg>')
    return chr(10).join(o), ''


# ------------------------------------------------------------------ 5-1 global OSAT share, 2023-2028E (100% stacked, as in the model)
SHARE_YEARS = ["2023", "2024", "2025", "2026E", "2027E", "2028E"]
# Market share rows 59-68 (% of global OSAT); rows 63-67 folded into one segment, as the model chart's small slices are unreadable on a slide
SHARE_STACK = [
    ("ASE", [25.04, 23.85, 25.48, 29.06, 34.03, 36.29], "c1"),
    ("Amkor", [16.18, 15.01, 13.81, 12.19, 10.84, 9.90], "p1"),
    ("JCET", [10.43, 11.88, 11.23, 9.54, 8.49, 8.08], "p2"),
    ("TFME", [7.83, 7.89, 8.07, 7.852, 7.37, 7.21], "p3"),
    ("Rest of top 10", [15.78, 16.04, 16.04, 17.19, 16.80, 16.82], "p4"),   # PTI, Huatian, Hana Micron, KYEC, ChipMOS
    ("Outside top 10", [24.74, 25.33, 25.38, 24.16, 22.47, 21.70], "p5"),
]


def share_chart():
    o = svg_open("Share of global OSAT market by company, 2023 to 2028E")
    x0, x1, y0, ymax = 70, 1450, 40, 100   # 12/08: widened from 1210 (bw 124) to fill the card
    n = len(SHARE_YEARS)
    gap = (x1 - x0) / n
    bw = 140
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
        o.append(f'<g data-step="1" data-fx="grow-y" data-dur=".45" data-delay="{k * .05:.2f}">')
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
        o.append(f'<text class="lab{" lab-main" if cls == "c1" else ""}" data-step="1" data-fx="fade" data-delay=".5" '
                 f'x="{cx[-1] + bw / 2 + 38:.1f}" y="{sy(base + v / 2) + 7:.1f}">{name}</text>')
        if v < vals[2]:   # 12/10: last click, red down arrow beside every name that loses share 2025 to 2028E (user)
            ax, ay = cx[-1] + bw / 2 + 21, sy(base + v / 2)
            o.append(f'<g data-step="4" data-fx="fade"><path d="M{ax:.1f} {ay - 11:.1f}V{ay + 10:.1f}M{ax - 8:.1f} {ay + 2:.1f}L{ax:.1f} {ay + 11:.1f}L{ax + 8:.1f} {ay + 2:.1f}" '
                     f'fill="none" stroke="#b91c1c" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></g>')
        base += v
    # step 2: ASE share in every bar
    ase = SHARE_STACK[0][1]
    for k, v in enumerate(ase):
        o.append(f'<text class="seg-val on-dark" data-step="2" data-fx="pop" data-delay="{k * .05:.2f}" x="{cx[k]:.1f}" '
                 f'y="{sy(v / 2) + 9:.1f}" text-anchor="middle">{v:.1f}%</text>')
    # step 3: Amkor's share only (12/10: the talk is about ASE and Amkor; the other peers get the down arrows)
    for k in range(n):
        base = ase[k]
        for name, vals, cls in SHARE_STACK[1:]:
            v = vals[k]
            if name != "Amkor":
                base += v
                continue
            dark = cls in ("p1", "p2")
            o.append(f'<text class="seg-pct{" on-dark" if dark else ""}" data-step="3" data-fx="fade" data-delay="{k * .05:.2f}" '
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



# ---------------------------------------------------------------- 12/10: company logo (cover + dividers, user)
# assets/ase-sun.svg: ASE Holdings sun symbol, official paths and colours (aseglobal.com), vector
def ase_logo(animate=False):
    fx = ' data-step="0" data-fx="fade" data-delay=".2"' if animate else ''
    src = 'ase-sun' if animate else 'ase-sun-white'   # cover: colour; dividers: official white version as a watermark on navy
    return f'<img class="ase-logo"{fx} src="assets/{src}.svg" alt="ASE Holdings">'


def divider(num, kicker, title, lede, stat_html, notes, art=True):
    # 12/09: no section number on dividers (user); num stays in data-title for the outline
    # 12/09 polish: when the kicker only repeats the title (02 Company overview), show the title alone
    return f'''
<section class="slide s-divider" data-title="{num} · {kicker}">
  <div class="dv no-num">
    <div>
      {'' if kicker.lower() == re.sub(r'<[^>]+>', ' ', title).strip().lower() else f'<p class="kicker dv-thesis" data-step="0" data-fx="fade">{kicker}</p>'}
      <h1 class="h1" data-step="0" data-fx="rise" data-delay=".15">{title}</h1>
      {stat_html}
    </div>
  </div>
  {ase_logo() if art else ''}
  <div class="notes">{notes or (f'<p>{lede}</p>' if lede else '')}</div>
</section>'''


def cover():
    # 12/09 cover: company only; the rating and target are revealed on 01 Conclusion (no repeat). Team names left for the group
    return f'''
<section class="slide s-divider s-cover" data-title="00 · Cover">
  <div class="cv">
    <h1 class="cv-name" data-step="0" data-fx="rise">ASE Technology</h1>
    <p class="cv-tick" data-step="0" data-fx="fade" data-delay=".1">3711 TT · Taiwan · Semiconductor packaging &amp; test</p>
  </div>
  <div class="cv-foot">
    <span>Group 2 · Equity research analyst training · NCU · December 2026</span>
  </div>
  {ase_logo(animate=True)}
  <div class="notes"><p>Good afternoon. Our company is ASE Technology, ticker 3711, the world's largest outsourced semiconductor packaging and test company. Let us start with our conclusion.</p></div>
</section>'''


def placeholder(num, kicker, title, note):
    # 12/09: content-page layout (Navy header + empty card), so a to-do page no longer looks like a section divider
    return f'''
<section class="slide s-chart s-full s-todo-page" data-title="{num} · {kicker}">
  <div class="top"><span class="kicker">{kicker.split(' · ')[-1]}</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h2 class="h2 action" data-step="0" data-fx="rise">{title}</h2>
  <figure class="fig todo-card">{f'<p class="lede">{note}</p>' if note else ''}<span class="todo-tag">To be completed by ____</span></figure>
  <div class="notes">Placeholder. See Outline.md for the draft content of this section.</div>
</section>'''


def build():
    share_svg, share_leg = share_chart()
    sens_svg, sens_leg = full_sens_chart()
    xin_svg, xin_leg = xintec_chart()
    thr_svg, _ = threat_chart()
    peer_svg, _ = peer_chart()
    K1, K2, K3 = "Key point 1 · Economics", "Investment thesis 2 · LEAP sustainability", "Investment thesis 3 · Competitors"
    thesis2_title = "WoS outsourcing and full-process support continued LEAP growth"
    thesis3_title = "ASE is pulling away from peers"
    S = [cover()]
    # Section 01 follows Outline.md (2026/12/06 evening; 02-03 adapt the supplied English PPTX): BUY at NT$579, TP NT$657; thesis = "new capacity earns ~18%, the price implies 16.4%"
    S.append(conclusion.build_slide())
    # 12/09 (user): 1-2 Market consensus moved to the end, next to 09 (now 9-2, consensus_slide below)
    _, _, dur = company_economics.build_sections(chart_slide, divider, COWOS_ASE)
    company_html, economics_html, appendix_native = thesis_native.build_sections(chart_slide, divider)
    S.extend([company_html, economics_html])
    S.append(divider("04", K2, thesis2_title,
                     "",   # 12/08: no lede on thesis dividers, the title carries it
                     '',
                     ""))  # notes: script_edit.md
    gap_slide = chart_slide("A-3 Full-process sensitivity", "Appendix", f"NT${PRICE} assumes full-process misses guidance; at our US$3.9bn it is worth NT$657",
                         "Target price (NT$) against 2028E full-process revenue (US$bn); each dot is the model recalculated", sens_svg, sens_leg,
                         "Source: team model recalculated in Excel (12/07), only Sales-buildup CU167 (2028E full-process shipment factor) changed; target = Valuation J94 (EV/IC-ROIC). The NT$579 point is solved in the model. US$ at NT$31.96.",
                         "Backup for Q&A, if asked how much of the target rests on full-process. Each dot is our model recalculated with only the 2028 full-process volume changed; the line is the target price it gives. "
                         "Click one: today's price, 579 Taiwan dollars, implies only about 1.5 billion dollars of full-process in 2028. "
                         "Click two: management guides over 1 billion in 2027. If that simply doubles to about 2 billion in 2028, the model still gives 595, about 3 percent above today's price, so the downside on this driver is limited. "
                         "Click three: our forecast, about 3.9 billion, is worth 657, about 13 percent upside. Below about 3.3 billion the upside falls to about 10 percent, and we would move to hold.")
    S.append(chart_slide("4-1 Xintec", K2, f"In our model ASE's wafers still grow through 2029E, even as Xintec reaches ~{COWOS_29['xintec'] / COWOS_29['total'] * 100:.0f}%",
                         "TSMC CoWoS back-end by supplier, '000 wafers", xin_svg, xin_leg,
                         "Source: team model (Sales-buildup rows 66, 77, 80, 83, 85–87); 2026E total from Fubon, 2027E from Morgan Stanley (10/30), 2028E from Morgan Stanley year-end capacity (200→260 kwpm), 2029E = 260 kwpm × 12 (model column CV, beyond the valuation year); Xintec capacity (40→50 kwpm) is a single US-broker estimate. ASE CFO: Xintec will not change share materially (3Q26 call).",
                         ""))  # notes: script_edit.md
    S.append(dur["full"])   # 4-2 Full-process customers (company_economics.py)
    S.append(divider("05", K3, thesis3_title,
                     "",
                     '',
                     ""))  # notes: script_edit.md
    S.append(chart_slide("5-1 Market share", K3, "Flat at ~25% through 2025, ASE gains 11 pp of global OSAT share by 2028E",
                         "Share of global OSAT market by company, % (bars sum to 100%)", share_svg, share_leg,
                         "Source: team model (Market share rows 59–68); Gartner (outsourced OSAT, 2023–24); 2025 extrapolated; 2026E+ = ASE ATM + 9 listed top-10 peers + others (team estimates). Rest of top 10 = PTI, Huatian, Hana Micron, KYEC, ChipMOS.",
                         ""))  # notes: script_edit.md
    S.append(chart_slide("5-2 Peer screen", K3, "Among the top six OSATs, Amkor looks like the only head-on rival for ASE's AI work",
                         "TrendForce top six OSATs: revenue, and whether each meets ASE in AI packaging", peer_svg, "",
                         "Source: 1–3Q26 revenue: ASE ATM from team model (Sales-buildup rows 19 and 8 at quarterly FX); peers from company 3Q26 reports (RMB 7.129, NT$ 31.167 per US$, as in the team model); Amkor 10-K and investor day; JCET 2025 annual report p.11–16; TFME 2025 annual report p.14–22; Huatian 2025 annual report; Powertech 3Q26 call (product mix; panel-level fan-out volume target 2027); TSMC 3DFabric Alliance list. Verdicts are the team's judgement.",
                         ""))  # notes: script_edit.md
    S.append(chart_slide("5-3 Threats", K3, "No threat hits before 2028; ASE's answer to Amkor is to stay ahead on capacity",
                         "Threats by timing and impact on ASE: competition, plus data-centre demand", thr_svg, "",
                         "Source: ASE 3Q26 call (p.21–22); GF Securities (Amkor vs. ASE CoWoS-class capacity, 4Q27–4Q28); Amkor investor day; broker reports. Demand: ASE 3Q26 call (p.11, 2027 demand above capacity); Fubon 2027 outlook; team model (TSMC CoWoS held, capacity-constrained); price impact in the Risk section. Placement is the team's judgement.",
                         ""))  # notes: script_edit.md
    gov_html, val_html = gov_val.build_sections(chart_slide, divider)   # sections 06-07: see gov_val.py
    S.append(gov_html)
    S.append(val_html)
    # Demand-slowdown risk now sits on 5-3 Threats (click 4, 12/08). Backup numbers for Q&A:
    #   Base case: a data-center slowdown does not touch TSMC CoWoS / ASE oS (Sales-buildup CU161 = 1);
    #   2028E full-process already takes 5% off (CU167 = 0.95). Target price, Excel recalculation on a model copy (Valuation J94):
    #     base 656.8 (+13.4%) | full-process x0.9 649.7 (+12.2%) | ASE oS x0.9 632.0 (+9.1%, hold)
    #   12/08: sensitivity now holds TSMC CoWoS / ASE oS (capacity-constrained) and flexes full-process x mainstream ATM
    #     (sheet 'sensative analyst'): mainstream ATM -5% alone -> 631.6 (+9.1%, hold); each -5% ATM ~ -NT$25, each -5% FP ~ -NT$6.
    #     oS and full-process both x0.9 624.9 (+7.9%) | 2028E full-process ~US$3.3bn (CU167 0.80) 635.6 (+9.8%, hold)
    S.append(divider("08", "Risk", "A 2023-style downturn is the risk to our target", "", "", ""))
    S.append(gov_val.risk_slide(chart_slide))   # 8-1 risk (was 7-5): 2023 stress test (gov_val.py, 12/08)
    S.append(gov_val.conclusion_slide(chart_slide))   # 08 back to conclusion (gov_val.py; triggers and prices kept from the former placeholder, 12/08)
    S.append(divider("A", "Appendix", "Backup for Q&A: build-up, sensitivity, valuation history", "", "", ""))
    # 12/09 (user): appendix pages are for Q&A look-up, so every element shows on entry, no clicks
    def flat(h):
        h = re.sub(r'data-step="\d+"', 'data-step="0"', h)
        # no clicks any more, so drop the "Click one: / Click two: ..." cues from the notes (user OK, 12/09)
        return re.sub(r'Click (?:one|two|three|four|five|six): (\w)', lambda m: m.group(1).upper(), h)
    ce = lambda *a: flat(chart_slide(*a).replace('class="slide s-chart s-full"', 'class="slide s-chart s-full ce-slide"', 1))
    appendix_slides = [
        *(flat(slide) for slide in fin_statements_appendix.build_slides(chart_slide)),
        *(flat(slide) for slide in gov_val.appendix_slides(chart_slide)),
        *appendix_native,
        annual_revenue_appendix.build_slide(chart_slide),
        non_leap_appendix.build_slide(chart_slide),
        flat(consensus_slide()),
        *lin_appendix.build_slides(ce),
    ]
    appendix_order = (
        'A-1', 'A-2', 'A-3', 'A-16', 'A-17',      # Financial statements, expansion and margins
        'A-9', 'A-10', 'A-8',                    # WoS and Full Process volumes, then LEAP revenue
        'A-21', 'A-11', 'A-12', 'A-14', 'A-13',  # Technology, business drivers and revenue mix
        'A-18', 'A-19', 'A-20', 'A-22',          # Competition
        'A-4', 'A-7', 'A-15',                    # Valuation
        'A-6', 'A-5', 'A-5b',                    # Risk
    )
    appendix_by_id = {
        re.search(r'data-title="(A-\d+[a-z]?) ', slide).group(1): slide
        for slide in appendix_slides
    }
    assert len(appendix_slides) == len(appendix_by_id) == len(appendix_order)
    assert set(appendix_by_id) == set(appendix_order)
    S.extend(appendix_by_id[slide_id] for slide_id in appendix_order)
    return play_first_on_entry('\n'.join(S))


# ---------------------------------------------------------------- 12/10: slides that opened as an empty card play their first click on entry (user)
PLAY_FIRST = ('2-1 ', '3-2 ', '3-4 ', '3-5 ', '3-7 ', '3-8 ',
              '4-2 ', '7-2 ', '7-4 ', '8-1 ', '09 ')
CLICKS = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']


def play_first_on_entry(html):
    def one(sl):
        t = re.search(r'data-title="([^"]*)"', sl)
        if not t or not t.group(1).startswith(PLAY_FIRST):
            return sl
        sl = re.sub(r'data-step="(\d+)"', lambda m: f'data-step="{max(0, int(m.group(1)) - 1)}"', sl)
        sl = re.sub(r'Click one: (\w)', lambda m: m.group(1).upper(), sl)   # the cue goes, later cues count from one
        return re.sub(r'Click (' + '|'.join(CLICKS[1:]) + r')\b', lambda m: 'Click ' + CLICKS[CLICKS.index(m.group(1)) - 1], sl)
    return ''.join(one(sl) for sl in re.split(r'(?=<section class="slide)', html))


# ------------------------------------------------------------------ 9-2 market consensus (12/09, user request)
# Only reports from around the 3Q26 results (Oct 2026), user 12/09. Dropped as out of date: Capital 9/23 (862), SinoPac 7/31 (755),
# KGI 7/30 (700). CTBC 10/30 is a results note with no rating or target. No other broker targets in the folder.
# Team row = _build/data/conclusion_source.json (same numbers as 01 Conclusion).
BROKERS = [  # house, date, rating, TP, rev26, rev27 (NT$bn), eps26, eps27, gm27 (%), method
    ("Yuanta",       "29 Oct", "Buy",         900, 871.0, 1080.3, 21.38, 35.85, 25.1, "25x 2027F EPS"),
    ("Fubon",        "30 Oct", "Buy",         820, 869.6, 1096.5, 20.88, 34.63, None, "24x target P/E"),
    ("GF Securities","20 Oct", "Buy",         843, 861.6, 1149.2, 19.74, 33.73, 25.3, "25x 2027E EPS"),
]


def consensus_slide():
    import statistics as st
    import conclusion as cn
    D = cn.DATA
    price = D["current_price_ntd"]
    ch = {c["key"]: c["values"] for c in D["charts"]}
    f = lambda v, d=1: "—" if v is None else f"{v + 1e-9:,.{d}f}"   # half-up, so 30.25 shows 30.3 as in the report
    up = lambda tp: f"+{(tp / price - 1) * 100:.0f}%"
    med = lambda k: st.median([b[k] for b in BROKERS if b[k] is not None])
    head = ("", "Date", "Rating", "Target (NT$)", f"vs. NT${price}", "Revenue 26E", "Revenue 27E", "EPS 26E", "EPS 27E", "GM 27E", "Valuation")
    def row(cells, cls, step, delay=0):
        tds = ''.join(f'<td class="{"" if k in (0, 1, 2, 10) else "num"}">{c}</td>' for k, c in enumerate(cells))
        return f'<tr class="{cls}" data-step="{step}" data-fx="fade" data-delay="{delay:.2f}">{tds}</tr>'
    ours = row(("Our estimate", D["share_price_as_of"].rsplit(" ", 1)[0], D["rating"].title(), f'{D["target_price_ntd"]}',
                up(D["target_price_ntd"]), f(ch["revenue"][2], 0), f(ch["revenue"][3], 0), f(ch["eps"][2]), f(ch["eps"][3]),
                f'{ch["gross_margin"][3]:.1f}%', "EV/IC vs. ROIC"), "ours", 0)
    brk = ''.join(row((h, d, r, f"{tp}", up(tp), f(r6, 0), f(r7, 0), f(e6), f(e7), "—" if g is None else f"{g:.1f}%", m), "", 1, k * .06)
                  for k, (h, d, r, tp, r6, r7, e6, e7, g, m) in enumerate(BROKERS))
    tpm = med(3)
    medr = row(("Broker median", "", f"{len(BROKERS)} of {len(BROKERS)} Buy", f"{tpm:.0f}", up(tpm), f(med(4), 0), f(med(5), 0), f(med(6)), f(med(7)),
                f"{med(8):.1f}%", "P/E based"), "med", 2)
    cols = ''.join(f'<col style="width:{w}%">' for w in (13, 7, 9, 9, 8, 9, 9, 7, 7, 7, 15))
    th = ''.join(f'<th class="{"" if k in (0, 1, 2, 10) else "num"}">{h}</th>' for k, h in enumerate(head))
    tbl = (f'<div class="nt-wrap cs-wrap"><table class="nt-table cs-table"><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead>'
           f'<tbody>{ours}<tr class="gap"><td colspan="11"></td></tr>{brk}{medr}</tbody></table></div>')
    # 12/09: say why we sit below the street, under the table (same click as the median)
    pes = [b[3] / b[7] for b in BROKERS]
    tbl += (f'<p class="cs-take" data-step="2" data-fx="rise" data-delay=".4">Our 2027E EPS (NT${f(ch["eps"][3])}) is in line with the '
            f'broker median (NT${f(med(7))}); the gap is the method: brokers put {min(pes):.0f}–{max(pes):.0f}× on 2027E EPS, '
            f'we value invested capital against its return (EV/IC vs. ROIC).</p>')
    return chart_slide(
        "A-15 Market consensus", "Appendix",
        f"Our NT${D['target_price_ntd']} target sits below every broker (NT${min(b[3] for b in BROKERS)}–{max(b[3] for b in BROKERS)})",
        "Our target and estimates vs. broker reports from the 3Q26 results · revenue NT$bn, EPS NT$, GM = consolidated gross margin",
        tbl, "",
        f"Source: team model (01 Conclusion); broker reports around the 3Q26 results: Yuanta 29 Oct 2026, Fubon 30 Oct 2026, GF Securities 20 Oct 2026. Upside vs. NT${price} on {D['share_price_as_of']}. "
        "Fubon does not show gross margin. EPS: ours and Fubon fully diluted; Yuanta and GF as reported, on fewer shares.",
        f"Here is where we sit against the street. Our target is {D['target_price_ntd']}, {(D['target_price_ntd'] / price - 1) * 100:.0f} percent upside. "
        f"Click one: the three brokers that updated after the third-quarter results all rate ASE a buy, with targets from {min(b[3] for b in BROKERS)} to {max(b[3] for b in BROKERS)}. "
        f"Click two: the median target is about {tpm:.0f}. Our earnings are close to theirs, about {f(ch['eps'][3])} dollars of 2027 EPS against a median of {f(med(7))}; "
        f"the gap is the method. They put about {min(pes):.0f} to {max(pes):.0f} times on 2027 earnings; we value the capital ASE invests against the return it earns.")

EXTRA_CSS = """
:root{--text-3:#5f7086;--grid:color-mix(in srgb,#8898aa 35%,transparent)}   /* 12/10: grey labels were 2.9:1 on white, now 5:1; gridlines stay light */
.s-full .fig > svg{margin-top:auto;margin-bottom:auto}
:root{--c3:#b45309}   /* 12/09: one orange for the whole deck (overrides the J+ sample palette) */
.nt-table.cs-table{font-size:24px}.nt-table.cs-table td,.nt-table.cs-table th{padding:17px 10px}
.fig:has(> .cs-wrap){justify-content:center}
.cs-take{margin:30px 0 0;padding:18px 24px;background:#e3ebf8;border:1.5px solid #b7c9ea;border-radius:8px;font-size:26px;font-weight:600;color:var(--text-1);line-height:1.4}
.cs-table tr.ours td{font-weight:700;color:var(--c1);background:rgba(37,99,235,.07)}
.cs-table tr.gap td{padding:4px;border:0;background:none}
.cs-table tr.med td{font-weight:700;border-top:2px solid var(--text-1)}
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
.fig svg .pt.c2{fill:var(--c2)}.fig svg .pt.navy{fill:var(--text-1)}.fig svg .sens-line{fill:none;stroke:var(--c2);stroke-width:4}.fig svg .sens-dot{fill:var(--c2)}.fig svg .pt.c3{fill:var(--c3)}.fig svg .pt.c4{fill:var(--c4)}
.fig svg .pt-name{font-size:24px;font-weight:700;fill:var(--text-1)}
.fig svg .pt-name.lab-ase{fill:var(--c1)}.fig svg .veil{fill:#fff;fill-opacity:.72}
.fig svg .pt-sub{font-size:19px;fill:var(--text-2)}
.s-todo .dv-num{color:#1d4ed8!important}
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
.fig svg .share-br tspan.anno-sub{font-weight:400;fill:var(--text-2);letter-spacing:0}.fig svg .share-br.xin{fill:#b45309}.fig svg .seg-val.in-xin{font-size:20px;fill:#fff}.fig svg .share-br.grey{fill:var(--text-2)}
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
.fig svg .pt.rival{fill:var(--accent)}.fig svg .pt.hollow{fill:#fff;stroke:var(--text-2);stroke-width:4}
.fig svg .th-imp{font-size:27px;font-weight:600;fill:var(--text-1)}.fig svg .th-name{font-size:27px;font-weight:700;fill:var(--text-1)}.fig svg .th-name.main{font-size:28px;font-weight:800}.fig svg .th-sub{font-size:24px;fill:var(--text-2)}.s-full .fig svg .th-yr{font-size:24px;font-weight:600;fill:var(--text-2)}
.fig svg .th-box{fill:#eef2f7;stroke:var(--accent);stroke-width:2.5}.fig svg .pt-name.th-main{fill:var(--accent);font-size:27px;font-weight:800}
.fig svg .th-lab{paint-order:stroke;stroke:#fff;stroke-width:10px;stroke-linejoin:round}
.fig svg .ps-verdict{font-size:24px;font-weight:700;fill:var(--text-1)}.fig svg .ps-verdict.ps-ase{fill:var(--c1)}.fig svg .ps-verdict.ps-main{fill:var(--accent);font-size:30px;font-weight:800}
.fig svg .ps-zone-rival{fill:color-mix(in srgb,var(--accent) 9%,transparent);stroke:var(--accent);stroke-width:2.5}
.fig svg .ps-verdict.ps-out{fill:#b42318}.fig svg .ps-tag{font-size:19px;font-weight:800;letter-spacing:.1em;fill:#b42318}
.fig svg .ps-reason{font-size:22px;fill:var(--text-2)}.fig svg .ps-key{font-weight:700;fill:var(--text-1)}
.fig svg .seg.ps-rival{fill:var(--accent)}.fig svg .ps-veil{fill:#fff;fill-opacity:.35}
.fig svg .ps-strike{stroke:#b42318;stroke-width:2.5;stroke-linecap:round}
.s-full .fig svg .guide-lab{font-size:22px}
.s-divider .dv-stat .cap{font-size:28px}
/* one text column for every divider and placeholder, whatever the number's width */
.s-divider .dv{grid-template-columns:380px 1fr!important;gap:56px!important}
.s-divider .dv.no-num{grid-template-columns:1fr!important}.s-divider .dv.no-num .h1{max-width:1120px;text-wrap:balance}   /* 12/09: section numbers dropped from dividers (user) */
/* wafer art sits 100px lower so two-line titles (e.g. 04 '...to ASE', 02 'Overview') clear the rim */
.s-divider:not(.s-cover) .dv-art{bottom:-260px}
.s-divider .h1,.slide .action{text-wrap:balance}.s-divider .h1{letter-spacing:-.01em;line-height:1.12}
.s-divider .lede{text-wrap:pretty}
/* investment-thesis dividers: the thesis label is read from the back of the room, not a small kicker */
.s-divider .kicker.dv-thesis{font-size:46px;font-weight:800;letter-spacing:0;text-transform:none;color:var(--c1);margin:0 0 8px;line-height:1.15}
.s-todo .todo-tag,.s-todo-page .todo-tag{color:var(--text-2);border-color:var(--text-3)}
.s-todo-page .todo-card{flex:1;align-items:center;justify-content:center;gap:18px;background:var(--surface);border:2px dashed var(--border-strong);border-radius:12px}
.s-todo-page .todo-card .lede{font-size:26px;color:var(--text-2);margin:0}
.s-todo-page .todo-card .todo-tag{font-size:24px;padding:10px 22px;border:2px dashed var(--text-3);border-radius:8px}
/* cover: name, the call, one line of why; wafer art carries over from the dividers */
.s-cover{justify-content:center;padding-left:120px!important}
/* 12/10: slide change = quick fade, no sideways slide (user). The old slide stays opaque underneath until the new one
   has faded in, so the navigation bar does not flicker. */
.deck .slide,.deck .slide.is-prev,.deck .slide.is-active{transform:none}
.deck .slide{transition:opacity 0s linear .25s;background-color:var(--bg);isolation:isolate}
.deck .slide.is-active{transition:opacity .25s ease-out}
/* 12/10: timer (S) */
.deck-timer{position:fixed;right:1.1vw;bottom:1vw;z-index:30;display:flex;align-items:center;gap:.45em;padding:.3em .85em .3em .4em;border-radius:2em;background:rgba(255,255,255,.95);
  box-shadow:0 0 0 1px rgba(10,37,64,.1),0 2px 8px rgba(10,37,64,.16);color:#0a2540;font:700 1.05vw/1.3 Inter,sans-serif;font-variant-numeric:tabular-nums}
.deck-timer svg{width:1.4em;height:1.4em;transform:rotate(-90deg)}
.deck-timer circle{fill:none;stroke-width:5}
.deck-timer .dt-track{stroke:#dbe3ec}
.deck-timer .dt-arc{stroke:#0a2540;stroke-dasharray:100;stroke-dashoffset:100}
.deck-timer .dt-total{font-size:.76em;font-weight:500;color:#64748b}
.deck-timer.is-warn,.deck-timer.is-warn .dt-total{color:#b45309}
.deck-timer.is-warn .dt-arc{stroke:#b45309}
.deck-timer[hidden]{display:none}
@media print{.deck-timer{display:none}}
/* 12/10: section navigation */
.secnav{display:flex;gap:34px;font-size:20px;font-weight:600;line-height:1.2}
.secnav a{position:relative;color:var(--text-2);text-decoration:none;white-space:nowrap}
.secnav a:hover{color:var(--c1)}
.secnav a.on{color:var(--c1);font-weight:800}
.secnav a.on::after{content:"";position:absolute;left:0;right:0;bottom:-18px;height:8px;background:var(--c1)}
.s-divider .top{position:absolute;left:88px;right:88px;top:64px;z-index:3;margin:0;border-bottom-color:rgba(255,255,255,.25)!important}
.s-divider .secnav a{color:#9fb0c6}.s-divider .secnav a:hover{color:#fff}.s-divider .secnav a.on{color:#fff}.s-divider .secnav a.on::after{background:#9db9ff}
/* 12/10: dividers are full-bleed navy, white title, the ASE sun as a large faint watermark bleeding off the right */
.s-divider:not(.s-cover){background:var(--accent)!important;overflow:hidden}
.s-divider:not(.s-cover) .h1{color:#fff!important}.s-divider:not(.s-cover) .dv-thesis{color:#9db9ff!important;margin-bottom:18px}
.s-divider:not(.s-cover) .dv{position:relative;z-index:2}
.s-divider .ase-logo{position:absolute;right:-330px;top:20px;width:1040px;height:1040px;opacity:.1;z-index:1}
.s-cover .ase-logo{opacity:1;right:180px;top:calc(50% - 270px);width:540px;height:540px}
.s-cover .dv-art{display:block;right:-60px;bottom:auto;top:50%;transform:translateY(-50%);width:860px;height:860px}
.s-cover .cv{position:relative;z-index:2;max-width:1060px}
.s-cover .cv-name{font-size:150px;font-weight:800;line-height:.95;letter-spacing:-.04em;color:var(--text-1);margin:0}
.s-cover .cv-tick{font-size:30px;color:var(--text-2);margin:22px 0 0}
.s-cover .cv-tp{border-right:1px solid var(--border)}
.s-cover .cv-foot{position:absolute;left:120px;bottom:64px;display:flex;align-items:center;gap:32px;font-size:22px;color:var(--text-2);z-index:2}
.s-cover .cv-foot .todo-tag{margin:0;padding:6px 14px;border:2px dashed var(--text-3);color:var(--text-2)}
.s-todo .h1{font-size:64px!important;max-width:22ch}
"""


# ---------------------------------------------------------------- 12/10: section navigation on top of every slide (user)
NAV = ('Conclusion', 'Company overview', 'LEAP growth', 'LEAP sustainability', 'Competitors', 'Governance', 'Valuation', 'Risk', 'Appendix')


def add_nav(html):
    """Swap the top-left section label for a section bar with the current section lit; dividers get the same bar.
    Each entry links to the first slide of its section (#/n)."""
    parts = re.split(r'(?=<section class="slide)', html)
    slides = parts[1:]
    sec = []
    for sl in slides:
        kick = re.search(r'<div class="top"><span class="kicker">(.*?)</span>', sl)
        name = kick.group(1) if kick else re.search(r'data-title="([^"]*)"', sl).group(1)
        sec.append(next((n for n in NAV if n.lower() in name.lower()), None))
    missing = [k + 1 for k, n in enumerate(sec) if n is None and k]
    assert not missing, f'slides without a nav section: {missing}'
    first = {n: sec.index(n) + 1 for n in NAV}
    for k, (sl, cur) in enumerate(zip(slides, sec)):
        if cur is None:   # cover
            continue
        bar = '<nav class="secnav">' + ''.join(
            f'<a href="#/{first[n]}" tabindex="-1"{" class=on" if n == cur else ""}>{n}</a>' for n in NAV) + '</nav>'
        if '<div class="top">' in sl:
            sl = re.sub(r'(<div class="top">)<span class="kicker">.*?</span>', lambda m: m.group(1) + bar, sl, count=1)
        else:
            sl = re.sub(r'(<section [^>]*>)', lambda m: m.group(1) + '<div class="top">' + bar + '</div>', sl, count=1)
        parts[k + 1] = sl
    return ''.join(parts)


def page(body):
    body = add_nav(body)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ASE Technology (3711 TT) · Final presentation</title>
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/base.css">
<link rel="stylesheet" id="theme-link" href="assets/themes/corporate-clean.css">
<link rel="stylesheet" href="assets/deck.css">
<style>{STYLE_CSS}{EXTRA_CSS}{gov_val.EXTRA_CSS}{company_economics.EXTRA_CSS}{thesis_native.TABLE_CSS}{conclusion.EXTRA_CSS}{annual_revenue_appendix.STYLE_CSS}{fin_statements_appendix.FS_CSS}</style>
</head>
<body>
<div class="deck">
{body}
</div>
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/steps.js"></script>
<script src="assets/runtime.js"></script>
<script src="assets/cowos3d.js"></script>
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
    import script_edit  # noqa: E402  speaker notes edited directly in Slides/script_edit.md
    (ROOT / "index.html").write_text(script_edit.mark_cues(script_edit.apply(unique_marker_ids(page(build())))), encoding="utf-8")
    print("wrote index.html")
    import make_script  # noqa: E402  script.md from the speaker notes
    make_script.main()
