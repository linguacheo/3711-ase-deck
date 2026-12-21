"""Appendix A-18 to A-22: Q&A backup for sections 04-05 (林冠丞), added 12/18 (user).

A-18 how the 5-1 OSAT market share is built (Market share sheet).
A-19 ASE vs. Amkor CoWoS-class capacity behind 5-3 (GF Securities, 20 Oct 2026, Figure 2).
A-20 ASE's competitive edge and its weak spots, primary sources only. Potential new entrants from Outline.md
     appendix B are left out until they have sources.
A-21 SoIC vs. CoWoS, the backup for 5-3 click two (12/20, user).
A-22 peers: revenue mix, customers shared with ASE and what each still lacks, the backup for 5-2 (12/21, user).
Values are typed in from 3711_Model_Alltime_final.xlsx (15 Dec 2026 23:54) so the build needs no Excel.
"""
from company_economics import NAVY, BLUE, ORANGE, text, line, svg, swatches
from thesis_native import table, rect, y_grid, KA, MODEL_FILE

GRAY = 'var(--muted)'


# ------------------------------------------------------------------ A-18 market share build-up
# Market share sheet, columns G:J (2025, 2026E-2028E). US$bn.
def a18():
    rows = [('Global OSAT market (US$bn)', '48.6', '61.7', '78.3', '90.9', '2025: Gartner 2024 × growth; then sum of rows below'),
            ('  Market growth', '15.3%', '27.1%', '26.8%', '16.1%', 'Row 18'),
            ('ASE ATM (US$bn)', '12.4', '17.9', '26.6', '33.0', 'Model ATM revenue (mainstream + LEAP) ÷ FX'),
            ('  o/w LEAP', '1.6', '4.6', '10.4', '14.3', 'Same as A-8'),
            ('ASE share', '25.5%', '29.1%', '34.0%', '36.3%', 'ASE ATM ÷ global OSAT market (row 59)'),
            ('Amkor revenue (US$bn)', '6.7', '7.5', '8.5', '9.0', '2026E: 1–3Q actual + 4Q guide; 2027E consensus; 2028E company target'),
            ('Amkor share', '13.8%', '12.2%', '10.8%', '9.9%', 'Row 60'),
            ('7 other listed top-10 peers', '35.3%', '34.6%', '32.7%', '32.1%', 'JCET, TFME, PTI, Huatian, Hana Micron, KYEC, ChipMOS'),
            ('Outside the top 10', '25.4%', '24.2%', '22.5%', '21.7%', 'Grows with the listed peers (+21% / +18% / +12%)')]
    return table(('Step', '2025', '2026E', '2027E', '2028E', 'How it is built'), rows, (25, 9, 9, 9, 9, 39),
                 bold_rows=(0, 2), total_rows=(4,),
                 notes=(('LEAP is 53% / 67% / 62% of ASE’s added ATM revenue in 2026E / 2027E / 2028E (row 77): the share gain comes from LEAP.', True),))


# ------------------------------------------------------------------ A-19 ASE vs. Amkor capacity
# GF Securities (HK), ASE 3Q26 preview, 20 Oct 2026, Figure 2 "ASE/SPIL, Amkor CoWoS capacity forecast (kwpm)".
CAP_Q = ['3Q25', '4Q25', '4Q26', '4Q27', '4Q28']
CAP_ASE = [8, 9, 15, 45, 55]
CAP_AMKOR = [6, 6, 10, 25, 55]


def a19():
    x0, x1, yt, yb = 110, 1020, 50, 500
    sy = lambda v: yb - (yb - yt) * v / 60
    body = text(20, 22, 'kwpm, end of quarter', 21, 'var(--text-3)', 700)
    body += y_grid(x0, x1, sy, (0, 20, 40, 60), lambda v: f'{v}')
    gap = (x1 - x0) / len(CAP_Q)
    for k, q in enumerate(CAP_Q):
        cx = x0 + gap * (k + .5)
        for dx, v, col in ((-38, CAP_ASE[k], BLUE), (38, CAP_AMKOR[k], NAVY)):
            body += rect(cx + dx - 34, sy(v), 68, sy(0) - sy(v), col)
            body += text(cx + dx, sy(v) - 12, f'{v}', 24, col, 700, 'middle')
        body += text(cx, yb + 38, q, 22, 'var(--text-2)', 400, 'middle')
        r = CAP_ASE[k] / CAP_AMKOR[k]
        body += text(cx, yb + 72, f'{r:.1f}×', 22, NAVY if k != 3 else BLUE, 800 if k == 3 else 600, 'middle')
    body += text(x0 - 16, yb + 72, 'ASE ÷ Amkor', 19, 'var(--text-3)', 600, 'end')
    side = line(1080, 10, 1080, 590, width=2)
    pts = (('1.8×', BLUE, 'ASE vs. Amkor, 4Q27', 'The “almost twice” on 5-3'),
           ('4Q28', NAVY, 'Amkor catches up at 55 kwpm', 'US plant starts production in 2028'),
           ('592k', ORANGE, 'ASE 2028E full-process wafers', '48→55 kwpm by quarter × ~95% shipped × 3'))
    for i, (big, col, a, b) in enumerate(pts):
        y = 70 + 190 * i
        side += text(1120, y + 30, big, 50, col, 800)
        side += text(1120, y + 76, a, 23, NAVY, 700) + text(1120, y + 110, b, 20, 'var(--text-2)', 450)
        if i < 2:
            side += line(1120, y + 150, 1580, y + 150, width=1.5)
    return svg(body + side, 'ASE and Amkor CoWoS-class capacity, 3Q25 to 4Q28, GF Securities estimate')


