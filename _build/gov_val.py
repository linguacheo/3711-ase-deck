"""Sections 06 (Governance) and 07 (Valuation + DCF) of the deck.

Called from build_deck.build(); uses the same chart_slide() / divider() helpers and the same
SVG frame (1600 x 600, baseline y = 500) as sections 4 and 5.

Numbers: 3711_Model_Final_latest_line.xlsx (12/06 evening, price NT$579; EV/IC primary TP 656.8; DCF 655.8 after D/V 15% -> 12%, WACC 8.03%).
  Earlier version: 3711_Model_Final_latest(1).xlsx (12/02, TP 611, DCF 612.5)
  Valuation  rows 78-97 (EV/IC), 103-111 (summary), 14-31 (P/B-ROE), 38-71 (EV/GCI)
  DCF        rows 6-69, sensitivity rows 71-76
  Model (C)  rows 138 (net debt), 173 (FCF), 176 (cash dividends paid), 43 (payout)
  Input_Data cols B, E, Q, R, W, Y, BM, BO (weekly price, ROE, ROIC, P/B, EV/IC, ratios; forward ROE/ROIC to 2028E) -> data/valuation_weekly.csv
Governance facts: ASE FY2025 Form 20-F (filed 2026-04-01): Item 6 directors, Item 7 major
  shareholders, Item 8 legal proceedings and dividend policy.
"""
import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
W, H, AXIS_Y1 = 1600, 560, 500
GOV, VAL = "Governance", "Valuation"

# ------------------------------------------------------------------ model data
YEARS10 = ["2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2027E", "2028E"]
FCF26_ACT = -122.312452   # 1Q-3Q26 actual FCF, _line workbook Model (C) BP173:BR173 / 1000
PAYOUT = [None, 0.51, 0.66, 0.47, 0.61, 0.71, 0.71, 0.71, 0.70, 0.70]   # dividends paid / prior-year net income (r176 / r35);
#   2019 left out: 2018 net income covers 2Q-4Q only (ASEH formed Apr 2018). 2027E+ = Forecast drivers row 27 (70%)
DIV_PAID = [10.6, 8.5, 18.1, 30.0, 37.8, 22.5, 23.0, 29.0, 65.5, 108.6]        # NT$bn, Model (C) r176
FCF = [17.7, 14.1, 32.6, 37.0, 59.3, 6.9, -23.4, -167.6, -133.4, 14.7]          # NT$bn, Model (C) r173
NET_DEBT = [156.5, 142.0, 136.7, 125.2, 107.8, 116.5, 163.4, 334.3, 529.1, 619.1]  # r138

PRICE = 579.0                      # TWSE close 4 Dec 2026 (model Valuation C5 = 579)
EVIC = dict(roic=0.18144, ratio=15.6841, evic=2.8457, ic=1300.56, ev=3701.07, nd=619.06,
            eq=3082.01, shares=4692.375, tp=656.813)                       # Valuation J86:J94, C97
EVIC_MDN, ROIC_MDN = 1.3369, 0.0989                                         # Input_Data AZ5, BA5
PB_MDN, ROE_MDN, PB_RATIO_MDN = 1.4962, 0.1462, 12.2873                     # Input_Data AV5, AW5; Valuation C31
TP = dict(pb=556.52, evgci=383.74, evic=656.81, dcf=655.83)                 # Valuation C103:C109
DCF_YEARS = ["2027E", "2028E", "2029E", "2030E", "2031E", "2032E", "2033E"]
FCFF = [-112.7, 39.7, 82.1, 125.1, 171.9, 218.9, 262.1]                     # DCF C44:I44, NT$bn
DCF = dict(pv_fcff=513.17, pv_tv=2581.26, ev=3094.43, tv_share=0.8342, lti=68.44, nd=334.25,
           mi=31.91, eq=2796.70, per_share=616.80, re=0.0872, dps27=14.77, tp=655.83,
           wacc=0.0803, g=0.02, opm=0.1515, capex=0.1107)
DCF_WACC_RANGE = (587.13, 737.29)   # DCF E73 / E75: WACC -/+ 0.5 pp at g = 2.0%


def svg_open(label):
    return [f'<svg viewBox="0 0 {W} {H + 40}" role="img" aria-label="{label}">'
            '<defs><marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="arrowhead"/></marker></defs>']


def nt(v, d=0):
    return f"NT${v:,.{d}f}"


