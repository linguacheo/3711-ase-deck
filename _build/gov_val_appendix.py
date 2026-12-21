"""Appendix A-4 to A-7 for the presenter's sections 07 / 7-5 (12/08): back-up slides for Q&A.

A-4  EV/IC ÷ ROIC: distribution by year (data/valuation_weekly.csv, 411 weeks, Jan 2019 - 4 Dec 2026)
A-5  8-1 stress test bridge, NT$657 -> NT$398 (12/15: lost sales at the model GM + 2023's 6.7 pp ATM margin drop on what is still sold) (same engine as the 7-5 grid: sensative analyst rows 117-146,
     Valuation J80-J93; mainstream ATM -15.3% YoY in 2028 = -26.5% vs. our 2028E, full-process 60% utilization = volume -33.9%)
A-6  2023 downturn: quarterly revenue and gross margin 1Q21-4Q24 (Model (C) rows 7, 11);
     ATM key-equipment utilization from ASE's 1Q23-4Q23 earnings calls
A-7  DCF assumptions (DCF rows 6-28, 52-67) and the WACC x g grid (DCF rows 71-76)
"""
import csv
import statistics as st

from gov_val import DATA, W, H, svg_open, RATING, EVIC, today_multiples

# ------------------------------------------------------------------ A-4 data
def _ratio_rows():
    rows = [r for r in csv.DictReader(open(DATA / "valuation_weekly.csv", encoding="utf-8")) if r["forecast"] == "0"]
    return rows, [float(r["ev_ic_over_roic"]) for r in rows]


def tp_at(mult):
    """EV/IC target price at a given EV/IC-to-ROIC multiple (2028E ROIC, IC, net debt, shares held)."""
    return (mult * EVIC["roic"] * EVIC["ic"] - EVIC["nd"]) * 1000 / EVIC["shares"]   # IC, ND in NT$bn; shares in mn


def mult_for(price):
    return (price * EVIC["shares"] / 1000 + EVIC["nd"]) / (EVIC["roic"] * EVIC["ic"])


def dist_chart():
    rows, x = _ratio_rows()
    q = st.quantiles(x, n=100)
    p10, p25, p50, p75, p90 = q[9], q[24], st.median(x), q[74], q[89]
    be = mult_for(RATING["price"])
    share_be = sum(v >= be for v in x) / len(x)
    x0, x1, m0, m1 = 300, 1170, 7.0, 25.0
    sx = lambda m: x0 + (m - m0) / (m1 - m0) * (x1 - x0)
    o = svg_open("Forward EV/IC divided by forward ROIC, weekly 2019-2026, range and median by year")
    top, bot = 64, 540
    for m in range(8, 25, 2):
        o.append(f'<line class="gridline" x1="{sx(m):.1f}" x2="{sx(m):.1f}" y1="{top}" y2="{bot}"/>'
                 f'<text class="axis" x="{sx(m):.1f}" y="{H + 2}" text-anchor="middle">{m}×</text>')
    # step 1: all weeks (box) and each year (range + median)
    g = ['<g data-step="1" data-fx="fade">']
    ya = 104
    g.append(f'<text class="ap-l b" x="{x0 - 24}" y="{ya + 8}" text-anchor="end">All 411 weeks</text>'
             f'<line class="ds-rng" x1="{sx(p10):.1f}" x2="{sx(p90):.1f}" y1="{ya}" y2="{ya}"/>'
             f'<rect class="ds-box" x="{sx(p25):.1f}" y="{ya - 24}" width="{sx(p75) - sx(p25):.1f}" height="48" rx="6"/>'
             f'<line class="ds-mdn" x1="{sx(p50):.1f}" x2="{sx(p50):.1f}" y1="{ya - 30}" y2="{ya + 30}"/>'
             f'<text class="ds-q" x="{sx(p25):.1f}" y="{ya - 34}" text-anchor="middle">p25 {p25:.1f}×</text>'
             f'<text class="ds-q b" x="{sx(p50):.1f}" y="{ya - 38}" text-anchor="middle">median {p50:.1f}×</text>'
             f'<text class="ds-q" x="{sx(p75):.1f}" y="{ya - 34}" text-anchor="middle">p75 {p75:.1f}×</text>')
    y0, rh = 196, 45
    for k, yr in enumerate(range(2019, 2027)):
        v = [float(r["ev_ic_over_roic"]) for r in rows if r["date"].startswith(str(yr))]
        lo, md, hi = min(v), st.median(v), max(v)
        y = y0 + k * rh
        g.append(f'<text class="ap-l" x="{x0 - 24}" y="{y + 8}" text-anchor="end">{yr}{" (to 4 Dec)" if yr == 2026 else ""}</text>'
                 f'<line class="ds-yr" x1="{sx(lo):.1f}" x2="{sx(hi):.1f}" y1="{y}" y2="{y}"/>'
                 f'<circle class="ds-dot" cx="{sx(md):.1f}" cy="{y}" r="10"/>'
                 f'<text class="ds-v" x="{sx(hi) + 16:.1f}" y="{y + 8}">{md:.1f}×</text>')
    g.append('</g>')
    o.append(''.join(g))
    # step 2: what the multiples mean in NT$
    o.append(f'<g data-step="2" data-fx="fade"><line class="ds-ref sell" x1="{sx(be):.1f}" x2="{sx(be):.1f}" y1="{top + 96}" y2="{bot}"/>'
             f'<text class="ds-rl sell" x="{sx(be) - 10:.1f}" y="{top + 88}" text-anchor="end">NT${RATING["price"]:.0f} = {be:.1f}×</text>'
             f'<line class="ds-ref" x1="{sx(p50):.1f}" x2="{sx(p50):.1f}" y1="{top + 96}" y2="{bot}"/>'
             f'<text class="ds-rl" x="{sx(p50) + 10:.1f}" y="{top + 88}">NT$657 = {p50:.1f}×</text></g>')
    # step 3: card
    cx, cw = 1220, 360
    o.append(f'<g data-step="3" data-fx="rise"><rect class="node navy" x="{cx}" y="{top}" width="{cw}" height="{bot - top}" rx="12"/>'
             f'<text class="cd-k" x="{cx + 24}" y="{top + 42}">EACH 1× OF MULTIPLE</text>'
             f'<text class="cd-big" x="{cx + 24}" y="{top + 106}">≈ NT${tp_at(16) - tp_at(15):.0f}</text>'
             f'<text class="cd-m" x="{cx + 24}" y="{top + 146}">of target price</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 206}">At p25 ({p25:.1f}×):</text>'
             f'<text class="cd-s b" x="{cx + 24}" y="{top + 236}">NT${tp_at(p25):.0f}</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 280}">At p75 ({p75:.1f}×):</text>'
             f'<text class="cd-s b" x="{cx + 24}" y="{top + 310}">NT${tp_at(p75):.0f}</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 354}">Today at NT${RATING["price"]:.0f}:</text>'
             f'<text class="cd-s b" x="{cx + 24}" y="{top + 384}">{today_multiples()["ev_ic_over_roic"]:.1f}×</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 428}">Weeks at or above {be:.1f}×:</text>'
             f'<text class="cd-s b" x="{cx + 24}" y="{top + 458}">{share_be * 100:.0f}%</text></g>')
    o.append('</svg>')
    legend = ('<span><i style="background:color-mix(in srgb,var(--c1) 25%,#fff)"></i>p25–p75</span>'
              '<span><i class="ln" style="background:var(--text-3)"></i>Range</span>'
              '<span><i style="background:var(--c1);border-radius:50%"></i>Median</span>')
    return '\n'.join(o), legend, dict(p25=p25, p50=p50, p75=p75, be=be, now=x[-1], share=share_be)