# ------------------------------------------------------------------ A-20 competitive edge and weak spots
def a20():
    rows = [('Edge', 'Investment capacity', '2026 capex US$11.5bn (raised from 10.5), about 4.6× Amkor’s ~US$2.5bn', 'ASE 3Q26 call p.15; Amkor 3Q26 release'),
            ('Edge', 'Scale in testing', '2025 testing revenue US$2.3bn, about 2.1× KYEC', 'ASE FY2025 20-F; KYEC investor updates'),
            ('Edge', 'One-stop LEAP', 'WoS, full-process, wafer sort and CPO all sit inside LEAP', 'ASE 3Q26 call p.13'),
            ('Edge', 'Margin', '3Q26 ATM gross margin 30.6% vs. Amkor 18.3% (A-17)', 'ASE 3Q26 results; Amkor 3Q26 release'),
            ('Weak spot', 'Testing margin', '2025 testing gross margin 31.0% vs. KYEC 35.8%', 'ASE FY2025 20-F; KYEC investor updates'),
            ('Weak spot', 'Floor space', 'Space-limited: assembly first; in test, wafer probe before final test', 'ASE 3Q26 call p.18'),
            ('Weak spot', 'Capital intensity', 'FCF negative 2025–27E; capex funded with debt (6-2, A-3)', 'Team model')]
    return table(('', 'Area', 'Evidence', 'Source'), rows, (11, 19, 45, 25), text_cols=(0, 1, 2),
                 notes=(('Edge = capacity and qualification lock-in, not proprietary technology. The long-term risk is TSMC keeping higher-value steps (SoIC), see 5-3.', True),))


# ------------------------------------------------------------------ A-21 SoIC vs. CoWoS (12/20, user: keep 5-3 short, explain here)
# 先進封裝技術總表.xlsx: 製程優劣比較 rows 9, 31 (TSMC 56x / 5x claim, A61); LEAP拆分與台積電 row 45 (Nomura SoIC capacity);
# 先進封裝總表 rows 19, 24 (MI300, silicon photonics). CoWoS capacity: model Sales-buildup row 77 (Morgan Stanley).
def a21():
    rows = [('How chips connect', 'Side by side on a silicon interposer, linked by micro-bumps', 'Stacked directly, bump-less Cu-to-Cu hybrid bonding'),
            ('Who does it', 'TSMC does chip-on-wafer; on-substrate is outsourced (ASE WoS)', 'All inside TSMC’s fab; OSATs cannot do hybrid bonding today'),
            ('Performance', 'Baseline', 'TSMC claims 56× interconnect density, 5× energy efficiency'),
            ('TSMC capacity', '130 → 260 kwpm, end-2026E → end-2028E (MS)', '~5 kwpm end-2025 → >40 kwpm end-2028 (Nomura)'),
            ('In products', 'Hosts the SoIC stack in AI chips', 'AMD MI300 (SoIC-X on CoWoS); NVIDIA CPO switches'),
            ('What it means for ASE', 'ASE does the on-substrate step and test', 'No direct work; the stack still goes into CoWoS')]
    return table(('', 'CoWoS (2.5D)', 'SoIC (3D)'), rows, (20, 38, 42), text_cols=(0, 1, 2),
                 notes=(('SoIC adds a layer on top of CoWoS, not a replacement; ASE loses work only with SoIC-only packages, after 2030 (5-3).', True),))