# ------------------------------------------------------------------ 6-1 five governance questions
def gov_scorecard():
    o = svg_open("Five governance questions and what we found for ASE")
    xq, xf, xv, top, rh = 40, 520, 1370, 70, 94
    o.append(f'<text class="colhead" x="{xq}" y="30">Question</text><text class="colhead" x="{xf}" y="30">What we found (FY2025 20-F)</text>'
             f'<text class="colhead" x="{xv}" y="30">Verdict</text>')
    rows = [
        (1, "Board: diverse background?", "9 seats, 3 independent; 4 are Chang family",
         "chairman, his brother, daughter, son-in-law", "Watch", "v-watch", True),
        (1, "Fair to minority holders?", "Chairman owns 21.4%; one share, one vote",
         "cumulative voting for directors; all-independent audit committee; NYSE ADR", "Fair", "v-ok", False),
        (2, "Pending litigation?", "None material",
         "K7 wastewater case (2013) settled in July 2024", "Clean", "v-ok", False),
        (2, "State, government or PE owned?", "No: private, family-controlled",
         "its holding company ASE Enterprises owns 15.4%", "Neutral", "v-neutral", False),
        (3, "Dividends above what it can pay?", "Yes: 70% payout while FCF is negative",
         "dividends exceed free cash flow from 2024 to 2028E", "Flag", "v-flag", False),
    ]
    for k, (step, q, f1, f2, verdict, vcls, seats) in enumerate(rows):
        y = top + k * rh
        hl = ' sc-hl' if vcls == "v-flag" else ''
        # 12/10: the five questions are there on entry; each click brings the answers
        row = f'<rect class="sc-row%s" x="20" y="{y}" width="1560" height="{rh - 10}" rx="10"/><text class="sc-q" x="{xq}" y="{y + 52}">{q}</text>'
        o.append(row % '')
        if hl:
            o.append(f'<g data-step="{step}" data-fx="fade" data-delay="0">{row % hl}</g>')
        o.append(f'<g data-step="{step}" data-fx="rise" data-delay="{(k % 2) * .15:.2f}">'
                 f'<text class="sc-f" x="{xf}" y="{y + 36}">{f1}</text>'
                 f'<text class="sc-f2" x="{xf}" y="{y + 68}">{f2}</text>'
                 f'<rect class="vchip {vcls}" x="{xv}" y="{y + 20}" width="170" height="44" rx="22"/>'
                 f'<text class="vchip-t {vcls}" x="{xv + 85}" y="{y + 50}" text-anchor="middle">{verdict}</text>')
        if seats:   # nine board seats: family / management / independent
            sx = 1095
            for s in range(9):
                cls = "seat-fam" if s < 4 else ("seat-mgt" if s < 6 else "seat-ind")
                o.append(f'<rect class="seat {cls}" x="{sx + s * 28}" y="{y + 30}" width="22" height="22" rx="4"/>')
        o.append('</g>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--accent)"></i>Chang family seat</span>'
              '<span><i style="background:var(--muted)"></i>Other executive</span>'
              '<span><i style="background:var(--c1)"></i>Independent</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 6-2 dividends vs free cash flow
# Governance page = facts only: 2019-2026, no forecast dividends (teacher, 9 Dec 2026).
CASH26, ESOP27, NI26 = 131.7, 4.0, 93.5      # NT$bn: end-2026 cash + ST inv. (r94), 2027E ESOP proceeds (r177), 2026 net income (r35)
NODEBT_DIV27 = CASH26 + ESOP27 + FCF[8]      # dividend ASE could pay in 2027E with no new debt, ~2.3
NODEBT_PAYOUT27 = NODEBT_DIV27 / NI26        # ~2.5%


def dividend_chart():
    o = svg_open("Cash dividends paid versus free cash flow, 2019 to 2026")
    n = 8                                                   # 2019-2026 actual only
    x0, x1, ymin, ymax, ytop = 110, 1130, -200, 100, 40
    sy = lambda v: ytop + (ymax - v) / (ymax - ymin) * (AXIS_Y1 - ytop)
    sp = lambda p: sy(ymin + (-40 - ymin) * p)              # right axis: payout 0% at the bottom, 100% just below the zero line (12/09: not on it)
    gap = (x1 - x0) / n
    bw = 46
    cx = [x0 + gap * (k + .5) for k in range(n)]
    for v in (-200, -150, -100, -50, 0, 50, 100):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 16}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}</text>')
    # 12/09 polish: an orange axis rule shows the payout scale covers only the lower part of the plot
    o.append(f'<line class="ax-pay-rule" data-step="2" data-fx="fade" data-delay="0" x1="{x1 + 4}" x2="{x1 + 4}" y1="{sp(0):.1f}" y2="{sp(1):.1f}"/>')
    for p in (0, .25, .5, .75, 1):
        o.append(f'<line class="ax-pay-rule" data-step="2" data-fx="fade" data-delay="0" x1="{x1 + 4}" x2="{x1 + 10}" y1="{sp(p):.1f}" y2="{sp(p):.1f}"/>'
                 f'<text class="axis ax-pay" data-step="2" data-fx="fade" data-delay="0" x="{x1 + 16}" y="{sp(p) + 7:.1f}">{p * 100:.0f}%</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{sy(0):.1f}" y2="{sy(0):.1f}"/>')
    for k in range(n):
        o.append(f'<text class="axis" x="{cx[k]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{YEARS10[k]}</text>')
    # step 1: dividends paid (navy, left bar of each pair)
    for k in range(n):
        v = DIV_PAID[k]
        o.append(f'<rect class="seg navy" data-step="1" data-fx="grow-y" data-delay="{k * .06:.2f}" x="{cx[k] - bw - 2:.1f}" '
                 f'y="{sy(v):.1f}" width="{bw}" height="{sy(0) - sy(v):.1f}"><title>{YEARS10[k]} · dividends paid: NT${v:.1f}bn</title></rect>')
    for k in (4, 7):
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay=".7" x="{cx[k] - bw / 2 - 2:.1f}" y="{sy(DIV_PAID[k]) - 12:.1f}" '
                 f'text-anchor="middle">{DIV_PAID[k]:.0f}</text>')
    # step 3: free cash flow (teal, right bar; negative bars hang below zero)
    for k in range(n):
        v = FCF[k]
        y, h = (sy(v), sy(0) - sy(v)) if v >= 0 else (sy(0), sy(v) - sy(0))
        if k == 7:   # 2026: 1Q-3Q actual (solid) + 4Q estimate (light)
            ya = sy(FCF26_ACT)
            o.append(f'<g data-step="3" data-fx="fade" data-delay="{k * .06:.2f}">'
                     f'<rect class="seg c1 fcf" x="{cx[k] + 2:.1f}" y="{sy(0):.1f}" width="{bw}" height="{ya - sy(0):.1f}"><title>2026 · FCF 1Q-3Q actual: NT${FCF26_ACT:.1f}bn</title></rect>'
                     f'<rect class="seg c1 fcf est" x="{cx[k] + 2:.1f}" y="{ya:.1f}" width="{bw}" height="{sy(v) - ya:.1f}"><title>2026 · FCF 4Q estimate: NT${v - FCF26_ACT:.1f}bn</title></rect></g>')
            continue
        o.append(f'<rect class="seg c1 fcf" data-step="3" data-fx="fade" data-delay="{k * .06:.2f}" x="{cx[k] + 2:.1f}" '
                 f'y="{y:.1f}" width="{bw}" height="{max(h, 1.5):.1f}"><title>{YEARS10[k]} · free cash flow: NT${v:.1f}bn</title></rect>')
    o.append(f'<text class="val" data-step="3" data-fx="fade" data-delay=".7" x="{cx[4] + bw / 2 + 2:.1f}" y="{sy(FCF[4]) - 12:.1f}" '
             f'text-anchor="middle">{FCF[4]:.0f}</text>')
    for k in (6, 7):
        o.append(f'<text class="val" data-step="3" data-fx="fade" data-delay=".7" x="{cx[k] + bw / 2 + 2:.1f}" y="{sy(FCF[k]) + 32:.1f}" '
                 f'text-anchor="middle">{FCF[k]:.0f}</text>')
    # step 3: the gap 2024-2026 (dividends above FCF)
    xa, xb = cx[5] - bw - 14, cx[7] + bw + 14
    o.append(f'<rect class="fczone" data-step="3" data-fx="fade" data-delay=".4" x="{xa:.1f}" y="{ytop}" width="{xb - xa:.1f}" height="{AXIS_Y1 - ytop}"/>')
    # step 2: payout ratio, % of prior-year net income (right axis)
    ks = [k for k in range(n) if PAYOUT[k] is not None]
    px = lambda k: cx[k] - bw / 2 - 2
    pts = ' '.join(f'{px(k):.1f},{sp(PAYOUT[k]):.1f}' for k in ks)
    o.append(f'<polyline class="ln-pay" data-step="2" data-fx="draw" data-delay=".1" points="{pts}"/>')
    g = '<g data-step="2" data-fx="fade" data-delay=".75">'
    for k in ks:
        g += f'<circle class="dot-pay" cx="{px(k):.1f}" cy="{sp(PAYOUT[k]):.1f}" r="7"><title>{YEARS10[k]} · payout {PAYOUT[k] * 100:.0f}%</title></circle>'
    for k in (1, 3, 7):
        g += f'<text class="pay-lab" x="{px(k):.1f}" y="{sp(PAYOUT[k]) + 38:.1f}" text-anchor="middle">{PAYOUT[k] * 100:.0f}%</text>'
    o.append(g + '</g>')
    # right panel. step 3: net debt so far (fact). step 4: the "if" (2027E, no new debt)
    lx = x1 + 110
    o.append(f'<g data-step="3" data-fx="rise" data-delay=".7"><text class="axis-title" x="{lx}" y="{sy(90):.1f}">Net debt, NT$bn</text>'
             f'<text class="nd-big" x="{lx}" y="{sy(50):.1f}">{NET_DEBT[4]:.0f} → {NET_DEBT[7]:.0f}</text>'
             f'<text class="anno-sub" x="{lx}" y="{sy(28):.1f}">2023 → 2026</text></g>')
    o.append(f'<g data-step="4" data-fx="rise" data-delay=".2"><text class="axis-title" x="{lx}" y="{sy(-55):.1f}">2027E payout with no new debt</text>'
             f'<text class="nd-big" x="{lx}" y="{sy(-95):.1f}">≈ {NODEBT_PAYOUT27 * 100:.1f}%</text>'
             f'<text class="anno-sub" x="{lx}" y="{sy(-117):.1f}">vs. 70% today</text></g>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--accent)"></i>Cash dividends paid</span>'
              '<span><i style="background:var(--c1)"></i>Free cash flow</span>'
              '<span><i style="background:var(--c1);opacity:.4"></i>4Q26 estimate</span>'
              '<span><i class="ln" style="background:var(--c3)"></i>Payout (right)</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 7-1 multiples vs returns: EV/IC-ROIC (top), P/B-ROE (bottom)
def valuation_history_chart():
    """Two stacked panels on one x axis, 2019 to end-2028E. Solid = weekly history (Input_Data);
    dashed = forecast: the model's forward ROIC / ROE (Input_Data R, Q after 4 Dec 2026) and the multiple
    implied at its own median ratio (EV/IC = 15.7 x ROIC, P/B = 12.3 x ROE)."""
    rows = list(csv.DictReader(open(DATA / "valuation_weekly.csv", encoding="utf-8")))
    hist = [r for r in rows if r["forecast"] == "0"]
    fut = [hist[-1]] + [r for r in rows if r["forecast"] == "1"]
    d0, d1 = date(2019, 1, 1), date(2029, 1, 1)
    x0, x1 = 100, 1150
    sx = lambda d: x0 + (date.fromisoformat(d) - d0).days / (d1 - d0).days * (x1 - x0)
    last = hist[-1]
    xe = sx(last["date"])
    xt = sx("2027-12-31")                      # 12-month target date: forward year = 2028E
    o = svg_open("ASE forward EV/IC vs ROIC and P/B vs ROE, weekly, 2019 to 2028E")
    # forecast zone across both panels
    o.append(f'<rect class="fczone" x="{xe:.1f}" y="8" width="{x1 - xe:.1f}" height="{H - 12}"/>'
             f'<line class="fcline" x1="{xe:.1f}" x2="{xe:.1f}" y1="8" y2="{H - 4}"/>'
             f'<text class="zone-lab muted" x="{xe - 12:.1f}" y="298" text-anchor="end">Actual</text>'
             f'<text class="zone-lab" x="{xe + 12:.1f}" y="298">Forecast</text>')

    def panel(top, bot, mmax, mticks, rmax, rfmt, mkey, rkey, ratio_key, mdn_m, mdn_r, mdn_ratio, name_m, name_r, step0):
        sl = lambda v: bot - (bot - top) * v / mmax
        sr = lambda v: bot - (bot - top) * v / rmax
        g = []
        for k, v in enumerate(mticks):
            g.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sl(v):.1f}" y2="{sl(v):.1f}"/>'
                     f'<text class="axis ax-l" x="{x0 - 14}" y="{sl(v) + 7:.1f}" text-anchor="end">{v:.0f}×</text>'
                     f'<text class="axis ax-r" x="{x1 + 14}" y="{sl(v) + 7:.1f}">{rfmt(v / mmax * rmax)}</text>')
        g.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{bot}" y2="{bot}"/>')
        g.append(f'<text class="pn-lab" x="{x0 + 14}" y="{top + 30}">{name_m} vs. {name_r}</text>')
        m_now, r_now, q_now = float(last[mkey]), float(last[rkey]), float(last[ratio_key])
        r_t = float([r for r in fut if r["date"] <= "2027-12-31"][-1][rkey])
        m_t = mdn_ratio * r_t
        p_m = 'M' + ' L'.join(f'{sx(r["date"]):.1f},{sl(float(r[mkey])):.1f}' for r in hist)
        p_r = 'M' + ' L'.join(f'{sx(r["date"]):.1f},{sr(float(r[rkey])):.1f}' for r in hist)
        f_r = 'M' + ' L'.join(f'{sx(r["date"]):.1f},{sr(float(r[rkey])):.1f}' for r in fut)
        f_m = 'M' + ' L'.join(f'{sx(r["date"]):.1f},{sl(mdn_ratio * float(r[rkey])):.1f}' for r in fut)
        a, b, c = step0, step0 + (0 if step0 == 4 else 1), step0 + (0 if step0 == 4 else 2)
        # multiple: history, median, today
        g.append(f'<path class="ts-main" data-step="{a}" data-fx="draw" d="{p_m}"><title>Fwd {name_m}</title></path>')
        g.append(f'<g data-step="{a}" data-fx="fade" data-delay=".8"><line class="mdn c1" x1="{x0}" x2="{xe:.1f}" y1="{sl(mdn_m):.1f}" y2="{sl(mdn_m):.1f}"/>'
                 f'<text class="mdn-lab c1" x="{sx("2019-03-01"):.1f}" y="{sl(mdn_m) + 44:.1f}">Median {mdn_m:.1f}×</text></g>')   # today's dot removed 12/08 (the card on the right gives today's ratio)
        # return: history + model forecast
        g.append(f'<path class="ts-roic" data-step="{b}" data-fx="draw" d="{p_r}"><title>Fwd {name_r}</title></path>')
        g.append(f'<path class="ts-roic fc" data-step="{b}" data-fx="fade" data-delay=".6" d="{f_r}"><title>{name_r}, team model</title></path>')
        g.append(f'<g data-step="{b}" data-fx="fade" data-delay=".7"><circle class="dot-now c2" cx="{xt:.1f}" cy="{sr(r_t):.1f}" r="8"/>'
                 f'<text class="end-lab c2" x="{xt:.1f}" y="{sr(r_t) - 18:.1f}" text-anchor="middle">{r_t * 100:.1f}%</text></g>')
        # multiple implied at the median ratio, and the ratio callout
        g.append(f'<path class="ts-main fc" data-step="{c}" data-fx="fade" data-delay=".1" d="{f_m}"><title>{name_m} at the median {mdn_ratio:.1f}× {name_r}</title></path>')
        g.append(f'<g data-step="{c}" data-fx="fade" data-delay=".3"><circle class="dot-now c1" cx="{xt:.1f}" cy="{sl(m_t):.1f}" r="8"/>'
                 f'<text class="end-lab c1" x="{xt:.1f}" y="{sl(m_t) + 34:.1f}" text-anchor="middle">{m_t:.2f}×</text></g>')
        # ratio card (right column)
        cx_, cw, cy, ch = x1 + 96, W - x1 - 104, top, bot - top
        g.append(f'<g data-step="{c}" data-fx="pop" data-delay=".6"><rect class="callout-bg" x="{cx_}" y="{cy}" width="{cw}" height="{ch}" rx="12"/>'
                 f'<text class="cd-k" x="{cx_ + 22}" y="{cy + 36}">{name_m} ÷ {name_r}</text>'
                 f'<text class="cd-big" x="{cx_ + 22}" y="{cy + 96}">{q_now:.1f}×</text>'
                 f'<text class="cd-s" x="{cx_ + 190}" y="{cy + 94}">at NT$579</text>'
                 f'<text class="cd-m" x="{cx_ + 22}" y="{cy + 136}">median {mdn_ratio:.1f}× · {(q_now / mdn_ratio - 1) * 100:+.0f}%</text>'
                 f'<text class="cd-s" x="{cx_ + 22}" y="{cy + 170}">end-2027 at the median:</text>'
                 f'<text class="cd-s b" x="{cx_ + 22}" y="{cy + 198}">{m_t:.2f}× {name_m}</text></g>')
        return g, q_now, m_t

    top_g, q_ev, _ = panel(48, 262, 4.0, (0, 1, 2, 3, 4), 0.20, lambda v: f"{v * 100:.0f}%", "ev_ic", "roic", "ev_ic_over_roic",
                           EVIC_MDN, ROIC_MDN, EVIC["ratio"], "EV/IC", "ROIC", 1)
    bot_g, q_pb, pb_t = panel(318, 532, 6.0, (0, 2, 4, 6), 0.36, lambda v: f"{v * 100:.0f}%", "pb", "roe", "pb_over_roe",
                              PB_MDN, ROE_MDN, PB_RATIO_MDN, "P/B", "ROE", 4)
    o += top_g
    # the lower panel's frame appears with click 4, its lines draw in with it
    frame = [x for x in bot_g if 'data-step' not in x]
    lines = [x for x in bot_g if 'data-step' in x]
    o.append('<g data-step="4" data-fx="fade">' + ''.join(frame) + '</g>')
    o += lines
    for yr in range(2019, 2029):
        xm = sx(f"{yr}-07-01")
        lab = f"{yr}E" if yr >= 2027 else str(yr)
        o.append(f'<text class="axis" x="{xm:.1f}" y="{H + 2}" text-anchor="middle">{lab}</text>')
        if yr > 2019:
            o.append(f'<line class="tick" x1="{sx(f"{yr}-01-01"):.1f}" x2="{sx(f"{yr}-01-01"):.1f}" y1="532" y2="542"/>')
    o.append('</svg>')
    legend = ('<span><i class="ln" style="background:var(--c1)"></i>EV/IC · P/B</span>'
              '<span><i class="ln" style="background:var(--text-1)"></i>ROIC · ROE</span>'
              '<span><i class="ln dash"></i>Median</span>'
              '<span><i class="ln dash" style="border-color:var(--c1)"></i>Forecast</span>')
    return '\n'.join(o), legend, q_ev, q_pb, pb_t