# ------------------------------------------------------------------ A-5 data (risk2/calc.py, same engine as 7-5)
BRIDGE = dict(base=657.37, ms=526.0, sq=439.02, both=397.80)   # 3711_Model_Alltime_final.xlsx (12/15 night): volume, then ATM margin squeeze, then full-process
CHAIN = [  # label, ours, 2023 repeat, change   (NT$bn unless stated)
    ("2028E revenue", "1,414", "1,209", "−205"),
    ("  mainstream ATM", "596", "440", "−156"),
    ("  full-process + its testing", "205", "156", "−49"),
    ("Gross profit: lost sales × 32.6%", "", "", "−67"),
    ("Gross profit: ATM margin −6.7 pp × 440", "", "", "−29"),
    ("NOPAT lost (opex flex, 18% tax)", "", "", "−72"),
    ("2028E ROIC", "18.2%", "12.2%", "−6.0 pp"),
    ("EV/IC (× median 15.7×)", "2.85×", "1.91×", ""),
    ("EV (× IC NT$1,301bn)", "3,704", "2,486", "−1,218"),
    ("Target price (− ND 619, ÷ 4.69bn sh.)", "NT$657", "NT$398", "−259"),
]


def bridge_chart():
    r = RATING
    o = svg_open(f"Stress-test bridge from NT${BRIDGE['base']:.0f} to NT${BRIDGE['both']:.0f}")
    base_y, k = 470, 0.6
    sy = lambda v: base_y - v * k
    xs, bw = (70, 205, 340, 475, 610), 110
    o.append(f'<line class="baseline" x1="60" x2="720" y1="{base_y}" y2="{base_y}"/>')
    for v, cls, lab in ((r["buy"], "", f"BUY {r['buy']:.0f}"), (r["price"], " sell", f"Price {r['price']:.0f}")):
        o.append(f'<line class="ds-ref{cls}" x1="60" x2="720" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="ds-rl{cls}" x="724" y="{sy(v) + 7:.1f}">{lab}</text>')
    b = BRIDGE
    bars = [(xs[0], 0, b["base"], "wf-tot", f"{b['base']:.0f}", ("Our", "target")),
            (xs[1], b["ms"], b["base"], "wf-neg", f"−{b['base'] - b['ms']:.0f}", ("Mainstream", "ATM −15%")),
            (xs[2], b["sq"], b["ms"], "wf-neg", f"−{b['ms'] - b['sq']:.0f}", ("ATM margin", "−6.7 pp")),
            (xs[3], b["both"], b["sq"], "wf-neg", f"−{b['sq'] - b['both']:.0f}", ("Full-process", "60% util.")),
            (xs[4], 0, b["both"], "wf-tot", f"{b['both']:.0f}", ("2023", "repeat"))]
    g = ['<g data-step="1" data-fx="fade">']
    for i, (x, lo, hi, cls, val, (l1, l2)) in enumerate(bars):
        g.append(f'<rect class="{cls}" x="{x}" y="{sy(hi):.1f}" width="{bw}" height="{sy(lo) - sy(hi):.1f}" rx="4"/>'
                 f'<text class="wf-v{" neg" if cls == "wf-neg" else ""}" x="{x + bw / 2}" y="{(sy(hi) - 12) if cls == "wf-tot" else (sy(lo) + 36):.1f}" text-anchor="middle">{val}</text>'
                 f'<text class="ap-l" x="{x + bw / 2}" y="{base_y + 34}" text-anchor="middle">{l1}</text>'
                 f'<text class="ap-l" x="{x + bw / 2}" y="{base_y + 62}" text-anchor="middle">{l2}</text>')
        if i < 4:
            nv = hi if cls == "wf-tot" else lo
            g.append(f'<line class="wf-con" x1="{x + bw}" x2="{xs[i + 1]}" y1="{sy(nv):.1f}" y2="{sy(nv):.1f}"/>')
    g.append('</g>')
    o.append(''.join(g))
    # step 2: the chain
    tx, c1, c2, c3, top, rh = 830, 1330, 1450, 1575, 36, 42
    t = ['<g data-step="2" data-fx="fade">',
         f'<text class="colhead" x="{tx}" y="{top}">NT$bn</text>'
         f'<text class="colhead" x="{c1}" y="{top}" text-anchor="end">Ours</text>'
         f'<text class="colhead" x="{c2}" y="{top}" text-anchor="end">2023</text>'
         f'<text class="colhead" x="{c3}" y="{top}" text-anchor="end">Change</text>']
    for i, (lab, a, b2, d) in enumerate(CHAIN):
        y = top + 22 + i * rh
        last = i == len(CHAIN) - 1
        t.append(f'<rect class="sc-row{" sc-hl" if last else ""}" x="{tx - 14}" y="{y}" width="{c3 - tx + 24}" height="{rh - 6}" rx="6"/>'
                 f'<text class="ap-l{" b" if not lab.startswith("  ") else " sub"}" x="{tx + (22 if lab.startswith("  ") else 0)}" y="{y + 29}">{lab.strip()}</text>'
                 f'<text class="ap-v" x="{c1}" y="{y + 29}" text-anchor="end">{a}</text>'
                 f'<text class="ap-v" x="{c2}" y="{y + 29}" text-anchor="end">{b2}</text>'
                 f'<text class="ap-v neg" x="{c3}" y="{y + 29}" text-anchor="end">{d}</text>')
    t.append('</g>')
    o.append(''.join(t))
    # step 3: what is held fixed
    yh = top + 22 + len(CHAIN) * rh + 10
    o.append(f'<g data-step="3" data-fx="rise"><rect class="watch" x="{tx - 14}" y="{yh}" width="{c3 - tx + 24}" height="{H - 4 - yh}" rx="8"/>'
             f'<text class="watch-k" x="{tx + 4}" y="{yh + 32}">HELD FIXED</text>'
             f'<text class="ap-n" x="{tx + 170}" y="{yh + 32}">15.7× multiple · invested capital · net debt</text>'
             f'<text class="ap-n" x="{tx + 4}" y="{yh + 66}">ATM gross margin 2022 28.5% → 2023 21.8%; implied 0.47 per NT$1 lost (2023: 0.49)</text></g>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--accent)"></i>Target price</span>'
              '<span><i style="background:#b91c1c"></i>Stress</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ A-6 data (Model (C) rows 7, 11; NT$bn)
QTRS = ["1Q21", "2Q21", "3Q21", "4Q21", "1Q22", "2Q22", "3Q22", "4Q22",
        "1Q23", "2Q23", "3Q23", "4Q23", "1Q24", "2Q24", "3Q24", "4Q24"]
Q_REV = [119.5, 126.9, 150.7, 172.9, 144.4, 160.4, 188.6, 177.4, 130.9, 136.3, 154.2, 160.6, 132.8, 140.2, 160.1, 162.3]
Q_GP = [21.9, 24.8, 30.8, 32.9, 28.5, 34.4, 38.0, 34.1, 19.3, 21.7, 24.9, 25.8, 20.8, 23.1, 26.4, 26.6]
UTIL23 = ["60%+", "~60%", "mid-60s", "low-60s"]   # ATM key-equipment utilization, ASE 1Q23-4Q23 earnings calls
Y22, Y23 = dict(rev=670.873, gp=134.930), dict(rev=581.914, gp=91.757)   # Model (C) CO/CP rows 7, 11


def downturn_chart():
    o = svg_open("ASE quarterly revenue and gross margin, 1Q21 to 4Q24, with 2023 utilization")
    x0, step, bw = 110, 66, 46
    xc = lambda i: x0 + i * step + step / 2
    # panels: GM (top), revenue (bottom)
    gt, gb = 70, 210                          # GM 10% - 25%
    sg = lambda v: gb - (v - 10) / 15 * (gb - gt)
    rb, rt = 500, 290                         # revenue 0 - 200
    sr = lambda v: rb - v / 200 * (rb - rt)
    xe = x0 + 16 * step
    # 2023 shading
    xs23 = x0 + 8 * step
    o.append(f'<g data-step="3" data-fx="fade"><rect class="fczone" x="{xs23}" y="40" width="{4 * step}" height="{rb - 40}"/>'
             f'<text class="ds-q b" x="{xs23 + 2 * step}" y="{rt - 34}" text-anchor="middle">ATM utilization</text></g>')
    for v in (10, 15, 20, 25):
        o.append(f'<line class="gridline" x1="{x0}" x2="{xe}" y1="{sg(v):.1f}" y2="{sg(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 12}" y="{sg(v) + 7:.1f}" text-anchor="end">{v}%</text>')
    for v in (0, 100, 200):
        o.append(f'<line class="gridline" x1="{x0}" x2="{xe}" y1="{sr(v):.1f}" y2="{sr(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 12}" y="{sr(v) + 7:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<text class="pn-lab" x="{x0 + 8}" y="{gt - 22}">Gross margin</text>'
             f'<text class="pn-lab" x="{x0 + 8}" y="{rt - 52}">Revenue, NT$bn</text>')
    # step 1: revenue bars
    g = ['<g data-step="1" data-fx="fade">']
    for i, v in enumerate(Q_REV):
        cls = "seg navy" if not 8 <= i <= 11 else "seg ds-23"
        g.append(f'<rect class="{cls}" x="{xc(i) - bw / 2:.1f}" y="{sr(v):.1f}" width="{bw}" height="{rb - sr(v):.1f}" rx="3"/>')
        g.append(f'<text class="ds-sv" x="{xc(i):.1f}" y="{sr(v) + 24:.1f}" text-anchor="middle">{v:.0f}</text>')
        g.append(f'<text class="axis" x="{xc(i):.1f}" y="{rb + 30}" text-anchor="middle">{QTRS[i]}</text>')
    g.append(f'<line class="baseline" x1="{x0}" x2="{xe}" y1="{rb}" y2="{rb}"/></g>')
    o.append(''.join(g))
    # step 2: gross margin line
    gm = [p / r * 100 for p, r in zip(Q_GP, Q_REV)]
    path = 'M' + ' L'.join(f'{xc(i):.1f},{sg(v):.1f}' for i, v in enumerate(gm))
    o.append(f'<path class="ln-pay" data-step="2" data-fx="draw" d="{path}"/>')
    o.append('<g data-step="2" data-fx="fade" data-delay=".6">' + ''.join(
        f'<circle class="dot-pay" cx="{xc(i):.1f}" cy="{sg(gm[i]):.1f}" r="7"/>'
        f'<text class="pay-lab" x="{xc(i):.1f}" y="{sg(gm[i]) + (-16 if i != 8 else 34):.1f}" text-anchor="middle">{gm[i]:.1f}%</text>'
        for i in (6, 8, 15)) + '</g>')
    # step 3: utilization chips + card
    o.append('<g data-step="3" data-fx="fade" data-delay=".3">' + ''.join(
        f'<text class="ds-u" x="{xc(8 + k):.1f}" y="{rt - 4 if k % 2 == 0 else rt + 22}" text-anchor="middle">{u}</text>' for k, u in enumerate(UTIL23)) + '</g>')
    cx, cw, top = 1196, 384, 40
    drev, dgp = Y23["rev"] / Y22["rev"] - 1, Y23["gp"] / Y22["gp"] - 1
    dec = (Y22["gp"] - Y23["gp"]) / (Y22["rev"] - Y23["rev"])
    o.append(f'<g data-step="3" data-fx="rise"><rect class="node navy" x="{cx}" y="{top}" width="{cw}" height="{rb + 40 - top}" rx="12"/>'
             f'<text class="cd-k" x="{cx + 24}" y="{top + 42}">2023 vs. 2022</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 92}">Revenue</text><text class="cd-s b" x="{cx + cw - 24}" y="{top + 92}" text-anchor="end">−{abs(drev) * 100:.0f}%</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 130}">ATM revenue</text><text class="cd-s b" x="{cx + cw - 24}" y="{top + 130}" text-anchor="end">−15%</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 168}">Gross profit</text><text class="cd-s b" x="{cx + cw - 24}" y="{top + 168}" text-anchor="end">−{abs(dgp) * 100:.0f}%</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 206}">Gross margin</text><text class="cd-s b" x="{cx + cw - 24}" y="{top + 206}" text-anchor="end">20.1% → 15.8%</text>'
             f'<line x1="{cx + 24}" x2="{cx + cw - 24}" y1="{top + 236}" y2="{top + 236}" stroke="#ffffff55" stroke-width="2"/>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 280}">Each NT$1 of lost sales cost</text>'
             f'<text class="cd-big" x="{cx + 24}" y="{top + 346}">NT${dec:.2f}</text>'
             f'<text class="cd-m" x="{cx + 24}" y="{top + 384}">of gross profit</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 432}">8-1 implies 0.47: lost sales</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 462}">+ ATM margin −6.7 pp</text></g>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--accent)"></i>Revenue</span>'
              '<span><i class="ln" style="background:var(--c3)"></i>Gross margin</span>'
              '<span><i style="background:#b91c1c"></i>2023</span>')
    return '\n'.join(o), legend, dict(drev=drev, dgp=dgp, dec=dec)


# ------------------------------------------------------------------ A-7 data (DCF sheet)
DCF_ROWS = [
    ("sec", "Discount rate", "", ""),
    ("", "Risk-free rate", "1.96%", "10-yr TGB, Oct 2026"),
    ("", "Beta", "1.35", "Weekly vs. TAIEX, Blume-adj."),
    ("", "Equity risk premium", "5.01%", "Damodaran 2026 + Taiwan CRP"),
    ("", "Cost of equity", "8.72%", "CAPM"),
    ("", "After-tax cost of debt", "2.95%", "3.6% × (1 − 18%)"),
    ("", "Debt / value", "12%", "End-2026E capital structure"),
    ("hl", "WACC", "8.03%", ""),
    ("sec", "Terminal year (2033E)", "", ""),
    ("", "Growth g", "2.0%", "Capped at the risk-free rate"),
    ("", "Operating margin", "15.2%", "ATM 19.3%, EMS 3%"),
    ("", "Capex = D&A", "11.1%", "of revenue"),
    ("", "Terminal value / EV", "83%", ""),
    ("hl", "Implied exit EV/EBITDA", "7.9×", "History: median 5.0×, peak 7.8×"),
]
WACC_G = dict(g=[0.010, 0.015, 0.020, 0.025, 0.030], wacc=[0.0703, 0.0753, 0.0803, 0.0853, 0.0903],
              tp=[[683.6, 757.0, 845.0, 952.5, 1086.6],
                  [612.2, 673.5, 746.0, 832.8, 938.8],
                  [551.2, 603.1, 663.6, 735.1, 820.8],
                  [498.6, 543.0, 594.2, 653.9, 724.4],
                  [452.7, 491.1, 534.9, 585.4, 644.4]])   # 3711_Model_Alltime_final.xlsx DCF C72:G76 (12/15 night)


# 12/21: at NT$548 the WACC line crosses inside the grid (interpolated 8.9%; secant search 8.91%), but g = 1.0% still gives 551,
# so the g break-even comes from a secant search on the model (DCF C63 = 548 by changing C16, g, at WACC 8.03%); not saved to the model
DCF_BE = dict(wacc=0.0891, g=0.0097)   # secant search on DCF!C63 = 548 (Alltime_final, 12/21): WACC adj +0.88pp → 8.91%; g → 0.97%. At 485 (12/15): 9.52% / 0.24%


def _cross(xs, ys, target):
    """Linear interpolation of where ys crosses target along xs."""
    for (xa, ya), (xb, yb) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
        if (ya - target) * (yb - target) <= 0 and ya != yb:
            return xa + (target - ya) / (yb - ya) * (xb - xa)
    return None


def dcf_appendix_chart():
    r = RATING
    o = svg_open("DCF assumptions and target price sensitivity to WACC and terminal growth")
    tx, vx, nx, top, rh = 30, 470, 500, 30, 37
    g = ['<g data-step="1" data-fx="fade">']
    for i, (kind, lab, val, note) in enumerate(DCF_ROWS):
        y = top + i * rh
        if kind == "sec":
            g.append(f'<text class="colhead" x="{tx}" y="{y + 26}">{lab}</text>')
            continue
        if kind == "hl":
            g.append(f'<rect class="sc-row sc-hl" x="{tx - 10}" y="{y + 2}" width="{830 - tx}" height="{rh - 4}" rx="6"/>')
        g.append(f'<text class="ap-l{" b" if kind == "hl" else ""}" x="{tx}" y="{y + 27}">{lab}</text>'
                 f'<text class="ap-v" x="{vx}" y="{y + 27}" text-anchor="end">{val}</text>'
                 f'<text class="ap-n" x="{nx}" y="{y + 27}">{note}</text>')
    g.append('</g>')
    o.append(''.join(g))
    # step 2: WACC x g grid
    gx, cw, gy, ch, gap = 1010, 114, 92, 70, 6
    band = lambda v: "z-buy" if v >= r["buy"] else ("z-hold" if v >= r["price"] else "z-sell")
    t = ['<g data-step="2" data-fx="fade">',
         f'<text class="rk-ax" x="{gx}" y="{gy - 60}">Terminal growth g →</text>',
         f'<text class="rk-ax" x="880" y="{gy - 6}">WACC ↓</text>']
    for j, gg in enumerate(WACC_G["g"]):
        x = gx + j * cw
        t.append(f'<rect class="rk-head{" hl" if j == 2 else ""}" x="{x}" y="{gy - 44}" width="{cw - gap}" height="40" rx="6"/>'
                 f'<text class="rk-hs w" x="{x + (cw - gap) / 2}" y="{gy - 16}" text-anchor="middle">{gg * 100:.1f}%</text>')
    for i, wc in enumerate(WACC_G["wacc"]):
        y = gy + i * ch
        t.append(f'<rect class="rk-head{" hl" if i == 2 else ""}" x="880" y="{y}" width="{gx - 880 - gap}" height="{ch - gap}" rx="6"/>'
                 f'<text class="rk-hs w" x="{880 + (gx - 880 - gap) / 2}" y="{y + 40}" text-anchor="middle">{wc * 100:.2f}%</text>')
        for j, v in enumerate(WACC_G["tp"][i]):
            x = gx + j * cw
            t.append(f'<rect class="zone {band(v)}" x="{x}" y="{y}" width="{cw - gap}" height="{ch - gap}" rx="6"/>'
                     f'<text class="rk-v sm {band(v)}" x="{x + (cw - gap) / 2}" y="{y + 44}" text-anchor="middle">{v:.0f}</text>')
    x, y = gx + 2 * cw, gy + 2 * ch
    t.append(f'<rect class="rk-anchor" x="{x - 4}" y="{y - 4}" width="{cw - gap + 8}" height="{ch - gap + 8}" rx="9"/></g>')
    o.append(''.join(t))
    # step 3: where the DCF falls below the price
    g_be = _cross(WACC_G["g"], WACC_G["tp"][2], r["price"]) or DCF_BE["g"]
    w_be = _cross(WACC_G["wacc"], [row[2] for row in WACC_G["tp"]], r["price"]) or DCF_BE["wacc"]
    yc = gy + 5 * ch + 8
    o.append(f'<g data-step="3" data-fx="rise"><rect class="watch" x="880" y="{yc}" width="{gx + 5 * cw - gap - 880}" height="{H - yc - 4}" rx="8"/>'
             f'<text class="watch-k" x="900" y="{yc + 34}">BELOW NT${r["price"]:.0f} ONLY IF</text>'
             f'<text class="ap-l b" x="900" y="{yc + 72}">WACC above {w_be * 100:.1f}% (g 2%) or g below {g_be * 100:.1f}% (WACC 8.03%)</text></g>')
    o.append('</svg>')
    legend = (f'<span><i style="background:color-mix(in srgb,var(--c1) 30%,#fff)"></i>BUY ≥ {r["buy"]:.0f}</span>'
              f'<span><i style="background:color-mix(in srgb,var(--c3) 40%,#fff)"></i>HOLD {r["price"]:.0f}–{r["buy"]:.0f}</span>'
              f'<span><i style="background:color-mix(in srgb,#b91c1c 30%,#fff)"></i>SELL &lt; {r["price"]:.0f}</span>')
    return '\n'.join(o), legend, dict(w_be=w_be, g_be=g_be)


# ------------------------------------------------------------------ A-5b how each 8-1 cell is computed (12/15, user: a flowchart to answer "how did you get these numbers")
# Same engine as risk2/calc.py + the ATM margin squeeze (gov_val.py, comment above RISK_COLS). Worked numbers on the NT$485 model:
# corner (−15%, 60%) and, since 12/21 (8-1 became 2 x 2), the utilization-only cell (+15%, 60%: NT$616, was the middle 0%, 75%: NT$521);
# our case is the top-left cell, NT$657. 616 cell from risk2/calc.py on Alltime_final: revenue −49.4, GP −16.1, opex +2.0, NOPAT −11.5, ROIC 17.20%.
FLOW = [
    ("1", "Revenue", ["Mainstream ATM: 2027E 519 × (1 + g), vs. 596 in our 2028E",
                      "Full-process + its testing: volume × u ÷ 91%"],
     "−156 − 49 = −205", "0 − 49 = −49"),
    ("2", "Gross profit", ["Volume (Q): lost revenue × 32.6% model ATM margin",
                           "Price (P): ATM still sold × 6.7 pp × s (0 at +15%, 1 at −15%)"],
     "−67 − 29 = −96", "−16 − 0 = −16"),
    ("3", "NOPAT", ["(Gross profit + SG&A and R&D saved, 4.1% of lost revenue)",
                    "× (1 − 18% tax)"],
     "(−96 + 8) × 0.82 = −72", "(−16 + 2) × 0.82 = −11.5"),
    ("4", "2028E ROIC", ["18.2% + NOPAT change ÷ NT$1,207bn", "(the model's ROIC denominator)"],
     "18.2% − 6.0 pp = 12.2%", "18.2% − 1.0 pp = 17.2%"),
    ("5", "EV", ["EV/IC = ROIC × 15.7× (2019–26 median)", "EV = EV/IC × invested capital NT$1,301bn"],
     "1.91× → 2,486", "2.70× → 3,509"),
    ("6", "Target price", ["(EV − net debt NT$619bn) ÷ 4.69bn shares", ""],
     f"NT$398 ({(398 / RATING['price'] - 1) * 100:+.0f}%)".replace("-", "−"), f"NT$616 ({(616 / RATING['price'] - 1) * 100:+.0f}%)".replace("-", "−")),
]


def flow_chart():
    o = svg_open("How each cell of the 8-1 stress test is computed, worked for two cells")
    top, hh, rh, gap = 4, 50, 88, 10
    xs, ws = 10, 230            # step pills
    xf, wf = 262, 718           # formula
    xa, xb, wv = 996, 1296, 294
    g = [f'<rect class="sf-hd" x="{xf}" y="{top}" width="{wf}" height="{hh}" rx="6"/>'
         f'<text class="sf-h" x="{xf + 20}" y="{top + 33}">Formula  (g = mainstream ATM growth, u = utilization)</text>',
         f'<rect class="sf-hd c23" x="{xa}" y="{top}" width="{wv}" height="{hh}" rx="6"/>'
         f'<text class="sf-h w" x="{xa + wv / 2}" y="{top + 33}" text-anchor="middle">2023 repeat: −15%, 60%</text>',
         f'<rect class="sf-hd mid" x="{xb}" y="{top}" width="{wv}" height="{hh}" rx="6"/>'
         f'<text class="sf-h w" x="{xb + wv / 2}" y="{top + 33}" text-anchor="middle">Utilization only: +15%, 60%</text>']
    for i, (n, t, f, a, b) in enumerate(FLOW):
        y = top + hh + gap + i * rh
        h = rh - 22
        last = i == len(FLOW) - 1
        g.append(f'<rect class="sf-step{" end" if last else ""}" x="{xs}" y="{y}" width="{ws}" height="{h}" rx="10"/>'
                 f'<circle class="sf-nc" cx="{xs + 34}" cy="{y + h / 2}" r="18"/>'
                 f'<text class="sf-n" x="{xs + 34}" y="{y + h / 2 + 7}" text-anchor="middle">{n}</text>'
                 f'<text class="sf-t" x="{xs + 64}" y="{y + h / 2 + 9}">{t}</text>')
        if not last:
            g.append(f'<line class="sf-arw" x1="{xs + ws / 2}" y1="{y + h + 2}" x2="{xs + ws / 2}" y2="{y + rh - 4}" marker-end="url(#arw)"/>')
        g.append(f'<rect class="sf-row" x="{xf}" y="{y}" width="{wf}" height="{h}" rx="8"/>')
        if f[1]:
            g.append(f'<text class="sf-f" x="{xf + 20}" y="{y + 28}">{f[0]}</text><text class="sf-f" x="{xf + 20}" y="{y + 56}">{f[1]}</text>')
        else:
            g.append(f'<text class="sf-f" x="{xf + 20}" y="{y + h / 2 + 8}">{f[0]}</text>')
        for x, v, cls in ((xa, a, "c23"), (xb, b, "mid")):
            g.append(f'<rect class="sf-cell {cls}{" end" if last else ""}" x="{x}" y="{y}" width="{wv}" height="{h}" rx="8"/>'
                     f'<text class="sf-v {cls}{" end" if last else ""}" x="{x + wv / 2}" y="{y + h / 2 + 8}" text-anchor="middle">{v}</text>')
    o.append('<g data-step="0">' + ''.join(g) + '</g>')
    o.append('</svg>')
    return '\n'.join(o)


# ------------------------------------------------------------------ slides
def appendix_slides(chart_slide):
    K = "Appendix"
    a4, l4, d4 = dist_chart()
    a5, l5 = bridge_chart()
    a6, l6, d6 = downturn_chart()
    a7, l7, d7 = dcf_appendix_chart()
    S = []
    S.append(chart_slide("A-4 EV/IC ÷ ROIC history", K,
                         f"Yearly medians run from 10× to 20× around our {d4['p50']:.1f}×; each 1× moves the target ~NT$50",
                         "Forward EV/IC ÷ forward ROIC, weekly, Jan 2019 – 4 Dec 2026 (411 weeks): range and median by year", a4, l4,
                         "Source: team model (Input_Data W, BM; Valuation C96–C97). Target price = (multiple × 2028E ROIC 18.2% × IC NT$1,301bn − net debt NT$619bn) ÷ 4.69bn shares.",
                         f"If asked whether 15.7 times is the right multiple. Click one: across 411 weeks the market paid between 8 and 23 times ROIC. The yearly medians swing from about 10 times in 2020 to 2022 to about 20 times in 2024. "
                         f"Click two: today's price needs only {d4['be']:.1f} times; our target uses the full-period median, {d4['p50']:.1f}. "
                         f"Click three: each one times of multiple is worth about 50 dollars. At the 25th percentile the target would be about {tp_at(d4['p25']):.0f}; at the 75th, about {tp_at(d4['p75']):.0f}. "
                         "We use the median because it covers both a down-cycle and an AI up-cycle."))
    S.append(chart_slide("A-5 Stress-test bridge", K,
                         f"A 2023 repeat takes NT${BRIDGE['base']:.0f} to NT${BRIDGE['both']:.0f}: lost volume NT${BRIDGE['base'] - BRIDGE['ms']:.0f}, ATM margin NT${BRIDGE['ms'] - BRIDGE['sq']:.0f}, full-process NT${BRIDGE['sq'] - BRIDGE['both']:.0f}",
                         "From our 2028E target to the 2023 repeat in 8-1, step by step", a5, l5,
                         "Source: team model (sensitivity sheet rows 117–146; Valuation J80–J93); ASE 4Q23 earnings release (6-K): ATM gross margin 28.5% (2022), 21.8% (2023). Mainstream ATM −15.3% YoY in 2028 = −26.5% vs. our 2028E; full-process utilization 60% vs. 91% = volume −33.9%.",
                         f"How 8-1 gets from {BRIDGE['base']:.0f} to {BRIDGE['both']:.0f}. Click one: mainstream ATM falling 15 percent, as in 2023, takes off {BRIDGE['base'] - BRIDGE['ms']:.0f} dollars; its margin falling 6.7 points, as in 2023, another {BRIDGE['ms'] - BRIDGE['sq']:.0f}; full-process at 60 percent utilization, another {BRIDGE['sq'] - BRIDGE['both']:.0f}. "
                         "Click two: the chain. 2028 revenue falls by about 205 billion, which costs 67 billion of gross profit at the model's margin. What is still sold in mainstream ATM also loses 6.7 points of margin, as in 2023: another 29 billion. "
                         "After tax that is 72 billion. ROIC falls from 18.2 to 12.2 percent; at the same 15.7 times median, EV to invested capital falls from 2.85 to 1.91 times, and the target from 657 to 398. "
                         "Click three: we hold the multiple, invested capital and net debt fixed. Together, each dollar of lost sales costs 47 cents of gross profit, close to the 49 cents ASE actually lost in 2023."))
    S.append(chart_slide("A-5b Stress-test calculation", K,
                         "8-1 in six steps: two shocks → ROIC → target price",
                         "Worked for two 8-1 cells, NT$bn; our case (top-left, NT$657) has zero in every step", flow_chart(), "",
                         "Held fixed: 15.7× median multiple, invested capital NT$1,301bn, net debt NT$619bn, 4.69bn shares. s scales the 2023 ATM margin drop (28.5% → 21.8%, ASE 4Q23 6-K) "
                         "by the mainstream shock: 0 at +15%, 1 at −15%. Check: −96 of gross profit on −205 of revenue = 0.47 per NT$1, vs. 0.49 in 2023 (A-6). Source: team model (sensitivity sheet rows 117–146; Valuation J80–J93).",
                         "If asked how a number in 8-1 is computed, here are the six steps, worked for the 2023 corner and for the utilization-only cell, 616. "
                         "Step one, revenue. Mainstream ATM grows g from 519 billion in 2027; at minus 15 percent that is 156 billion below our 2028. Full-process volume scales with utilization over our 91 percent; at 60 percent it loses 49 billion, including its testing. Total, minus 205. "
                         "Step two, gross profit, in two parts. Volume: lost revenue times the model's 32.6 percent margin, minus 67. Price: what is still sold in mainstream ATM loses 2023's 6.7-point margin drop, minus 29; in our-growth column there is none. "
                         "Step three, after the saved SG&A and R&D and 18 percent tax, NOPAT falls 72 billion. "
                         "Step four, ROIC falls from 18.2 to 12.2 percent. "
                         "Step five, times the 15.7 times median gives EV to invested capital of 1.91 times, an EV of 2,486 billion. "
                         "Step six, minus net debt of 619 billion, over 4.69 billion shares: 398 dollars. The utilization-only cell keeps our mainstream ATM, so only full-process loses 49 billion: NOPAT falls 11.5 billion, ROIC only 1 point to 17.2 percent, and the target is 616."))
    S.append(chart_slide("A-6 2023 downturn", K,
                         f"In 2023 revenue fell {abs(d6['drev']) * 100:.0f}%, utilization dropped to ~60% and gross profit fell {abs(d6['dgp']) * 100:.0f}%",
                         "ASE quarterly revenue (NT$bn) and gross margin, 1Q21 – 4Q24; ATM key-equipment utilization in 2023", a6, l6,
                         "Source: team model (Model (C) rows 7, 11); ASE 1Q23–4Q23 earnings calls (ATM key-equipment utilization); ASE 4Q23 results (ATM revenue −15.3%).",
                         "This is why 8-1 uses 2023 as the anchor. Click one: revenue peaked in 3Q22 at 189 billion and fell to 131 billion in 1Q23. "
                         "Click two: gross margin fell from about 20 percent to 14.7 percent in 1Q23, and took all of 2024 to start recovering. "
                         f"Click three: management said ATM key-equipment utilization was around 60 percent in the first half and only mid-60s later in the year. "
                         f"For the full year, revenue fell {abs(d6['drev']) * 100:.0f} percent but gross profit fell {abs(d6['dgp']) * 100:.0f} percent: each dollar of lost sales cost {d6['dec']:.2f} of gross profit, a 48.5 percent decremental margin. The stress test in 8-1 comes to about the same, 0.47: lost sales at the model's margin, plus 2023's 6.7-point drop in ATM margin."))
    S.append(chart_slide("A-7 DCF assumptions", K,
                         f"DCF: WACC 8.0%, g 2%; it stays above NT${RATING['price']:.0f} unless WACC tops {d7['w_be'] * 100:.1f}% or g falls below {d7['g_be'] * 100:.1f}%",
                         "DCF inputs (left) and 12-month target price by WACC and terminal growth (right), NT$", a7, l7,
                         "Source: team model (DCF rows 6–28, 52–76). 12-month target = value per share at end-2026 × (1 + cost of equity) − 2027E dividend.",
                         "The DCF inputs, in case they come up. Click one: WACC is 8.03 percent: risk-free 1.96, beta 1.35, equity premium 5.01, so cost of equity 8.72; debt is 12 percent of value at 2.95 after tax. "
                         "Terminal growth is 2 percent, margin converges to 15.2 percent, and terminal capex equals depreciation. The terminal value is 83 percent of EV, and the implied exit multiple is 7.9 times EBITDA, close to the historical peak. That is why the DCF is only a cross-check. "
                         "Click two: the grid. Our case, 664, is in the box. "
                         f"Click three: the DCF only falls below today's price if WACC is above {d7['w_be'] * 100:.1f} percent or terminal growth is below {d7['g_be'] * 100:.1f} percent."))
    return S


APPENDIX_CSS = """
/* appendix A-4 to A-7 (gov_val_appendix.py) */
.fig svg .ap-l{font-size:22px;font-weight:600;fill:var(--text-1)}.fig svg .ap-l.b{font-weight:800}.fig svg .ap-l.sub{font-weight:500;fill:var(--text-2)}
.fig svg .ap-v{font-size:23px;font-weight:800;fill:var(--text-1)}.fig svg .ap-v.neg{fill:#b91c1c}
.fig svg .ap-n{font-size:19px;fill:var(--text-2)}
.fig svg .ds-rng{stroke:var(--text-3);stroke-width:3}.fig svg .ds-yr{stroke:var(--text-3);stroke-width:5;stroke-linecap:round}
.fig svg .ds-box{fill:color-mix(in srgb,var(--c1) 22%,#fff);stroke:var(--c1);stroke-width:2.5}
.fig svg .ds-mdn{stroke:var(--c1);stroke-width:6}.fig svg .ds-dot{fill:var(--c1);stroke:#fff;stroke-width:3}
.fig svg .ds-q{font-size:19px;font-weight:600;fill:var(--text-2)}.fig svg .ds-q.b{font-weight:800;fill:var(--c1)}
.fig svg .ds-v{font-size:21px;font-weight:800;fill:var(--text-1)}
.fig svg .ds-ref{stroke:var(--accent);stroke-width:3;stroke-dasharray:10 7}.fig svg .ds-ref.sell{stroke:#b91c1c}
.fig svg .ds-rl{font-size:20px;font-weight:800;fill:var(--accent)}.fig svg .ds-rl.sell{fill:#b91c1c}
.fig svg .ds-23{fill:#b91c1c}.fig svg .ds-sv{font-size:17px;font-weight:700;fill:#fff}
.fig svg .ds-u{font-size:20px;font-weight:800;fill:#b91c1c}
.fig svg .wf-tot{fill:var(--accent)}.fig svg .wf-neg{fill:#b91c1c}
.fig svg .wf-v{font-size:30px;font-weight:800;fill:var(--text-1)}.fig svg .wf-v.neg{fill:#b91c1c}
.fig svg .wf-con{stroke:var(--text-3);stroke-width:2;stroke-dasharray:5 5}
.fig svg .sf-hd{fill:var(--surface-2,#eef2f7)}.fig svg .sf-hd.c23{fill:#b91c1c}.fig svg .sf-hd.mid{fill:var(--c1)}
.fig svg .sf-h{font-size:20px;font-weight:800;fill:var(--text-2)}.fig svg .sf-h.w{fill:#fff}
.fig svg .sf-step{fill:var(--accent)}.fig svg .sf-step.end{fill:var(--c1)}
.fig svg .sf-nc{fill:#fff}.fig svg .sf-n{font-size:21px;font-weight:800;fill:var(--accent)}
.fig svg .sf-t{font-size:25px;font-weight:800;fill:#fff}
.fig svg .sf-arw{stroke:var(--text-3);stroke-width:3}
.fig svg .sf-row{fill:var(--surface,#f6f8fb);stroke:var(--border,#dde3ea);stroke-width:1.5}
.fig svg .sf-f{font-size:21px;font-weight:600;fill:var(--text-1)}
.fig svg .sf-cell{fill:#fff;stroke-width:2}.fig svg .sf-cell.c23{stroke:color-mix(in srgb,#b91c1c 45%,#fff)}.fig svg .sf-cell.mid{stroke:color-mix(in srgb,var(--c1) 45%,#fff)}
.fig svg .sf-cell.end.c23{fill:color-mix(in srgb,#b91c1c 14%,#fff)}.fig svg .sf-cell.end.mid{fill:color-mix(in srgb,var(--c1) 16%,#fff)}
.fig svg .sf-v{font-size:22px;font-weight:700;fill:var(--text-1)}.fig svg .sf-v.end{font-size:27px;font-weight:800}.fig svg .sf-v.end.c23{fill:#b91c1c}.fig svg .sf-v.end.mid{fill:var(--c1)}
.fig svg .rk-hs.w{fill:#fff;font-size:21px;font-weight:800}.fig svg .rk-v.sm{font-size:28px}
"""