# ------------------------------------------------------------------ A-22 peers: revenue mix, shared customers, what is missing (12/21, user)
# 先進封裝技術總表.xlsx: 市占與客戶（官方來源）rows 32-41, 61-62; Amkor營收組成; 日月光營收組成 row 57. JCET mix: 2025 annual report p.9.
# Shared customers = named in the customer's or the peer's own documents only; broker-only links (AMD at Amkor / PTI) are left out.
def a22():
    rows = [('ASE (ATM)', 'Comm. 38%, computing 34%, auto/consumer/other 28% (3Q26)', '–', '–', '–'),
            ('Amkor', 'Comm. 37%, computing 26%, auto/industrial 22%, consumer 15% (3Q26)', 'Apple, Qualcomm, NVIDIA, TSMC', 'Scale: 25 vs. 45 kwpm at end-2027', 'Already the main rival'),
            ('JCET', 'Comm. 36%, consumer 24%, computing 21%, auto 10%, industrial/medical 9% (2025)', 'Apple, Qualcomm', 'Disclosed TSMC or US AI orders', 'TSMC orders disclosed'),
            ('TFME', 'Top customer 52%; end-market split not found (2025)', 'AMD', 'Disclosed 2.5D work', 'AMD awards it 2.5D'),
            ('Powertech', 'Memory ~48% (3Q26)', 'None named in filings we checked', 'Panel-level fan-out in volume', '2027 ramp on time, with AI orders'),
            ('Huatian', 'China 63.5%; end-market split not found (2025)', 'Does not name customers', 'Global AI customers', 'Wins a global AI customer')]
    return table(('Company', 'Revenue mix', 'Customers shared with ASE', 'Still lacks in AI', 'What would change our view'), rows, (11, 31, 20, 19, 19),
                 text_cols=(0, 1, 2, 3, 4), bold_rows=(1,),
                 notes=(('A shared customer does not mean the same order. End markets are defined differently by each company, so compare direction only.', True),))


def build_slides(cs):
    return [
        cs('A-18 Market share build-up', KA, 'ASE’s share gain to 36% by 2028E comes from LEAP, not from mainstream ATM',
           'How 5-1 is built: global OSAT market, ASE ATM and peers  |  US$bn and % of the market', a18(), '',
           f'Source: {MODEL_FILE}, Market share rows 7–22, 49–68, 77; Gartner (OSAT market 2023–24); 2025 extrapolated; '
           'peers 2026E–28E from 3711_同業營收預測.xlsx (consensus and broker estimates, so peer shares are our inference).', ''),
        cs('A-19 ASE vs. Amkor capacity', KA, 'ASE has 1.8× Amkor’s CoWoS-class capacity in 4Q27; Amkor catches up by 4Q28',
           'CoWoS-class capacity, ASE/SPIL vs. Amkor (kwpm)  |  broker estimate', a19(),
           swatches([('ASE / SPIL', BLUE), ('Amkor', NAVY)]),
           'Source: GF Securities (HK), ASE 3Q26 preview, 20 Oct 2026, Figure 2 (single broker estimate). Amkor 2026 investor day (Arizona plant from 2028). '
           f'592k: {MODEL_FILE}, Sales-buildup rows 67, 93, 95.', ''),
        cs('A-20 Competitive edge', KA, 'ASE wins on scale and one-stop LEAP; it trails on test margin and space',
           'Evidence from company filings and calls', a20(), '',
           'Sources: ASE 3Q26 earnings call transcript and results (29 Oct 2026); ASE FY2025 Form 20-F (Item 5); '
           'Amkor 3Q26 earnings release (26 Oct 2026); KYEC 4Q25 investor update; team model.', ''),
        cs('A-21 SoIC vs. CoWoS', KA, 'SoIC stacks chips inside TSMC, yet still feeds into CoWoS',
           'CoWoS (2.5D) vs. SoIC (3D): how they differ and what each means for ASE', a21(), '',
           'Sources: TSMC 3DFabric technology pages (SoIC vs. CoWoS density and efficiency are TSMC’s claims); Nomura (SoIC capacity); '
           f'{MODEL_FILE}, Sales-buildup row 77 (Morgan Stanley CoWoS capacity); AMD and NVIDIA product disclosures; team file 先進封裝技術總表.xlsx.', ''),
        cs('A-22 Peer mix and customers', KA, 'Peers share customers with ASE, but only Amkor meets it head-on in AI today',
           'Revenue mix, shared customers and what each peer still lacks', a22(), '',
           'Sources: ASE and Amkor 3Q26 results; 2025 annual reports of JCET (p.9), TFME and Huatian; Powertech 3Q26 call; Amkor and Qualcomm 10-K; AMD FY2025 10-K; '
           'Apple Supplier List FY2023; NVIDIA (Apr 2025) and Amkor (2026) announcements; GF Securities (capacity). “Still lacks” and “What would change our view” are the team’s judgement.', ''),
    ]