# ------------------------------------------------------------------ 7-2 target price build
def target_build_chart():
    e = EVIC
    o = svg_open("How the EV/IC target price is built, 2028E")
    nh, ny = 120, 60

    def node(x, w, top, big, cls, step, delay=0):
        tc = " on-dark" if cls in ("c1", "navy") else ""
        return (f'<g data-step="{step}" data-fx="rise" data-delay="{delay:.2f}"><rect class="node {cls}" x="{x}" y="{ny}" width="{w}" height="{nh}" rx="12"/>'
                f'<text class="node-s{tc}" x="{x + w / 2}" y="{ny + 40}" text-anchor="middle">{top}</text>'
                f'<text class="node-big{tc}" x="{x + w / 2}" y="{ny + 92}" text-anchor="middle">{big}</text></g>')

    def op(x, sym, step, delay=0):
        return f'<text class="op" data-step="{step}" data-fx="fade" data-delay="{delay:.2f}" x="{x}" y="{ny + 80}" text-anchor="middle">{sym}</text>'

    o.append(node(40, 260, "ROIC, 2028E", f"{e['roic'] * 100:.1f}%", "cust", 1))
    o.append(op(335, "×", 1, .15))
    o.append(node(370, 300, "Median EV/IC ÷ ROIC", f"{e['ratio']:.1f}×", "cust", 1, .2))
    o.append(op(705, "=", 1, .35))
    o.append(node(740, 260, "Target EV/IC", f"{e['evic']:.2f}×", "c1", 1, .4))
    o.append(op(1035, "×", 2))
    o.append(node(1070, 280, "Invested capital, NT$bn", f"{e['ic']:,.0f}", "cust", 2, .15))
    o.append(op(1385, "=", 2, .3))
    o.append(node(1420, 160, "EV, NT$bn", f"{e['ev']:,.0f}", "navy", 2, .4))
    # bottom: EV -> equity -> per share
    bx0, by, bh = 40, 330, 96
    scale = 1100 / e["ev"]
    w_eq, w_nd = e["eq"] * scale, e["nd"] * scale
    o.append(f'<text class="colhead" data-step="3" data-fx="fade" x="{bx0}" y="{by - 26}">From enterprise value to the share price, NT$bn</text>')
    o.append(f'<g data-step="3" data-fx="grow-x"><rect class="seg c1" x="{bx0}" y="{by}" width="{w_eq:.1f}" height="{bh}"/>'
             f'<rect class="seg peer" x="{bx0 + w_eq:.1f}" y="{by}" width="{w_nd:.1f}" height="{bh}"/></g>')
    o.append(f'<g data-step="3" data-fx="fade" data-delay=".5"><text class="seg-lab on-dark" x="{bx0 + 20}" y="{by + 40}">Equity value</text>'
             f'<text class="seg-val on-dark" x="{bx0 + 20}" y="{by + 76}">{e["eq"]:,.0f}</text>'
             f'<text class="seg-lab" x="{bx0 + w_eq + 16:.1f}" y="{by + 40}">Net debt 2028E</text>'
             f'<text class="seg-val" x="{bx0 + w_eq + 16:.1f}" y="{by + 76}">−{e["nd"]:,.0f}</text>'
             f'<text class="lane-sub" x="{bx0}" y="{by + bh + 44}">÷ {e["shares"]:,.0f}mn diluted shares (4Q28E)</text></g>')
    tx = 1260
    o.append(f'<g data-step="3" data-fx="pop" data-delay=".8"><text class="colhead" x="{tx}" y="{by - 26}">Target price</text>'
             f'<text class="tp-big" data-step="3" data-fx="count" data-delay=".8" data-from="{PRICE:.0f}" data-to="{e["tp"]:.0f}" data-prefix="NT$" x="{tx}" y="{by + 80}">{nt(e["tp"])}</text>'
             f'<text class="lane-sub" x="{tx}" y="{by + bh + 44}">+{(e["tp"] / PRICE - 1) * 100:.0f}% vs {nt(PRICE)}</text></g>')
    o.append('</svg>')
    return '\n'.join(o), ''


# ------------------------------------------------------------------ 7-3 DCF
def dcf_chart():
    d = DCF
    o = svg_open("DCF: free cash flow to firm 2027E to 2033E, and enterprise value")
    # left panel: FCFF bars
    x0, x1, ytop, ymin, ymax = 100, 1000, 40, -150, 300
    sy = lambda v: ytop + (ymax - v) / (ymax - ymin) * (AXIS_Y1 - ytop)
    gap = (x1 - x0) / len(FCFF)
    bw = 82
    cx = [x0 + gap * (k + .5) for k in range(len(FCFF))]
    o.append(f'<text class="colhead" x="{x0 - 60}" y="20">Free cash flow to firm, NT$bn</text>')
    for v in (-150, -50, 0, 100, 200, 300):
        o.append(f'<line class="gridline" x1="{x0}" x2="{x1}" y1="{sy(v):.1f}" y2="{sy(v):.1f}"/>'
                 f'<text class="axis" x="{x0 - 16}" y="{sy(v) + 7:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<rect class="fczone" x="{x0}" y="{ytop}" width="{gap * 2:.1f}" height="{AXIS_Y1 - ytop}"/>'
             f'<text class="zone-lab" x="{x0 + 14}" y="{ytop + 30}">Stage I · model</text>'
             f'<text class="zone-lab muted" x="{x0 + gap * 2 + 14:.1f}" y="{ytop + 30}">Stage II · fade to long run</text>')
    o.append(f'<line class="baseline" x1="{x0}" x2="{x1}" y1="{sy(0):.1f}" y2="{sy(0):.1f}"/>')
    for k, (yname, v) in enumerate(zip(DCF_YEARS, FCFF)):
        y, h = (sy(v), sy(0) - sy(v)) if v >= 0 else (sy(0), sy(v) - sy(0))
        cls = "c1" if k < 2 else "navy"
        o.append(f'<text class="axis" x="{cx[k]:.1f}" y="{AXIS_Y1 + 38}" text-anchor="middle">{yname}</text>')
        o.append(f'<rect class="seg {cls}" data-step="1" data-fx="fade" data-delay="{k * .08:.2f}" x="{cx[k] - bw / 2:.1f}" y="{y:.1f}" '
                 f'width="{bw}" height="{h:.1f}"><title>{yname} · FCFF NT${v:.1f}bn</title></rect>')
        ty = sy(v) - 12 if v >= 0 else sy(v) + 30
        o.append(f'<text class="val" data-step="1" data-fx="fade" data-delay="{.4 + k * .08:.2f}" x="{cx[k]:.1f}" y="{ty:.1f}" text-anchor="middle">{v:,.0f}</text>')
    o.append(f'<line class="divider-line" x1="1070" x2="1070" y1="10" y2="{AXIS_Y1 + 40}"/>')
    # right panel: EV = PV(FCFF) + PV(TV), its own scale
    rx, rw, rs = 1140, 150, (AXIS_Y1 - 80) / 3400
    o.append(f'<text class="colhead" x="{rx}" y="20">Enterprise value, NT$bn</text>')
    y_pv = AXIS_Y1 - d["pv_fcff"] * rs
    y_tv = y_pv - d["pv_tv"] * rs
    o.append(f'<g data-step="2" data-fx="grow-y"><rect class="seg navy" x="{rx}" y="{y_pv:.1f}" width="{rw}" height="{d["pv_fcff"] * rs:.1f}"/>'
             f'<rect class="seg c1" x="{rx}" y="{y_tv:.1f}" width="{rw}" height="{d["pv_tv"] * rs:.1f}"/></g>'
             f'<line class="baseline" x1="{rx - 20}" x2="{rx + rw + 20}" y1="{AXIS_Y1}" y2="{AXIS_Y1}"/>')
    o.append(f'<g data-step="2" data-fx="fade" data-delay=".6">'
             f'<text class="seg-lab on-dark" x="{rx + rw / 2}" y="{(y_tv + y_pv) / 2 - 30:.1f}" text-anchor="middle">Terminal</text>'
             f'<text class="seg-lab on-dark" x="{rx + rw / 2}" y="{(y_tv + y_pv) / 2 - 4:.1f}" text-anchor="middle">value</text>'
             f'<text class="seg-val on-dark" x="{rx + rw / 2}" y="{(y_tv + y_pv) / 2 + 28:.1f}" text-anchor="middle">{d["pv_tv"]:,.0f}</text>'
             f'<text class="seg-val on-dark" x="{rx + rw / 2}" y="{(y_pv + AXIS_Y1) / 2 + 10:.1f}" text-anchor="middle">{d["pv_fcff"]:,.0f}</text>'
             f'<text class="val" x="{rx + rw / 2}" y="{y_tv - 14:.1f}" text-anchor="middle">EV {d["ev"]:,.0f}</text>'
             f'<text class="share-br" x="{rx + rw + 18}" y="{(y_tv + y_pv) / 2 + 10:.1f}">{d["tv_share"] * 100:.0f}%</text>'
             f'<text class="anno-sub" x="{rx + rw + 18}" y="{(y_tv + y_pv) / 2 + 40:.1f}">of EV</text>'
             f'<text class="anno-sub" x="{rx + rw + 18}" y="{(y_pv + AXIS_Y1) / 2 - 4:.1f}">PV of FCFF</text>'
             f'<text class="anno-sub" x="{rx + rw + 18}" y="{(y_pv + AXIS_Y1) / 2 + 24:.1f}">2027–33E</text></g>')
    # step 3: result
    o.append(f'<g data-step="3" data-fx="pop"><rect class="callout-bg" x="440" y="{sy(-25):.1f}" width="560" height="96" rx="10"/>'
             f'<text class="callout-tx" x="720" y="{sy(-25) + 40:.1f}" text-anchor="middle">12-month DCF target {nt(d["tp"])}</text>'
             f'<text class="callout-tx sub" x="720" y="{sy(-25) + 76:.1f}" text-anchor="middle">EV/IC target {nt(TP["evic"])}: gap {(d["tp"] / TP["evic"] - 1) * 100:.1f}%</text></g>')
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>Stage I · team model, 2027–28E</span>'
              '<span><i style="background:var(--text-1)"></i>Stage II · fade to long run, 2029–33E</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ 7-4 all methods
def methods_chart():
    o = svg_open("12-month target price by valuation method versus the share price")
    x0, x1, vmin, vmax = 520, 1500, 550, 800
    sx = lambda v: x0 + (v - vmin) / (vmax - vmin) * (x1 - x0)
    top, rh = 70, 190
    rows = [
        (1, "EV/IC vs ROIC", "primary · 2028E ROIC × 15.7×", TP["evic"], None, "c1"),
        (2, "DCF", f"cross-check · WACC {DCF['wacc'] * 100:.2f}% ± 0.5 pp", TP["dcf"], DCF_WACC_RANGE, "c1"),
    ]
    n = len(rows)
    for v in range(550, 801, 50):
        o.append(f'<line class="gridline" x1="{sx(v):.1f}" x2="{sx(v):.1f}" y1="{top - 20}" y2="{top + rh * n - 10}"/>'
                 f'<text class="axis" x="{sx(v):.1f}" y="{top + rh * n + 28}" text-anchor="middle">{v}</text>')
    o.append(f'<text class="axis-title" x="{x1}" y="{top + rh * n + 66}" text-anchor="end">12-month target price, NT$ →</text>')
    xp = sx(PRICE)
    o.append(f'<g data-step="0" data-fx="fade"><line class="flatline" x1="{xp:.1f}" x2="{xp:.1f}" y1="{top - 30}" y2="{top + rh * n}"/>'
             f'<text class="guide-lab" x="{xp + 12:.1f}" y="{top - 30}">Price {nt(PRICE)}</text></g>')
    for k, (step, name, sub, v, rng, cls) in enumerate(rows):
        yc = top + k * rh + rh / 2 - 10
        g = f'<g data-step="{step}" data-fx="rise">'
        g += (f'<text class="lane-name{" lab-main" if k == 0 else ""}" x="40" y="{yc}">{name}</text>'
              f'<text class="lane-sub" x="40" y="{yc + 32}">{sub}</text>')
        if rng:
            g += (f'<rect class="rng" x="{sx(rng[0]):.1f}" y="{yc - 20:.1f}" width="{sx(rng[1]) - sx(rng[0]):.1f}" height="40" rx="20"/>'
                  f'<text class="rng-lab" x="{sx(rng[0]) + 18:.1f}" y="{yc + 50:.1f}" text-anchor="middle">{rng[0]:.0f}</text>'
                  f'<text class="rng-lab" x="{sx(rng[1]) - 18:.1f}" y="{yc + 50:.1f}" text-anchor="middle">{rng[1]:.0f}</text>')
        r = 16 if k < 2 else 13
        g += (f'<circle class="pt {cls}" cx="{sx(v):.1f}" cy="{yc:.1f}" r="{r}"/>' +
              (f'<text class="tp-val main" x="{sx(v):.1f}" y="{yc - 30:.1f}" text-anchor="middle">{v:.0f}</text></g>' if k < 2 else
               f'<text class="tp-val" x="{sx(v) - 26:.1f}" y="{yc + 9:.1f}" text-anchor="end">{v:.0f}</text></g>'))
        o.append(g)
    o.append('</svg>')
    legend = ('<span><i style="background:var(--c1)"></i>12-month target price</span>'
              '<span><i class="ln dash"></i>Share price</span>')
    return '\n'.join(o), legend


# ------------------------------------------------------------------ slides
# ------------------------------------------------------------------ 08 back to conclusion: rating bands and triggers
RATING = dict(price=579.0, buy=637.0, tp=657.0)   # BUY >= +10% (579 x 1.10 = 637). 12/08: 08 recaps the key points; triggers and the unverified NT$686 upside dropped


def conclusion_chart():
    """12/10: BUY is the only solid block; a card fills when its point is spoken; the risks sit under one orange rule."""
    r = RATING
    v0, v1, W1, yb, hb = 560, 700, 1600, 66, 58
    px = lambda v: (v - v0) / (v1 - v0) * W1
    o = svg_open("Rating bands for ASE and the three key points behind the BUY")
    # step 1: the price ladder, today's price and our target
    g = '<g data-step="1" data-fx="fade">'
    for a, b, fill, col, size, lab in (
            (v0, r["price"], "color-mix(in srgb,#b91c1c 10%,#fff)", "#b91c1c", 24, "SELL"),
            (r["price"], r["buy"], "color-mix(in srgb,var(--c3) 12%,#fff)", "var(--c3)", 24, "HOLD"),
            (r["buy"], v1, "var(--c1)", "#fff", 30, "BUY")):
        g += (f'<rect x="{px(a):.1f}" y="{yb}" width="{px(b) - px(a):.1f}" height="{hb}" style="fill:{fill}"/>'
              f'<text class="zone-t" x="{px(a) + 24:.1f}" y="{yb + hb / 2 + size * .36:.1f}" style="fill:{col};font-size:{size}px">{lab}</text>')
    for v, lab, st in ((r["price"], f"Today NT${r['price']:.0f}", ""), (r["buy"], f"+10% · NT${r['buy']:.0f}", "fill:var(--text-2);font-weight:600")):
        g += (f'<line class="lad-tick" x1="{px(v):.1f}" x2="{px(v):.1f}" y1="{yb - 6}" y2="{yb + hb + 12}" style="stroke-width:2"/>'
              f'<text class="lad-lab" x="{px(v):.1f}" y="{yb + hb + 42}" text-anchor="middle" style="{st}">{lab}</text>')
    o.append(g + '</g>')
    xt = px(r["tp"])
    o.append(f'<g data-step="1" data-fx="pop" data-delay=".4"><line x1="{xt:.1f}" x2="{xt:.1f}" y1="50" y2="{yb}" style="stroke:var(--c1);stroke-width:4"/>'
             f'<line x1="{xt:.1f}" x2="{xt:.1f}" y1="{yb}" y2="{yb + hb}" style="stroke:#fff;stroke-width:4"/>'
             f'<circle cx="{xt:.1f}" cy="{yb + hb / 2}" r="12" style="fill:#fff;stroke:var(--c1);stroke-width:4"/>'
             f'<text class="pin-lab" x="{xt:.1f}" y="40" text-anchor="middle">Target NT${r["tp"]:.0f} (+{(r["tp"] / r["price"] - 1) * 100:.0f}%)</text></g>')
    # steps 2-4: outlined cards on entry; each click fills one
    top, ch, w, gap = 208, 260, 517, 24.5
    cards = [
        ("1 · LEAP GROWTH", 'ROIC 18%<tspan class="card-sub"> vs. 16.4% priced in</tspan>', ["LEAP growth lifts earnings", "and ATM margins"]),
        ("2 · LEAP SUSTAINABILITY", "Outsourcing stays", ["TSMC outsourcing sustains", "LEAP demand"]),
        ("3 · COMPETITORS", "+11 pp share by 2028E", ["ASE's scale and technology", "widen its lead over peers"]),
    ]
    for n, (head, big, lines) in enumerate(cards):
        x = n * (w + gap)
        box = f'<rect x="{x}" y="{top}" width="{w}" height="{ch}" rx="10" style="fill:%s;stroke:#c9d3e0;stroke-width:1.5"/><text class="card-k" x="{x + 32}" y="{top + 54}" style="fill:%s">{head}</text>'
        o.append(f'<g data-step="1" data-fx="fade" data-delay="{.2 + n * .08:.2f}">{box % ("#fff", "var(--text-2)")}</g>')
        o.append(f'<g data-step="{n + 2}" data-fx="fade" data-delay="0">{box % ("#e9eef5", "var(--c1)")}</g>')
        c = f'<g data-step="{n + 2}" data-fx="rise" data-delay=".1"><text class="card-big cc" x="{x + 32}" y="{top + 120}">{big}</text>'
        for q, ln in enumerate(lines):
            c += f'<text class="card-t cc" x="{x + 32}" y="{top + 182 + q * 40}">{ln}</text>'
        o.append(c + '</g>')
    # last step: what we watch (8-1 risk, 6-2 dividend)
    ys = top + ch + 46
    o.append(f'<g data-step="5" data-fx="fade"><rect x="0" y="{ys}" width="{W1}" height="3" style="fill:var(--c3)"/>'
             f'<text class="watch-k" x="32" y="{ys + 58}">WHAT WE WATCH</text>'
             f'<text class="card-t cc" x="290" y="{ys + 58}">Mainstream ATM demand (a 2023 repeat → ~NT$484) · a 70% dividend still funded with debt</text></g>')
    o.append('</svg>')
    return chr(10).join(o)


# ------------------------------------------------------------------ 7-5 risk: 2023-type stress test (before 08)
# Same engine as the team's 'sensative analyst' sheet (rows 185-209): only 2028E revenue changes; lost revenue loses gross
# profit at the model ATM GM (32.6%), SG&A / R&D move with the model's elasticity; IC, net debt, shares and the 15.7x median
# multiple held (Valuation J89, J91, J93, C97). TSMC CoWoS / ASE oS held (capacity-constrained).
# Columns: mainstream (non-LEAP) ATM 2028 YoY vs 2027E NT$521.9bn (ours +15.2% -> NT$601.2bn); -15.3% = ASE ATM 2023 actual.
# Rows: full-process utilization = model shipment-to-capacity ratio (2028E 95.5% x CU167 0.95 = 90.7%), capacity and US$7,000
# per wafer held, so volume moves with utilization; ~60% = ASE ATM key-equipment utilization through 2023 (1Q23-4Q23 calls).
# Recomputed 12/08 in Python from the sheet's inputs; base cell = AS185 (656.8) exactly. Check file: 簡報_估值治理_查核/敏感度分析_2023壓力測試.png
RISK_COLS = [("+15%", "Ours", 0), ("0%", "", 13), ("−5%", "", 18), ("−10%", "", 22), ("−15%", "2023 actual", 26), ("−20%", "", 31)]
RISK_ROWS = [("91%", "Ours", 0), ("80%", "", 12), ("70%", "", 23), ("60%", "2023 level", 34), ("50%", "", 45)]
RISK_TP = [[657, 590, 568, 546, 523, 503],
           [643, 577, 555, 533, 509, 489],
           [630, 564, 542, 520, 497, 476],
           [618, 551, 529, 507, 484, 463],
           [605, 538, 516, 494, 471, 451]]


def pct(x):
    return (f"{x * 100:+.0f}%" if abs(x) >= .005 else f"{x * 100:+.1f}%").replace("-", "−")


def risk_chart():
    r = RATING
    o = svg_open("2028E target price by mainstream ATM growth and full-process utilization")
    gx, gw, cw, top, hh, rh, gap, r0 = 250, 1010, 168, 108, 60, 82, 6, 46
    band = lambda v: "z-buy" if v >= r["buy"] else ("z-hold" if v >= r["price"] else "z-sell")
    # step 1: axes, then the grid fills from our case (top left) to the worst case (bottom right), one diagonal at a time (12/10)
    wave = lambda d: f'<g data-step="1" data-fx="fade" data-delay="{d * .1:.2f}">'
    g = ['<g data-step="1" data-fx="fade" data-delay="0">',
         f'<text class="rk-ax" x="{gx}" y="{top - 70}">Mainstream ATM revenue, 2028 vs. 2027 →</text>',
         f'<text class="rk-ax" x="20" y="{top - 30}">Full-process</text>',
         f'<text class="rk-ax" x="20" y="{top - 2}">utilization ↓</text>',
         f'<text class="rk-eq" x="20" y="{top + 34}" text-anchor="start">ATM vs. our 2028E</text></g>']
    for j, (lab, tag, cut) in enumerate(RISK_COLS):
        x = gx + j * cw
        cls = " hl" if tag == "2023 actual" else ""
        g.append(wave(j) + f'<rect class="rk-head{cls}" x="{x}" y="{top - 52}" width="{cw - gap}" height="{hh}" rx="6"/>'
                 f'<text class="rk-h" x="{x + (cw - gap) / 2}" y="{top - 22 if tag else top - 10}" text-anchor="middle">{lab}</text>')
        if tag:
            g.append(f'<text class="rk-hs" x="{x + (cw - gap) / 2}" y="{top + 2}" text-anchor="middle">{tag}</text>')
        g.append(f'<text class="rk-eq" x="{x + (cw - gap) / 2}" y="{top + 34}" text-anchor="middle">{"0%" if not cut else f"−{cut}%"}</text></g>')
    for i, (lab, tag, cut) in enumerate(RISK_ROWS):
        y = top + r0 + i * rh
        cls = " hl" if tag == "2023 level" else ""
        g.append(wave(i) + f'<rect class="rk-head{cls}" x="20" y="{y}" width="{gx - 20 - gap}" height="{rh - gap}" rx="6"/>'
                 f'<text class="rk-h" x="40" y="{y + 36}">{lab}</text>'
                 f'<text class="rk-hs" x="40" y="{y + 64}" text-anchor="start">{("2023 · " if tag == "2023 level" else tag + " · ") if tag else ""}{"vol. 0%" if not cut else f"vol. −{cut}%"}</text></g>')
        for j, v in enumerate(RISK_TP[i]):
            x = gx + j * cw
            g.append(wave(i + j + 1) + f'<rect class="zone {band(v)}" x="{x}" y="{y}" width="{cw - gap}" height="{rh - gap}" rx="6"/>'
                     f'<text class="rk-v {band(v)}" x="{x + (cw - gap) / 2}" y="{y + 42}" text-anchor="middle">{v}</text>'
                     f'<text class="rk-p {band(v)}" x="{x + (cw - gap) / 2}" y="{y + 66}" text-anchor="middle">{pct(v / r["price"] - 1)}</text></g>')
    o.append(''.join(g))
    # step 2: the 2023 repeat
    i, j = 3, 4
    x, y = gx + j * cw, top + r0 + i * rh
    v = RISK_TP[i][j]
    o.append(f'<g data-step="2" data-fx="pop"><rect class="rk-anchor" x="{x - 4}" y="{y - 4}" width="{cw - gap + 8}" height="{rh - gap + 8}" rx="9"/></g>')
    cx, cwid = 1300, 280
    o.append(f'<g data-step="2" data-fx="rise"><rect class="node navy" x="{cx}" y="{top - 52}" width="{cwid}" height="232" rx="12"/>'
             f'<text class="cd-k" x="{cx + 24}" y="{top - 14}">IF 2023 REPEATS</text>'
             f'<text class="cd-big" x="{cx + 24}" y="{top + 50}">NT${v}</text>'
             f'<text class="cd-m" x="{cx + 24}" y="{top + 90}">{pct(v / r["price"] - 1)} vs. NT${r["price"]:.0f}</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 124}">Mainstream ATM −15%</text>'
             f'<text class="cd-s" x="{cx + 24}" y="{top + 152}">Utilization ~60%</text></g>')
    # step 3: what drives the rating
    y3 = top + 200
    o.append(f'<g data-step="3" data-fx="rise"><rect class="card" x="{cx}" y="{y3}" width="{cwid}" height="{top + r0 + 5 * rh - gap - y3}" rx="12"/>'
             f'<rect class="card-bar c-hold" x="{cx}" y="{y3}" width="{cwid}" height="10" rx="5"/>'
             f'<text class="rk-ck" x="{cx + 24}" y="{y3 + 46}">WHAT DRIVES IT</text>'
             f'<text class="rk-ct" x="{cx + 24}" y="{y3 + 86}">Mainstream ATM</text>'
             f'<text class="rk-cs" x="{cx + 24}" y="{y3 + 124}">Flat in 2028:</text>'
             f'<text class="rk-cs b" x="{cx + 24}" y="{y3 + 154}">HOLD, NT${RISK_TP[0][1]}</text>'
             f'<text class="rk-cs" x="{cx + 24}" y="{y3 + 196}">Full-process 50% alone:</text>'
             f'<text class="rk-cs b" x="{cx + 24}" y="{y3 + 226}">NT${RISK_TP[4][0]}, above price</text></g>')
    o.append('</svg>')
    legend = (f'<span><i style="background:color-mix(in srgb,var(--c1) 30%,#fff)"></i>BUY ≥ {r["buy"]:.0f}</span>'
              f'<span><i style="background:color-mix(in srgb,var(--c3) 40%,#fff)"></i>HOLD {r["price"]:.0f}–{r["buy"]:.0f}</span>'
              f'<span><i style="background:color-mix(in srgb,#b91c1c 30%,#fff)"></i>SELL &lt; {r["price"]:.0f}</span>')
    return '\n'.join(o), legend


def risk_slide(chart_slide):
    r = RATING
    svg, legend = risk_chart()
    v23 = RISK_TP[3][4]
    return chart_slide("8-1 Risk: 2023 stress test", "Risk", f"If 2023 repeats, the target falls to ~NT${v23}; mainstream ATM, not full-process, drives the risk",
                       "2028E target price (NT$): mainstream ATM growth × full-process utilization", svg, legend,
                       "",   # source line removed at the presenter's request (12/08); method and anchors in the comment above RISK_COLS
                       "Now the risk. We stress-test the two parts of the forecast that capacity does not protect, using 2023, the last real downturn. "
                       "Click one: across the top, mainstream packaging and testing growth in 2028, from our plus 15 percent to minus 20; down the side, utilization of the new full-process lines, from our 91 percent to 50. "
                       f"Click two: in 2023, ATM revenue fell 15 percent and utilization was about 60 percent. If both repeat, the target falls to about {v23}, {abs(v23 / r['price'] - 1) * 100:.0f} percent below today. "
                       f"Click three: the rating is driven by mainstream ATM. If it merely stops growing, we are at HOLD, {RISK_TP[0][1]}; full-process alone, even at 50 percent, still gives {RISK_TP[4][0]}.")


def conclusion_slide(chart_slide):
    r = RATING
    up = (r["tp"] / r["price"] - 1) * 100
    return chart_slide("09 · Back to conclusion", "Back to conclusion", f"BUY, NT${r['tp']:.0f} (+{up:.0f}%): ASE's new capacity earns more than the price implies",
                       "12-month target price and rating bands (NT$), and the three key points behind the call", conclusion_chart(), "",
                       f"Rating bands: BUY at +10% or more (NT${r['buy']:.0f}), HOLD 0–10%, SELL below today's NT${r['price']:.0f} (TWSE close 4 Dec 2026). "
                       "Key points from sections 03–05; risk from 8-1; dividend from 6-2.",
                       f"Our conclusion: BUY, target {r['tp']:.0f}, {up:.0f} percent upside. Click one: anything above {r['buy']:.0f} is BUY, so we are in the BUY zone. "
                       "Click two: economics. New capacity should earn about 18 percent on capital; today's price implies 16.4. "
                       "Click three: duration. TSMC's back-end is short, so outsourcing stays, and full-process adds customers beyond TSMC. "
                       "Click four: competition. LEAP lifts ASE's share by about 11 points by 2028; Amkor is the rival to watch. "
                       "Click five: we watch mainstream demand, where a 2023 repeat means about 484, and a dividend funded with debt. Thank you.")


def build_sections(chart_slide, divider):
    """Return (governance_slides, valuation_slides) as HTML strings, in deck order."""
    sc_svg, sc_leg = gov_scorecard()
    dv_svg, dv_leg = dividend_chart()
    ev_svg, ev_leg, ratio_now, ratio_pb, pb_t = valuation_history_chart()
    _last = [r for r in csv.DictReader(open(DATA / 'valuation_weekly.csv', encoding='utf-8')) if r['forecast'] == '0'][-1]
    ev_now_txt, pb_now_txt = f"{float(_last['ev_ic']):.1f}", f"{float(_last['pb']):.1f}"
    tb_svg, tb_leg = target_build_chart()
    dcf_svg, dcf_leg = dcf_chart()
    mt_svg, mt_leg = methods_chart()
    div_sum, fcf_sum = sum(DIV_PAID[5:]), sum(FCF[5:])
    up = (TP["evic"] / PRICE - 1) * 100

    G = []
    G.append(divider("06", GOV, "Fair governance, stretched dividend",
                     "Family control is disclosed and litigation is clean; the flag is a 70% payout funded with debt during the capex cycle.",
                     '',
                     "Governance. Four of the five governance questions from class are fine; the one we flag is the dividend."))
    G.append(chart_slide("6-1 Governance check", GOV, "ASE passes four of five governance questions; the flag is a dividend above free cash flow",
                         "Five governance questions, answered from ASE's FY2025 annual report (Form 20-F)", sc_svg, sc_leg,
                         "Source: ASE FY2025 Form 20-F (filed 1 Apr 2026): Item 6 (directors, as of 18 Mar 2026), Item 7 (major shareholders), Item 8 (legal proceedings, dividend policy); team model for FCF.",
                         "Click one: three of nine directors are independent and the audit committee is all independent, but four seats are Chang family, so the board is a watch item, not a red flag. "
                         "Click two: no material litigation; the only case, a 2013 wastewater fine, was settled in 2024. "
                         "Click three: the one flag is the dividend."))
    G.append(chart_slide("6-2 Dividends vs FCF", GOV, "Since 2024 dividends exceed free cash flow, so ASE has borrowed to pay them",
                         "Cash dividends paid and free cash flow (NT$bn, left); payout ratio (right)", dv_svg, dv_leg,
                         "Source: team model (Model (C) rows 35, 94, 138, 173, 176, 177). Payout = dividends paid ÷ prior-year net income. 2026 dividend NT$6.6/share paid in 3Q26 (FY2025 20-F); 2026 FCF and end-2026 net debt include a 4Q estimate. FCF = operating + investing cash flow. 2027E no-new-debt payout = (end-2026 cash and ST investments NT$131.7bn + ESOP proceeds NT$4.0bn + 2027E FCF −NT$133.4bn) ÷ 2026 net income NT$93.5bn.",
                         "Click one: navy bars are dividends paid, 29 billion this year. "
                         "Click two: the orange line is the payout ratio, kept at about 70 percent since 2024. "
                         "Click three: teal is free cash flow. Since 2024 it no longer covers the dividend, because AI capex takes the cash: minus 168 billion this year. "
                         f"So ASE has borrowed to pay it, and net debt rose from {NET_DEBT[4]:.0f} to {NET_DEBT[7]:.0f} billion. "
                         "Click four: if the board keeps a 70 percent payout, it has to keep borrowing. Without new debt, cash left after 2027 capex supports only about a 2.5 percent payout."))

    V = []
    V.append(divider("07", VAL, f"NT${TP['evic']:.0f} target,<br>+{up:.0f}% upside",
                     f"EV/IC on ROIC is the primary method (NT${TP['evic']:.0f}); the DCF cross-check gives NT${TP['dcf']:.0f}.",
                     '',
                     f"Valuation. Our primary method, EV to invested capital against ROIC, gives a 12-month target of {TP['evic']:.0f}, {up:.0f} percent above 579. The DCF cross-check gives {TP['dcf']:.0f}."))
    V.append(chart_slide("7-1 EV/IC vs ROIC", VAL, "EV/IC is in line with ROIC; P/B is already ahead of ROE",
                         "Forward multiple (left) vs. forward return (right), weekly, 2019 – 2028E", ev_svg, ev_leg,
                         "Source: team model (Input_Data Q, R, W, Y, BM, BO; Valuation C31, C96–C97); TWSE weekly closes to 4 Dec 2026. Forecast: model ROIC / ROE (2028 has no 2029E, so it stays at 2028E); multiple = median ratio × return. IC = equity + debt − cash; ROIC = EBIAT incl. inv. income ÷ avg IC. 411 weeks.",
                         "ASE is capital-heavy, so we value it on the return it earns on capital. "
                         f"Click one: forward EV to invested capital has a median of 1.3 times since 2019; today it is {ev_now_txt}. "
                         "Click two: but ROIC rose too, from about 10 to 17 percent, and our model has 18 percent in 2028. "
                         f"Click three: so we use the ratio. The market has paid a median {EVIC['ratio']:.1f} times ROIC; today it pays {ratio_now:.1f}, close to history. So we assume no re-rating; the upside comes from higher ROIC. "
                         f"Click four: on price to book against ROE the stock already looks full, {ratio_pb:.1f} against a {PB_RATIO_MDN:.1f} median, but ROE is lifted by debt, so we use EV to invested capital."))
    V.append(chart_slide("7-2 EV/IC target", VAL, f"2028E ROIC of {EVIC['roic'] * 100:.0f}% × the {EVIC['ratio']:.1f}× median gives a target EV/IC of {EVIC['evic']:.2f}× and NT${EVIC['tp']:.0f}",
                         "EV/IC vs. ROIC target price, 12 months out (end-2027, on 2028E)", tb_svg, tb_leg,
                         "Source: team model (Valuation rows 78–97, column J = 2028E, the NTM year at the target date; Model (C) rows 50, 138, 142, 265). Price NT$579 = TWSE close on 4 Dec 2026.",
                         f"Click one: 2028 is the next twelve months at our target date. ROIC of {EVIC['roic'] * 100:.1f} percent times the {EVIC['ratio']:.1f} times median gives a target EV to invested capital of {EVIC['evic']:.2f} times. "
                         f"Click two: on {EVIC['ic'] / 1000:.1f} trillion of invested capital, that is {EVIC['ev'] / 1000:.1f} trillion of enterprise value. "
                         f"Click three: less {EVIC['nd']:.0f} billion of net debt, over 4.69 billion shares: {EVIC['tp']:.0f} dollars, {up:.0f} percent upside."))
    V.append(chart_slide("7-3 DCF", VAL, f"DCF gives NT${DCF['tp']:.0f}, in line with NT${TP['evic']:.0f} from EV/IC; {DCF['tv_share'] * 100:.0f}% of the value is in the terminal year",
                         f"WACC {DCF['wacc'] * 100:.2f}%, g {DCF['g'] * 100:.1f}%, long-run margin {DCF['opm'] * 100:.1f}%, terminal capex = D&A",
                         dcf_svg, dcf_leg,
                         "Source: team model (DCF rows 6–69). β 1.35, D/V 12% (end-2026E capital structure), Rf 1.96% (10-yr TGB), ERP 5.01% (Damodaran), Rd 3.6%, tax 18%; 2033E capex = D&A = 11.1% of sales. Value per share end-2026 NT$617 × (1 + Re 8.72%) − 2027E DPS = 12-month target.",
                         "The DCF is our cross-check: WACC 8 percent, terminal growth 2 percent. "
                         "Click one: free cash flow is negative in 2027 on 400 billion of capex, then turns positive as capex fades. "
                         f"Click two: {DCF['tv_share'] * 100:.0f} percent of the {DCF['ev'] / 1000:.1f} trillion EV is terminal value, which is why the DCF is only a cross-check. "
                         f"Click three: it gives {DCF['tp']:.0f}, within a dollar of EV to invested capital."))
    V.append(chart_slide("7-4 Methods", VAL, f"EV/IC (NT${TP['evic']:.0f}) and DCF (NT${TP['dcf']:.0f}) both sit well above the NT$579 share price",
                         "12-month target price, EV/IC vs. DCF (end-2027, on 2028E), NT$", mt_svg, mt_leg,
                         "Source: team model (Valuation C103–C109; DCF sensitivity rows 73–75 at g = 2.0%). EV/IC median from 411 weeks, Jan 2019 – Dec 2026. Price = TWSE close 4 Dec 2026.",
                         f"Click one: EV to invested capital gives {TP['evic']:.0f}. "
                         f"Click two: the DCF gives {TP['dcf']:.0f}; moving WACC half a point either way gives {DCF_WACC_RANGE[0]:.0f} to {DCF_WACC_RANGE[1]:.0f}, all above the 579 price. So our target is {TP['evic']:.0f}."))
    return '\n'.join(G), '\n'.join(V)


EXTRA_CSS = """
/* sections 06-08 (gov_val.py) */
.fig svg .card-bar.c-key{fill:var(--accent)}.fig svg .card-k{font-size:21px;font-weight:800;letter-spacing:.08em;fill:var(--accent)}
.fig svg .card-big{font-size:36px;font-weight:800;fill:var(--text-1);letter-spacing:-.01em}
.fig svg .card-big.cc{font-size:42px}.fig svg .card-big.cc .card-sub{font-size:26px}.fig svg .card-t.cc{font-size:28px}
.fig svg .card-big .card-sub{font-size:25px;font-weight:700;fill:var(--text-2)}
.fig svg .watch{fill:color-mix(in srgb,var(--c3) 18%,#fff);stroke:color-mix(in srgb,var(--c3) 45%,#fff);stroke-width:1.5}.fig svg .watch-k{font-size:21px;font-weight:800;letter-spacing:.08em;fill:#b45309}
.fig svg .rk-head{fill:var(--accent)}.fig svg .rk-head.hl{fill:var(--accent);stroke:var(--c3);stroke-width:6}
.fig svg .rk-ax{font-size:22px;font-weight:700;fill:var(--text-2)}
.fig svg .rk-h{font-size:28px;font-weight:800;fill:#fff}.fig svg .rk-hs{font-size:18px;font-weight:600;fill:#dbe3ee}
.fig svg .rk-eq{font-size:18px;fill:var(--text-3)}
.fig svg .rk-v{font-size:34px;font-weight:800}.fig svg .rk-p{font-size:18px;font-weight:600}
.fig svg .rk-v.z-buy,.fig svg .rk-p.z-buy{fill:var(--accent)}.fig svg .rk-v.z-hold,.fig svg .rk-p.z-hold{fill:#b45309}.fig svg .rk-v.z-sell,.fig svg .rk-p.z-sell{fill:#b91c1c}
.fig svg .rk-anchor{fill:none;stroke:var(--text-1);stroke-width:5}
.fig svg .rk-ck{font-size:21px;font-weight:800;letter-spacing:.06em;fill:#b45309}
.fig svg .rk-ct{font-size:30px;font-weight:800;fill:var(--text-1)}
.fig svg .rk-cs{font-size:22px;font-weight:600;fill:var(--text-2)}.fig svg .rk-cs.b,.fig svg .rk-cs .b{font-weight:800;fill:var(--text-1)}

.fig svg .zone.z-sell{fill:color-mix(in srgb,#b91c1c 18%,#fff)}.fig svg .zone.z-hold{fill:color-mix(in srgb,var(--c3) 22%,#fff)}.fig svg .zone.z-buy{fill:color-mix(in srgb,var(--c1) 18%,#fff)}
.fig svg .zone-t{font-size:24px;font-weight:800;letter-spacing:.12em}.fig svg .zone-t.z-sell{fill:#b91c1c}.fig svg .zone-t.z-hold{fill:#b45309}.fig svg .zone-t.z-buy{fill:var(--accent)}
.fig svg .lad-tick{stroke:var(--text-1);stroke-width:3}.fig svg .lad-tick.up{stroke:var(--c2);stroke-dasharray:6 5}
.fig svg .lad-lab{font-size:23px;font-weight:700;fill:var(--text-1)}.fig svg .lad-lab.up{fill:var(--c2)}
.fig svg .pin{stroke:var(--c1);stroke-width:4}.fig svg .pin-dot{fill:var(--c1);stroke:#fff;stroke-width:4}
.fig svg .pin-lab{font-size:40px;font-weight:800;fill:var(--c1);letter-spacing:-.01em}
.fig svg .card{fill:color-mix(in srgb,var(--bg) 55%,#fff)}
.fig svg .card-bar.c-sell,.fig svg .card-dot.c-sell{fill:#b91c1c}.fig svg .card-bar.c-hold,.fig svg .card-dot.c-hold{fill:var(--c3)}.fig svg .card-bar.c-up,.fig svg .card-dot.c-up{fill:var(--c2)}
.fig svg .card-h{font-size:34px;font-weight:800;letter-spacing:.06em}.fig svg .card-h.c-sell{fill:#b91c1c}.fig svg .card-h.c-hold{fill:#b45309}.fig svg .card-h.c-up{fill:var(--c2)}
.fig svg .card-s{font-size:21px;font-weight:600;fill:var(--text-2)}.fig svg .card-t{font-size:24px;font-weight:600;fill:var(--text-1)}
.fig svg .sc-row{fill:#e9eef5;stroke:#c9d3e0;stroke-width:1.5}.fig svg .sc-row.sc-hl{fill:color-mix(in srgb,var(--c3) 18%,#fff);stroke:color-mix(in srgb,var(--c3) 45%,#fff)}
.fig svg .sc-q{font-size:27px;font-weight:700;fill:var(--text-1)}
.fig svg .sc-f{font-size:25px;font-weight:600;fill:var(--text-1)}.fig svg .sc-f2{font-size:22px;fill:var(--text-2)}
.fig svg .vchip.v-ok{fill:var(--c1)}.fig svg .vchip.v-watch{fill:#fff;stroke:var(--c3);stroke-width:2.5}
.fig svg .vchip.v-neutral{fill:#fff;stroke:var(--text-3);stroke-width:2}.fig svg .vchip.v-flag{fill:var(--c3)}
.fig svg .vchip-t{font-size:23px;font-weight:800}.fig svg .vchip-t.v-ok,.fig svg .vchip-t.v-flag{fill:#fff}
.fig svg .vchip-t.v-watch{fill:#b45309}.fig svg .vchip-t.v-neutral{fill:var(--text-2)}
.fig svg .seat-fam{fill:var(--accent)}.fig svg .seat-mgt{fill:var(--muted)}.fig svg .seat-ind{fill:var(--c1)}
.fig svg .seg.navy{fill:var(--accent)}
.fig svg .seg.fcf.est{opacity:.4}
.fig svg .ln-pay{fill:none;stroke:var(--c3);stroke-width:5;stroke-linejoin:round}
.fig svg .dot-pay{fill:var(--c3);stroke:var(--bg);stroke-width:3}
.fig svg .pay-lab{font-size:24px;font-weight:800;fill:var(--c3)}.fig svg .ax-pay{fill:var(--c3)}.fig svg .ax-pay-rule{stroke:var(--c3);stroke-width:2}
.fig svg .nd-big{font-size:44px;font-weight:800;fill:var(--text-1);letter-spacing:-.02em}
.fig svg .callout-tx.sub{font-weight:500;font-size:22px;fill:#dbe3ee}
.fig svg .ts-main{fill:none;stroke:var(--c1);stroke-width:4;stroke-linejoin:round}
.fig svg .ts-roic{fill:none;stroke:var(--text-1);stroke-width:4;stroke-linejoin:round}
.fig svg .ts-main.fc,.fig svg .ts-roic.fc{stroke-dasharray:12 8}
.fig svg .pn-lab{font-size:22px;font-weight:800;fill:var(--text-1)}
.fig svg .end-lab{font-size:24px;font-weight:800}.fig svg .end-lab.c1{fill:var(--c1)}.fig svg .end-lab.c2{fill:var(--text-1)}
.fig svg .cd-k{font-size:21px;font-weight:700;fill:#dbe3ee;letter-spacing:.02em}
.fig svg .cd-big{font-size:56px;font-weight:800;fill:#fff;letter-spacing:-.02em}
.fig svg .cd-m{font-size:23px;font-weight:700;fill:#fff}.fig svg .cd-s{font-size:20px;fill:#dbe3ee}.fig svg .cd-s.b{font-weight:800;fill:#fff;font-size:22px}
.fig svg .mdn{stroke-width:2.5;stroke-dasharray:10 7}.fig svg .mdn.c1{stroke:var(--c1);fill:none}.fig svg .mdn.c2{stroke:var(--text-1);fill:none}
.fig svg .mdn-lab{font-size:22px;font-weight:700}.fig svg .mdn-lab.c1,.fig svg .now-lab.c1{fill:var(--c1)}.fig svg .mdn-lab.c2,.fig svg .now-lab.c2{fill:var(--text-1)}
.fig svg .now-lab{font-size:26px;font-weight:800}
.fig svg .dot-now{stroke:#fff;stroke-width:3}.fig svg .dot-now.c1{fill:var(--c1)}.fig svg .dot-now.c2{fill:var(--text-1)}
.fig svg .ax-l{fill:var(--c1)}.fig svg .ax-r{fill:var(--text-1)}
.fig svg .tick{stroke:var(--text-3);stroke-width:1.5}
.fig svg .node.navy{fill:var(--accent)}
.fig svg .node-big{font-size:38px;font-weight:800;fill:var(--text-1);letter-spacing:-.02em}.fig svg .node-big.on-dark{fill:#fff}
.fig svg .op{font-size:48px;font-weight:300;fill:var(--text-3)}
.fig svg .tp-big{font-size:72px;font-weight:800;fill:var(--c1);letter-spacing:-.03em}
.fig svg .rng{fill:color-mix(in srgb,var(--c1) 26%,transparent)}
.fig svg .rng-lab{font-size:22px;fill:var(--text-2)}
.fig svg .tp-val{font-size:26px;font-weight:700;fill:var(--text-2)}.fig svg .tp-val.main{font-size:30px;font-weight:800;fill:var(--text-1)}
"""

# ------------------------------------------------------------------ appendix A-4 to A-7 (12/08, Q&A back-up for 07 / 7-5)
from gov_val_appendix import appendix_slides, APPENDIX_CSS  # noqa: E402,F401  (imported last: it reads the constants above)
EXTRA_CSS += APPENDIX_CSS
