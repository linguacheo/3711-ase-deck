"""Chapters 02-03 and appendix A-8 to A-11, rebuilt natively in the Navy Card style (12/09).

Replaces the PNG pages exported from ASE_Investment_Thesis_Final_bn.pptx and ASE_Appendix.pptx
(still kept in _build/source and assets/investment-thesis-pptx for reference). Every number below is
the one printed on those pages, which come from the same team model (3711_Model_Final_latest_line.xlsx;
the PPTX footers called it 3711_Model_Alltime.xlsx). Where the model snapshot holds the series
(LEAP mix, ATM GM, cash flow), the snapshot is used so the pages cannot drift from A-2 / 6-2.

Colour meaning, fixed across these pages:
  ASE / ASE-side volume ... var(--c1) blue        LEAP / full process / non-TSMC demand ... var(--c2) teal
  TSMC, peers, non-LEAP ... var(--muted) gray     EMS, net income ... navy        ATM gross margin ... orange
Animation: step 0 title; step 1 the main figure; step 2 the takeaway. Appendix tables show at once.
"""
import json

from company_economics import (MODEL, SOURCE as CE_SOURCE, NAVY, ORANGE, TEAL, BLUE, esc, text, lines, rect,
                               line, group, svg, swatches)
from company_economics_pptx import ROOT

PPTX = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))
MUTED, SOFT, PALE, INK2 = 'var(--muted)', '#e8eef8', '#f4f6f9', 'var(--text-2)'
MODEL_FILE = '3711_Model_Final_latest_line.xlsx'
K02, K03, KA = 'Company overview', 'Investment thesis 1 · LEAP growth', 'Appendix'


def _notes_by_label():
    """Source notes from the PPTX. From source slide 8 on, each page's notes were saved one page early."""
    s = {x['source_slide']: x['notes'] for x in PPTX['slides']}
    fix = lambda ps: [p.replace('3711_Model_Alltime.xlsx', MODEL_FILE) for p in ps]
    out = {k: fix(s[n]) for k, n in (('2-1', 1), ('2-2', 2), ('2-3', 3), ('2-4', 4), ('2-5', 5))}
    out.update({k: fix(s[n]) for k, n in (('3-4', 8), ('3-5', 9), ('3-6', 10), ('3-7', 11), ('3-8', 12), ('3-9', 13))})
    return out


NOTES = _notes_by_label()


def notes(label, *extra):
    return ''.join(f'<p>{esc(p)}</p>' for p in NOTES.get(label, []) + list(extra) if p.strip())


def arrow(x1, y, x2, color=MUTED, width=3):
    return (line(x1, y, x2 - 4, y, color, width) +
            f'<path d="M{x2 - 12},{y - 8} L{x2},{y} L{x2 - 12},{y + 8}" style="fill:none;stroke:{color};stroke-width:{width}"/>')


def down_arrow(x, y1, y2, color=MUTED, width=3):
    return (line(x, y1, x, y2 - 4, color, width) +
            f'<path d="M{x - 8},{y2 - 12} L{x},{y2} L{x + 8},{y2 - 12}" style="fill:none;stroke:{color};stroke-width:{width}"/>')


def bars_g(body, step=1, delay=0):
    return f'<g data-step="{step}" data-fx="grow-y" data-delay="{delay:.2f}">{body}</g>'


def y_grid(x0, x1, sy, ticks, fmt=lambda v: f'{v:,}', right=False):
    out = ''
    for v in ticks:
        out += line(x0, sy(v), x1, sy(v)) + text((x1 + 16) if right else (x0 - 16), sy(v) + 8, fmt(v), 21, 'var(--text-3)',
                                                 anchor='start' if right else 'end')
    return out


# ------------------------------------------------------------------ icons (redrawn from the PPTX originals, 48-unit box)
_ICON = {
    'chip': '<rect x="11" y="11" width="26" height="26" rx="2" style="fill:{c}"/><rect x="17" y="17" width="14" height="14" style="fill:{bg}"/>'
            + ''.join(f'<rect x="{v}" y="4" width="3" height="7" style="fill:{{c}}"/><rect x="{v}" y="37" width="3" height="7" style="fill:{{c}}"/>'
                      f'<rect x="4" y="{v}" width="7" height="3" style="fill:{{c}}"/><rect x="37" y="{v}" width="7" height="3" style="fill:{{c}}"/>'
                      for v in (15, 22.5, 30)),
    'wafer': '<circle cx="24" cy="24" r="20" style="fill:none;stroke:{c};stroke-width:3"/>'
             + ''.join(f'<line x1="{v}" y1="10" x2="{v}" y2="38" style="stroke:{{c}};stroke-width:1.5"/><line x1="10" y1="{v}" x2="38" y2="{v}" style="stroke:{{c}};stroke-width:1.5"/>' for v in (17, 24, 31)),
    'package': '<rect x="15" y="8" width="18" height="8" style="fill:{c2}"/><rect x="10" y="16" width="28" height="9" style="fill:#9fb3c8"/>'
               '<rect x="5" y="25" width="38" height="8" style="fill:{c}"/>' + ''.join(f'<circle cx="{v}" cy="38" r="2.6" style="fill:{{c2}}"/>' for v in (10, 17, 24, 31, 38)),
    'server': ''.join(f'<rect x="5" y="{y}" width="38" height="10" rx="1.5" style="fill:{{c}}"/><circle cx="37" cy="{y + 5}" r="2" style="fill:{{bg}}"/>' for y in (7, 19, 31)),
    'building': '<rect x="12" y="5" width="24" height="38" rx="1.5" style="fill:{c}"/>'
                + ''.join(f'<rect x="{x}" y="{y}" width="5" height="5" style="fill:{{bg}}"/>' for x in (17, 26) for y in (11, 20, 29)),
    'dollar': '<text x="24" y="37" text-anchor="middle" style="font:800 36px Inter,sans-serif;fill:{c}">$</text>',
    'trend': '<path d="M6,6 V42 H42" style="fill:none;stroke:{c};stroke-width:3"/><path d="M11,34 L20,24 L27,29 L40,14" style="fill:none;stroke:{c};stroke-width:3.5;stroke-linejoin:round"/>'
             '<path d="M32,13 H41 V22" style="fill:none;stroke:{c};stroke-width:3.5"/>',
    'factory': '<path d="M5,43 V14 H13 V24 L22,18 V24 L31,18 V24 L43,17 V43 Z" style="fill:{c}"/>'
               + ''.join(f'<rect x="{x}" y="31" width="5" height="5" style="fill:{{bg}}"/>' for x in (11, 21, 31)),
    'clock': '<circle cx="24" cy="24" r="18" style="fill:none;stroke:{c};stroke-width:4"/><path d="M24,13 V24 L31,30" style="fill:none;stroke:{c};stroke-width:4;stroke-linecap:round"/>',
    'layers': ''.join(f'<rect x="7" y="{y}" width="34" height="5" rx="1" style="fill:{{c}}"/>' for y in (13, 21.5, 30)),
    'scale': '<path d="M24,7 V40 M14,41 H34 M9,13 H39" style="fill:none;stroke:{c};stroke-width:3"/>'
             '<path d="M9,13 L4,27 H14 Z M39,13 L34,27 H44 Z" style="fill:none;stroke:{c};stroke-width:2.5;stroke-linejoin:round"/>',
    'swap': '<path d="M8,17 H38 M31,10 L38,17 L31,24 M40,31 H10 M17,24 L10,31 L17,38" style="fill:none;stroke:{c};stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round"/>',
    'link': '<path d="M5,14 H20 L28,30 H43" style="fill:none;stroke:{c};stroke-width:7;stroke-linejoin:round"/>',
}


def icon(name, cx, cy, size=64, c=BLUE, bg=None, c2=TEAL):
    """Icon centred on (cx, cy); with bg, sits in a filled circle like the PPTX originals."""
    k = size / 48
    inner = _ICON[name].format(c=c, c2=c2, bg=bg or '#fff')
    disc = f'<circle cx="{cx}" cy="{cy}" r="{size * .82:.1f}" style="fill:{bg}"/>' if bg else ''
    return disc + f'<g transform="translate({cx - 24 * k:.1f},{cy - 24 * k:.1f}) scale({k:.3f})">{inner}</g>'


# ------------------------------------------------------------------ 2-1 value chain
def value_chain():
    stages = [('01', 'IC design', '', 'chip'), ('02', 'Wafer fabrication', '', 'wafer'),
              ('03', 'Packaging & testing', 'ASE / Amkor / JCET / PTI', 'package'), ('04', 'System integration', '', 'server')]
    w, gap = 330, 80
    body = ''
    for k, (n, name, firms, ic) in enumerate(stages):
        x = 20 + k * (w + gap)
        ase = k == 2
        part = rect(x, 10, w, 220, SOFT if ase else PALE, 10, BLUE if ase else 'none')
        part += text(x + 24, 50, n, 22, BLUE if ase else 'var(--text-3)', 700)
        part += icon(ic, x + w / 2, 76, 76, BLUE if ase else NAVY, c2=TEAL)
        part += text(x + w / 2, 162, name, 31, BLUE if ase else NAVY, 700, 'middle')
        if firms:
            part += text(x + w / 2, 206, firms, 21, BLUE, 600, 'middle')
        if k < 3:
            part += arrow(x + w + 12, 120, x + w + gap - 12)
        body += part
    body = group(body, 1)
    cx = 20 + 2 * (w + gap) + w / 2
    split = line(cx, 230, cx, 262, BLUE, 2.5) + line(400, 262, 1200, 262, BLUE, 2.5)
    split += down_arrow(400, 262, 300, BLUE, 2.5) + down_arrow(1200, 262, 300, BLUE, 2.5)
    for x, name, desc, ic in ((20, 'Packaging', ['Die integration, interconnection,', 'protection and thermal management'], 'package'),
                              (820, 'Testing', ['Wafer probing, final testing', 'and reliability verification'], 'chip')):
        split += rect(x, 300, 760, 200, PALE, 10) + icon(ic, x + 90, 400, 84, NAVY, c2=TEAL)
        split += text(x + 180, 362, name, 34, NAVY, 700) + lines(x + 180, 412, desc, 27, INK2, gap=38)
    body += group(split, 2, 'rise')
    return svg(body, 'The semiconductor value chain and where ASE works')


# ------------------------------------------------------------------ 2-2 group structure
RAW_22 = {'2024A': ([321291.0, 271293.0, 2826.0], [72133.8, 24307.4, 490.5]),
          '2025A': ([385313.0, 257194.0, 2880.0], [90332.9, 23522.6, 337.4]),
          '2026E': ([569562.0, 312766.0, 2464.8], [166281.1, 27449.3, 323.1]),
          '2027E': ([851044.9, 340369.0, 2435.2], [272413.3, 30538.5, 303.5]),
          '2028E': ([1054132.7, 357499.1, 2433.7], [343552.8, 32124.5, 312.9])}   # Sales-buildup CQ:CU (PPTX 2-2 notes), NT$mn


def mix22(i):
    return {y: [v / sum(vals[i]) * 100 for v in vals[i]] for y, vals in RAW_22.items()}


def group_structure():
    body = rect(20, 20, 470, 96, NAVY, 8) + text(255, 62, 'ASE Technology Holding', 30, '#fff', 700, 'middle')
    body += text(255, 98, '3711 TT', 22, '#fff', 400, 'middle')
    body += line(255, 116, 255, 146, MUTED, 2) + line(132, 146, 378, 146, MUTED, 2)
    body += down_arrow(132, 146, 172, MUTED, 2) + down_arrow(378, 146, 172, MUTED, 2)
    for x, name, firms, gm, col in ((20, 'ATM', 'ASE / SPIL', '30.6%', BLUE), (265, 'EMS', 'USI', '8.3%', NAVY)):
        body += rect(x, 172, 225, 130, SOFT if col == BLUE else PALE, 8)
        body += text(x + 112, 226, name, 32, col, 700, 'middle') + text(x + 112, 270, firms, 22, INK2, 400, 'middle')
        body += text(x + 112, 420, gm, 56, col, 700, 'middle') + text(x + 112, 458, name, 22, INK2, 400, 'middle')
    body += text(20, 356, '3Q26 segment gross margin', 23, INK2, 600)
    body = group(body, 1) + line(545, 10, 545, 540, 'var(--grid)', 1.5)
    x0, x1 = 700, 1480
    cols = (BLUE, NAVY, MUTED)
    for i, (title, top, step) in enumerate((('Revenue mix', 24, 1), ('Gross profit mix', 300, 2))):
        part = text(590, top + 6, title, 27, NAVY, 700)
        for r, (yr, vals) in enumerate(mix22(i).items()):
            y = top + 28 + r * 46
            part += text(590, y + 26, yr, 22, INK2)
            x = x0
            for j, v in enumerate(vals):
                wd = (x1 - x0) * v / 100
                part += rect(x, y, wd, 34, cols[j])
                if j < 2:
                    part += text(x + wd / 2, y + 25, f'{v:.1f}%', 21, '#fff', 700, 'middle')
                x += wd
            part += text(1500, y + 25, f'{vals[2]:.1f}%', 19, 'var(--text-3)')
        body += f'<g data-step="{step}" data-fx="grow-x">{part}</g>'
    return svg(body, 'ASE group structure, revenue and gross profit mix 2024A to 2028E')


# ------------------------------------------------------------------ 2-3 ATM portfolio and LEAP mix
def leap_mix():
    left = text(20, 40, 'ATM = assembly, testing & materials', 22, INK2, 600)
    for y, name, col, rows in ((70, 'LEAP', TEAL, (('Leading packaging', 'WoS / full process / other'), ('Leading testing', 'Advanced CP / FT'))),
                               (305, 'Non-LEAP', NAVY, (('Mainstream packaging', 'FC / FCBGA / WB / QFN / SiP'), ('Testing & others', 'Mainstream testing / materials')))):
        left += rect(20, y, 470, 210, PALE, 8) + rect(20, y, 6, 210, col) + text(50, y + 48, name, 32, col, 700)
        for k, (a, b) in enumerate(rows):
            left += text(50, y + 98 + k * 70, a, 24, NAVY, 600) + text(50, y + 128 + k * 70, b, 21, INK2)
    body = group(left, 1) + line(545, 10, 545, 540, 'var(--grid)', 1.5)
    mix, gm, yrs = MODEL['leap_mix'], MODEL['atm_gross_margin'], ['2024', '2025', '2026E', '2027E', '2028E']
    x0, x1, yt, yb = 680, 1430, 50, 470
    sy = lambda p: yb - (yb - yt) * p
    gy = lambda p: yb - (yb - yt) * p / .4
    body += y_grid(x0, x1, sy, (0, .25, .5, .75, 1), lambda v: f'{v * 100:.0f}%')
    for v in (0, .1, .2, .3, .4):
        body += text(x1 + 16, gy(v) + 8, f'{v * 100:.0f}%', 21, ORANGE)
    xs = [x0 + (x1 - x0) * (k + .5) / 5 for k in range(5)]
    bars = ''
    for x, yr, s in zip(xs, yrs, mix):
        bars += rect(x - 50, yt, 100, yb - yt, MUTED) + rect(x - 50, sy(s), 100, yb - sy(s), TEAL)
        bars += text(x, sy(s) + 30 if s > .1 else sy(s) - 12, f'{s * 100:.1f}%', 22, '#fff' if s > .1 else TEAL, 700, 'middle')
        body += text(x, yb + 38, yr, 22, INK2, 400, 'middle')
    body += bars_g(bars, 1)
    path = 'M' + ' L'.join(f'{x:.1f},{gy(v):.1f}' for x, v in zip(xs, gm))
    ln = f'<path d="{path}" style="fill:none;stroke:{ORANGE};stroke-width:4"/>'
    for x, v in zip(xs, gm):
        ln += f'<circle cx="{x:.1f}" cy="{gy(v):.1f}" r="6" style="fill:{ORANGE}"/>'
        ln += rect(x - 44, gy(v) - 46, 88, 32, '#fff', 4) + text(x, gy(v) - 22, f'{v * 100:.1f}%', 21, ORANGE, 700, 'middle')
    body += f'<g data-step="2" data-fx="draw">{ln}</g>'
    return svg(body, 'ATM portfolio and LEAP share of ATM revenue with ATM gross margin, 2024 to 2028E')


# ------------------------------------------------------------------ 2-4 business model
def business_model():
    body = ''
    for k, (name, sub, ic) in enumerate((('Customers', 'Fabless / foundry / IDM', 'building'), ('ASE', 'Packaging & testing', 'chip'),
                                         ('Service revenue', 'Packaging & testing fees', 'dollar'))):
        x = 20 + k * 540
        ase = k == 1
        body += rect(x, 10, 480, 210, SOFT if ase else PALE, 10, BLUE if ase else 'none')
        body += icon(ic, x + 240, 66, 50, BLUE if ase else TEAL, '#fff' if ase else '#e3f1ef')
        body += text(x + 240, 154, name, 36, BLUE if ase else NAVY, 700, 'middle') + text(x + 240, 196, sub, 23, INK2, 400, 'middle')
        if k < 2:
            body += arrow(x + 492, 115, x + 528)
    body = group(body, 1)
    why = text(20, 288, 'Why customers outsource', 27, NAVY, 700) + line(20, 308, 1580, 308, 'var(--grid)', 1.5)
    for k, (name, desc, ic) in enumerate((('Technology expertise', ['Fabless firms keep to chip design;', 'ASE brings the packaging know-how'], 'chip'),
                                          ('Capital efficiency', ['Utilization and fixed-cost risk', 'move to the OSAT'], 'trend'),
                                          ('Capacity flexibility', ['Foundries and IDMs add qualified', 'capacity when demand moves'], 'factory'))):
        x = 20 + k * 540
        why += icon(ic, x + 44, 392, 46, TEAL, '#e3f1ef') + text(x + 110, 380, name, 29, NAVY, 700) + lines(x + 110, 426, desc, 23, INK2, gap=34)
    body += group(why, 2, 'rise')
    return svg(body, 'ASE business model and why customers outsource')


# ------------------------------------------------------------------ 2-5 revenue drivers
ICONS25 = ((('trend', 'factory'), ('chip', 'clock')), (('layers', 'scale'), ('chip', 'scale')))   # as in the PPTX


def revenue_drivers():
    x0, cw = 300, 640
    body = ''
    for k, name in enumerate(('Packaging', 'Testing')):
        x = x0 + k * (cw + 20)
        body += rect(x, 20, cw, 70, NAVY, 6) + text(x + cw / 2, 66, name, 30, '#fff', 700, 'middle')
    rows = (('Volume (Q)', TEAL, (('End-market / outsourcing demand', 'Capacity & utilization'), ('Chip shipments', 'Test time / frequency / utilization'))),
            ('Price (P)', BLUE, (('Process complexity / scope', 'Supply & demand'), ('Test complexity / equipment', 'Supply & demand'))))
    for r, (name, col, cells) in enumerate(rows):
        y = 110 + r * 200
        part = rect(20, y, 1560, 180, PALE, 6) + text(50, y + 102, name, 32, col, 700)
        for k, (a, b) in enumerate(cells):
            x = x0 + k * (cw + 20) + 36
            for j, t in enumerate((a, b)):
                yy = y + 66 + j * 52
                part += icon(ICONS25[r][k][j], x + 18, yy, 30, col, '#fff') + text(x + 58, yy + 10, t, 27, NAVY, 600)
        body += group(part, r + 1, 'rise')
    body += text(20, 560, 'Revenue = volume × effective price. Testing can be billed by time, unit or service.', 22, 'var(--text-3)')
    return svg(body, 'What determines packaging and testing revenue')


# ------------------------------------------------------------------ 3-2 CoWoS cross-section
def _hbm(x, y, w, layers=5, h=24, gap=6):
    return ''.join(rect(x, y + i * (h + gap), w, h, TEAL if i % 2 == 0 else '#7cc4bd') for i in range(layers))


def _bumps(x0, x1, y, n, r, col):
    step = (x1 - x0) / (n - 1)
    return ''.join(f'<circle cx="{x0 + i * step:.1f}" cy="{y}" r="{r}" style="fill:{col}"/>' for i in range(n))


def cowos():
    sch = rect(20, 20, 1000, 520, PALE, 10) + text(50, 66, 'CoWoS-S package (schematic, not to scale)', 23, INK2, 600)
    sch += rect(90, 412, 860, 64, '#5b6b80', 4) + text(520, 452, 'Package substrate', 25, '#fff', 700, 'middle')
    sch += _bumps(110, 930, 492, 13, 9, MUTED) + _bumps(130, 910, 396, 15, 8, '#c59a5b')
    sch += rect(110, 336, 820, 50, '#9fb3c8', 4) + text(520, 370, 'Silicon interposer', 24, NAVY, 700, 'middle')
    sch += _bumps(150, 890, 322, 19, 6, '#c59a5b')
    sch += _hbm(140, 160, 150) + _hbm(750, 160, 150) + text(215, 145, 'HBM', 25, TEAL, 700, 'middle') + text(825, 145, 'HBM', 25, TEAL, 700, 'middle')
    sch += rect(320, 160, 400, 144, BLUE, 4) + text(520, 226, 'GPU / AI', 32, '#fff', 700, 'middle') + text(520, 266, 'accelerator', 32, '#fff', 700, 'middle')
    body = group(sch, 1)
    right = ''
    for k, (name, desc) in enumerate((('GPU–HBM integration', 'Logic and memory in one package'),
                                      ('High memory bandwidth', 'Short, wide links to the HBM stacks'),
                                      ('High-density interconnect', 'Fine-pitch wiring in the interposer'))):
        y = 90 + k * 160
        right += icon(('chip', 'swap', 'link')[k], 1130, y + 4, 50, TEAL, '#e3f1ef') + text(1200, y, name, 29, NAVY, 700) + text(1200, y + 42, desc, 22, INK2)
        if k < 2:
            right += line(1090, y + 90, 1580, y + 90, 'var(--grid)', 1.5)
    body += group(right, 2, 'rise')
    return svg(body, 'CoWoS-S cross-section and why AI chips need it')


# ------------------------------------------------------------------ 3-3 CoWoS variants
def _variant(x, w, kind):
    out = _hbm(x + 30, 60, 80, 4, 16, 5) + _hbm(x + w - 110, 60, 80, 4, 16, 5)
    out += rect(x + 130, 64, w - 260, 70, BLUE, 3) + text(x + w / 2, 108, 'Logic', 24, '#fff', 700, 'middle')
    out += _bumps(x + 30, x + w - 30, 148, 16, 4, NAVY)
    if kind == 'S':
        out += rect(x + 15, 158, w - 30, 50, '#7f8ea2', 3) + ''.join(line(x + 15 + i * (w - 30) / 6, 160, x + 15 + i * (w - 30) / 6, 206, '#fff', 1.5) for i in range(1, 6))
    else:
        out += rect(x + 15, 158, w - 30, 50, '#efd9b0', 3) + ''.join(line(x + 25, 170 + i * 12, x + w - 25, 170 + i * 12, '#c08a3e', 1.5) for i in range(3))
        if kind == 'L':
            out += rect(x + 100, 166, 90, 32, '#7f8ea2') + rect(x + w - 190, 166, 90, 32, '#7f8ea2')
    out += _bumps(x + 30, x + w - 30, 222, 12, 6, MUTED)
    out += rect(x + 5, 234, w - 10, 40, '#5b6b80', 3) + text(x + w / 2, 262, 'Package substrate', 20, '#fff', 700, 'middle')
    return out


def cowos_variants():
    body = ''
    w = 500
    for k, (name, kind, inter, ase) in enumerate((('CoWoS-S', 'S', 'Silicon interposer', '2.5D IC'),
                                                  ('CoWoS-R', 'R', 'RDL interposer', 'FOCoS'),
                                                  ('CoWoS-L', 'L', 'RDL + local silicon bridge', 'FOCoS-Bridge'))):
        x = 20 + k * (w + 30)
        tsmc = text(x + w / 2, 30, name, 32, NAVY, 700, 'middle') + _variant(x, w, kind) + text(x + w / 2, 318, inter, 25, INK2, 600, 'middle')
        body += group(tsmc, 1, 'fade')
        body += group(down_arrow(x + w / 2, 340, 388, BLUE, 2.5) + rect(x, 396, w, 110, SOFT, 8, BLUE) +
                      text(x + w / 2, 440, "ASE's version", 21, INK2, 400, 'middle') + text(x + w / 2, 484, ase, 34, BLUE, 700, 'middle'), 2, 'rise')
    body += text(20, 560, 'TSMC 3DFabric CoWoS variants (top) and the ASE VIPack equivalent (bottom). Conceptual; not process-identical.', 21, 'var(--text-3)')
    return svg(body, 'TSMC CoWoS variants and ASE equivalents')


# ------------------------------------------------------------------ 3-4 two business models
ASP_WOS, ASP_FULL = 3675, 7000   # Sales-buildup CT97:CT98, 2027E US$/wafer


def _stack(x, y, wos):
    out = rect(x, y, 58, 50, TEAL) + rect(x + 64, y, 58, 50, BLUE) + rect(x + 128, y, 58, 50, TEAL) + rect(x - 8, y + 56, 202, 22, '#9fb3c8')
    if wos:
        out += _bumps(x + 6, x + 180, y + 90, 7, 6, '#c59a5b') + rect(x - 14, y + 100, 214, 30, '#5b6b80')
    return out


def business_models():
    body = text(20, 26, 'Order flow and service scope', 21, 'var(--text-3)', 700) + text(1580, 26, 'Revenue per wafer, 2027E', 21, 'var(--text-3)', 700, 'end')
    for r, (name, full, price, col) in enumerate((('TSMC-outsourced WoS', False, ASP_WOS, BLUE), ('ASE full process', True, ASP_FULL, TEAL))):
        y = 46 + r * 256
        part = rect(20, y, 1560, 236, PALE if r == 0 else SOFT, 8)
        part += text(50, y + 56, name, 30, NAVY, 700) + text(50, y + 100, 'AI chip designer', 23, INK2)
        part += arrow(300, y + 120, 370)
        if full:
            part += rect(400, y + 18, 760, 204, '#dbe7f7', 8) + text(780, y + 56, 'ASE  ·  CoW + WoS', 25, BLUE, 700, 'middle')
        else:
            part += text(530, y + 56, 'TSMC', 25, NAVY, 700, 'middle') + text(960, y + 56, 'ASE', 25, BLUE, 700, 'middle')
        part += _stack(437, y + 98, False) + text(530, y + 224, 'CoW', 23, NAVY, 700, 'middle')
        part += arrow(660, y + 120, 760, BLUE if full else MUTED)
        part += _stack(867, y + 66, True) + text(960, y + 224, 'WoS', 23, NAVY, 700, 'middle')
        part += line(1220, y + 30, 1220, y + 200, 'var(--grid)', 1.5)
        part += text(1400, y + 140, f'US${price:,}', 50, col, 800, 'middle')
        body += group(part, r + 1, 'rise')
    body += text(20, 590, 'Full process also covers the chip-on-wafer (CoW) step, which TSMC does in the outsourced-WoS model.', 21, 'var(--text-3)')
    return svg(body, 'TSMC-outsourced WoS versus ASE full process, revenue per wafer')


# ------------------------------------------------------------------ 3-5 CoWoS output by back-end route
YRS35 = ['2024A', '2025A', '2026E', '2027E', '2028E', '2029E']
INHOUSE35 = [300, 420, 406, 420, 420, 420]          # Sales-buildup row 84
OUT35 = [0, 255, 750, 1670, 2160, 2700]             # TSMC total (rows 80/82) less in-house = ASE oS + Xintec
TOTAL35 = [a + b for a, b in zip(INHOUSE35, OUT35)]


def cowos_routes():
    x0, x1, yt, yb = 110, 1560, 40, 470
    sy = lambda v: yb - (yb - yt) * v / 3200
    body = y_grid(x0, x1, sy, (0, 1000, 2000, 3000))
    n = len(YRS35)
    gap = (x1 - x0) / n
    for k, yr in enumerate(YRS35):
        cx = x0 + gap * (k + .5)
        b = rect(cx - 70, sy(INHOUSE35[k]), 140, sy(0) - sy(INHOUSE35[k]), MUTED)
        if OUT35[k]:
            b += rect(cx - 70, sy(TOTAL35[k]), 140, sy(INHOUSE35[k]) - sy(TOTAL35[k]), BLUE)
        body += bars_g(b, 1, k * .12)
        body += text(cx, yb + 38, yr, 22, INK2, 400, 'middle')
        lab = text(cx, sy(TOTAL35[k]) - 14, f'{TOTAL35[k]:,}', 25, NAVY, 700, 'middle')
        if OUT35[k] >= 400:
            lab += text(cx, sy(INHOUSE35[k] + OUT35[k] / 2) + 9, f'{OUT35[k]:,}', 23, '#fff', 700, 'middle')
        if OUT35[k]:
            lab += text(cx, sy(INHOUSE35[k] / 2) + 8, f'{INHOUSE35[k]:,}', 20, NAVY, 600, 'middle')
        body += group(lab, 1)
    body += group(line(x0 + gap, sy(420) - 2, x1 - 10, sy(420) - 2, NAVY, 2.5, '8 6') +
                  text(x0 + gap * .5, sy(1500), 'In-house', 22, NAVY, 700, 'middle') + text(x0 + gap * .5, sy(1500) + 30, 'stays ~420k', 22, NAVY, 700, 'middle'), 2)
    return svg(body, 'TSMC CoWoS output by back-end route, 2024A to 2029E')


# ------------------------------------------------------------------ 3-6 non-TSMC CoWoS
YRS36, TSMC36, NON36 = ['2026E', '2027E', '2028E'], [1155.6, 2090, 2580], [41.4, 477, 726]   # Sales-buildup rows 80-83


def non_tsmc():
    x0, x1, yt, yb = 110, 1560, 40, 470
    sy = lambda v: yb - (yb - yt) * v / 3600
    body = y_grid(x0, x1, sy, (0, 1000, 2000, 3000))
    gap = (x1 - x0) / 3
    for k, yr in enumerate(YRS36):
        cx, t, nt = x0 + gap * (k + .5), TSMC36[k], NON36[k]
        b = rect(cx - 120, sy(t), 240, sy(0) - sy(t), MUTED) + rect(cx - 120, sy(t + nt), 240, sy(t) - sy(t + nt), TEAL)
        body += bars_g(b, 1, k * .15)
        body += text(cx, yb + 38, yr, 22, INK2, 400, 'middle')
        lab = text(cx, sy(t / 2) + 9, f'{t:,.0f}', 25, NAVY, 700, 'middle') + text(cx, sy(t + nt) - 14, f'{t + nt:,.0f}', 26, NAVY, 700, 'middle')
        body += group(lab, 1)
        if nt > 100:
            body += group(text(cx, sy(t + nt / 2) + 10, f'{nt:,.0f}', 27, '#fff', 800, 'middle'), 2, 'pop')
        else:
            body += group(line(cx + 124, sy(t + nt / 2), cx + 160, sy(t + nt / 2), TEAL, 2) +
                          text(cx + 168, sy(t + nt / 2) + 8, f'{nt:.0f}*', 23, TEAL, 700), 2)
    g = NON36[2] / NON36[1] - 1
    body += group(text(x0 + gap * 2.5 + 140, sy(TSMC36[2] + NON36[2] / 2) + 10, f'+{g * 100:.0f}% YoY', 28, TEAL, 800), 2, 'pop')
    return svg(body, 'Total CoWoS demand, TSMC and non-TSMC, 2026E to 2028E')


# ------------------------------------------------------------------ 3-7 two growth engines
YRS37 = ['2025A', '2026E', '2027E', '2028E']
WOS37 = [27799.1, 82735.7, 194384.7, 232675.0]    # Sales-buildup row 10, NT$mn
FULL37 = [4218.9, 27040.2, 57719.8, 132362.1]     # row 11


def growth_engines():
    x0, x1, yt, yb = 100, 1000, 40, 470
    sy = lambda v: yb - (yb - yt) * v / 400
    body = y_grid(x0, x1, sy, (0, 100, 200, 300, 400), lambda v: f'{v}')
    gap = (x1 - x0) / 4
    tot = [(a + b) / 1000 for a, b in zip(WOS37, FULL37)]
    for k, yr in enumerate(YRS37):
        cx, w, f = x0 + gap * (k + .5), WOS37[k] / 1000, FULL37[k] / 1000
        body += bars_g(rect(cx - 70, sy(w), 140, sy(0) - sy(w), BLUE) + rect(cx - 70, sy(w + f), 140, sy(w) - sy(w + f), TEAL), 1, k * .12)
        body += text(cx, yb + 38, yr, 22, INK2, 400, 'middle')
        lab = text(cx, sy(tot[k]) - 14, f'{tot[k]:.1f}', 26, NAVY, 700, 'middle')
        if k:
            lab += text(cx, sy(tot[k]) - 46, f'+{(tot[k] / tot[k - 1] - 1) * 100:.0f}% YoY', 19, 'var(--text-3)', 600, 'middle')
        body += group(lab, 1)
    body += line(1080, 20, 1080, 520, 'var(--grid)', 1.5)
    right = text(1120, 40, '2026E → 2028E', 23, 'var(--text-3)', 700)
    for k, (big, col, name, sub) in enumerate((('2.6×', BLUE, 'WoS wafer volume', '750k → 1,981k wafers'),
                                               ('4.8×', TEAL, 'Full-process volume', '122k → 592k wafers'),
                                               ('3.3×', NAVY, 'Combined revenue', f'NT${tot[1]:.1f}bn → NT${tot[3]:.1f}bn'))):
        y = 130 + k * 140
        right += text(1120, y + 14, big, 54, col, 800) + text(1290, y - 6, name, 25, NAVY, 700) + text(1290, y + 28, sub, 21, INK2)
    body += group(right, 2, 'rise')
    return svg(body, 'ASE LEAP packaging revenue from WoS and full process, 2025A to 2028E')


# ------------------------------------------------------------------ 3-8 gross margin vs peers
PM = {r['name']: list(r['values']) for r in CE_SOURCE['peer_margin']}   # 2021-25 annual, 1Q-3Q26 quarterly
PM['ASE ATM'][3:5] = [round(v * 100, 1) for v in MODEL['atm_gross_margin'][:2]]   # 2024-25 on the model basis used on 2-3


def margins():
    xs = [110 + k * 135 for k in range(5)] + [810 + k * 130 for k in range(3)]
    yt, yb = 30, 470
    sy = lambda v: yb - (yb - yt) * (v - 10) / 25
    body = y_grid(100, 1080, sy, (10, 15, 20, 25, 30, 35), lambda v: f'{v}%')
    body += line(740, 20, 740, 500, 'var(--grid)', 1.5, '6 6')
    for x, lab in zip(xs, ['2021', '2022', '2023', '2024', '2025', '1Q26', '2Q26', '3Q26']):
        body += text(x, yb + 38, lab, 21, INK2, 400, 'middle')
    body += text(380, yb + 76, 'Full year', 21, 'var(--text-3)', 600, 'middle') + text(940, yb + 76, 'Quarterly', 21, 'var(--text-3)', 600, 'middle')
    for seg, idx, step in (('a', range(5), 1), ('q', range(5, 8), 2)):
        part = ''
        for name, vals in PM.items():
            main = name == 'ASE ATM'
            col, wd = (BLUE, 5) if main else ('var(--text-2)' if name == 'Amkor' else MUTED, 2.5)
            pts = ' L'.join(f'{xs[i]},{sy(vals[i]):.1f}' for i in idx)
            part += f'<path d="M{pts}" style="fill:none;stroke:{col};stroke-width:{wd}"/>'
            part += ''.join(f'<circle cx="{xs[i]}" cy="{sy(vals[i]):.1f}" r="{6 if main else 4}" style="fill:{col}"/>' for i in idx)
            if main:
                part += ''.join(text(xs[i], sy(vals[i]) - 16, f'{vals[i]:.1f}%', 21, BLUE, 700, 'middle') for i in idx)
            elif seg == 'q':
                dy = {'PTI': 0, 'Amkor': -6, 'JCET': 14}.get(name, 0)
                part += text(xs[7] + 18, sy(vals[7]) + 7 + dy, f'{name} {vals[7]:.1f}%', 20, col, 700 if name == 'Amkor' else 400)
        body += f'<g data-step="{step}" data-fx="draw">{part}</g>'
    gap = PM['ASE ATM'][7] - PM['Amkor'][7]
    right = line(1290, 20, 1290, 520, 'var(--grid)', 1.5) + text(1330, 70, '3Q26 ATM gross margin', 23, INK2, 600) + text(1330, 150, f"{PM['ASE ATM'][7]:.1f}%", 68, BLUE, 800)
    right += line(1330, 200, 1580, 200, 'var(--grid)', 1.5) + text(1330, 266, f'+{gap:.1f} pp', 50, NAVY, 800) + text(1330, 304, 'vs. Amkor', 23, INK2)
    right += line(1330, 340, 1580, 340, 'var(--grid)', 1.5) + text(1330, 386, 'Drivers', 21, 'var(--text-3)', 700)
    right += lines(1330, 426, ['Service mix', 'Economies of scale', 'Technology & pricing'], 24, NAVY, 600, gap=36)
    body += group(right, 2, 'rise')
    return svg(body, 'ASE ATM gross margin against Amkor, PTI and JCET, 2021 to 3Q26')


# ------------------------------------------------------------------ 3-9 cash generation
def cash():
    yrs = ['2024', '2025', '2026E', '2027E', '2028E']
    ser = (('Net income', MODEL['net_income'], NAVY), ('Operating cash flow', MODEL['ocf'], BLUE), ('Free cash flow', MODEL['fcf'], ORANGE))
    xs = [140 + k * 220 for k in range(5)]
    yt, yb = 30, 470
    sy = lambda v: yb - (yb - yt) * (v + 200) / 600
    body = y_grid(110, 1060, sy, (-200, -100, 0, 100, 200, 300, 400), lambda v: f'{v}')
    body += line(110, sy(0), 1060, sy(0), NAVY, 2)
    body += line(470, 20, 470, 480, 'var(--grid)', 1.5, '6 6') + text(460, 16, 'Actual', 19, 'var(--text-3)', 600, 'end') + text(480, 16, 'Forecast', 19, 'var(--text-3)', 600)
    for x, yr in zip(xs, yrs):
        body += text(x, yb + 62, yr, 22, INK2, 400, 'middle')
    part = ''
    for name, vals, col in ser:
        v = [x / 1000 for x in vals]
        part += f'<path d="M{xs[0]},{sy(v[0]):.1f} L{xs[1]},{sy(v[1]):.1f}" style="fill:none;stroke:{col};stroke-width:4"/>'
        part += f'<path d="M' + ' L'.join(f'{xs[i]},{sy(v[i]):.1f}' for i in range(1, 5)) + f'" style="fill:none;stroke:{col};stroke-width:4;stroke-dasharray:10 7"/>'
        for i in range(5):
            part += f'<circle cx="{xs[i]}" cy="{sy(v[i]):.1f}" r="6" style="fill:{col}"/>'
            part += text(xs[i], sy(v[i]) + (30 if name == 'Free cash flow' else -14), f'{v[i]:.0f}', 20, col, 700, 'middle')
    body += f'<g data-step="1" data-fx="draw">{part}</g>'
    o, c, f = MODEL['ocf'][4] / 1000, max(MODEL['capex']) / 1000, MODEL['fcf'][4] / 1000
    right = line(1120, 20, 1120, 520, 'var(--grid)', 1.5)
    for k, (lab, big, col, sub) in enumerate((('Operating cash flow, 2028E', f'NT${o:.0f}bn', BLUE, f"{o / (MODEL['ocf'][1] / 1000):.1f}× 2025A"),
                                              ('Peak capex, 2027E', f'NT${c:.0f}bn', NAVY, 'Capacity build-out'),
                                              ('Free cash flow, 2028E', f'+NT${f:.1f}bn', ORANGE, 'First positive year since 2024'))):
        y = 70 + k * 160
        right += text(1160, y, lab, 22, INK2, 600) + text(1160, y + 62, big, 50, col, 800) + text(1160, y + 98, sub, 21, INK2)
    body += group(right, 2, 'rise')
    return svg(body, 'Net income, operating cash flow and free cash flow, 2024 to 2028E')


# ------------------------------------------------------------------ appendix tables (A-8 to A-11): shown at once, no clicks
def table(head, rows, widths, total_rows=(), note=''):
    cols = ''.join(f'<col style="width:{w}%">' for w in widths)
    th = ''.join(f'<th class="{"num" if 0 < i < len(head) - 1 else ""}">{esc(h)}</th>' for i, h in enumerate(head))
    body = ''
    for r, row in enumerate(rows):
        cls = ' class="tot"' if r in total_rows else ''
        body += f'<tr{cls}>' + ''.join(f'<td class="{"num" if 0 < i < len(row) - 1 else ""}">{esc(c)}</td>' for i, c in enumerate(row)) + '</tr>'
    out = f'<table class="nt-table"><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
    return out + (f'<p class="nt-note">{esc(note)}</p>' if note else '')


def a8():
    rows = [('WoS shipment (k wafers)', '750', '1,655', '1,981', 'See A-9: TSMC outsourcing volume'),
            ('WoS ASP (US$/wafer)', '3,500', '3,675', '3,675', 'FY27 +5%; FY28 flat'),
            ('WoS revenue', '2,605.0', '6,082.1', '7,280.2', 'Σ quarterly Q × ASP × FX / 1,000 ÷ annual FX'),
            ('Full-process shipment (k wafers)', '122', '258', '591.6', 'FY26–27 customer build-up; FY28 capacity × ratio'),
            ('Full-process ASP (US$/wafer)', '7,000', '7,000', '7,000', 'Flat blended ASP assumption'),
            ('Full-process revenue', '851.4', '1,806.0', '4,141.5', 'Σ quarterly Q × ASP × FX / 1,000 ÷ annual FX'),
            ('Other leading packaging', '130.9', '132.7', '135.4', 'Prior quarter × (1.02)^(1/4); annual sum ÷ FX'),
            ('Leading packaging subtotal', '3,587.4', '8,020.9', '11,557.1', 'WoS + full process + other packaging'),
            ('Leading testing', '968.0', '1,867.7', '2,276.1', 'Packaging ÷ P/T ratio (3.706 / 4.295 / 5.078)'),
            ('CPO', '0.0', '500.0', '500.0', 'FY27 US$500mn; FY28 flat in model'),
            ('Total LEAP revenue', '4,555.4', '10,388.6', '14,333.2', 'Leading packaging + testing + CPO')]
    return table(('Revenue driver, US$mn', '2026E', '2027E', '2028E', 'Calculation logic'), rows, (27, 11, 11, 11, 40), (7, 10))


def a9():
    rows = [('Global CoWoS shipments (GS)', '1,197', '2,567', '3,306', 'GS forecast (row 81)'),
            ('TSMC-produced CoWoS', '1,155.6*', '2,090', '2,580', 'FY26 Fubon (row 80); FY27 MS; FY28 200×6 + (200+260)/2×6'),
            ('Non-TSMC CoWoS', '41.4*', '477', '726', 'Global shipments − TSMC-produced'),
            ('TSMC in-house oS', '405.6', '420', '420', 'FY26 Fubon 1,155.6 − 750; FY27–28 flat vs FY25'),
            ('Xintec oS outsourcing', '—', '15', '179.0', 'Σ quarterly capacity × 3 × ramp ratio'),
            ('ASE WoS shipments', '750', '1,655', '1,981.0', 'FY26 Fubon; FY27–28 TSMC − in-house − Xintec'),
            ('ASP (US$/wafer)', '3,500', '3,675', '3,675', 'FY27 +5%; FY28 flat'),
            ('WoS revenue (NT$mn)', '82,736', '194,385', '232,675', 'Σ quarterly Q × ASP × FX / 1,000')]
    return table(('Step / assumption, k wafers', '2026E', '2027E', '2028E', 'Calculation logic'), rows, (27, 11, 11, 11, 40), (5, 7),
                 'FY28 Xintec: 11×3×50% + 14.3×3×50% + 21.45×3×70% + 40×3×80% = 179.0k. '
                 '*2026E: Fubon TSMC total against the GS global forecast, as on 3-6; the model leaves the FY26 TSMC row blank.')


def a10():
    rows = [('NVIDIA / Vera CPU', '0 / 0', '58 / 12,976', '133.0 / 29,756'),
            ('AMD / Venice CPU', '50 / 11,082', '110 / 24,609', '252.3 / 56,433'),
            ('Broadcom / Tomahawk', '30 / 6,649', '40 / 8,949', '91.7 / 20,521'),
            ('AWS / Annapurna', '30 / 6,649', '36 / 8,054', '82.6 / 18,469'),
            ('Marvell', '12 / 2,660', '14 / 3,132', '32.1 / 7,182'),
            ('Total ASE / SPIL', '122 / 27,040', '258 / 57,720', '591.6 / 132,362')]
    rows = [r + ('Annual full-process revenue × customer Q share' if i < 5 else 'Sum of customer volume / revenue',) for i, r in enumerate(rows)]
    return table(('Customer, k wafers / NT$mn', '2026E', '2027E', '2028E*', 'Calculation logic'), rows, (24, 14, 14, 15, 33), (5,),
                 'FY28 volume = Σ (quarterly capacity × shipment-to-capacity ratio × 3 months × base-case factor) = 591.6k; '
                 'capacity 48 / 51 / 54 / 55 kwpm, ratios 95.5% / 93.6% / 94.6% / 95.5%. '
                 '*FY28 customer rows are not in the model; the split holds FY27 customer shares constant.')


def a11():
    rows = [('FOWLP (fan-out wafer-level package)', '~1,500+', 'Cellular phones, logic, power management, RF, codec, IoT, wearables, networking'),
            ('Fan-out package-on-package (FOPoP)', '1,520', 'Smartphone application processors; antenna-in-package for mobile and automotive'),
            ('Fan-out chip-on-substrate (FOCoS)', '3,000–7,000', 'ASICs and HBM for HPC, networking, server and AI/ML'),
            ('FOCoS-Bridge', '3,000–14,000', 'Multi-die and HBM integration for AI, data centre, server and networking; APU / CPU / GPU chiplets'),
            ('Fan-out system-in-package (FOSiP)', 'Customized', 'Smartphones, tablets, RF infrastructure, edge computing, IoT'),
            ('2.5D and 3D IC', '3,000–14,000', 'High-end GPUs and FPGAs, data-centre and 5G switches / routers, AI training accelerators'),
            ('Co-packaged optics (CPO)', '3,000–14,000', 'Network-switch ASICs and stand-alone laser engines for high speed')]
    return table(('Package type', 'Leads', 'End-use applications'), rows, (32, 13, 55))


TABLE_CSS = '''
.nt-table{width:100%;border-collapse:collapse;font-size:21px;color:var(--text-1);margin-top:6px;table-layout:fixed}
.nt-table th{background:var(--text-1);color:#fff;font-weight:700;text-align:left;padding:12px 16px}
.nt-table td{padding:10px 16px;border-bottom:1px solid var(--border)}
.nt-table tbody tr:nth-child(even) td{background:#f6f8fb}
.nt-table .num{text-align:right;font-variant-numeric:tabular-nums}
.nt-table tr.tot td{font-weight:800;background:#e8eef8;border-bottom:2px solid var(--text-1)}
.nt-note{font-size:18px;color:var(--text-2);margin:14px 0 0;line-height:1.45}
'''


def build_sections(chart_slide, divider):
    """Return (company, economics, appendix) HTML; chapters 02 and 03 start with their dividers."""
    cs = lambda *a: chart_slide(*a).replace('class="slide s-chart s-full"', 'class="slide s-chart s-full ce-slide"', 1)
    fy = f"{MODEL['leap_mix'][1] * 100:.1f}% of ATM revenue in 2025 to {MODEL['leap_mix'][4] * 100:.1f}% in 2028E"
    r22 = mix22(0)['2026E'][0], mix22(1)['2026E'][0]
    company = [divider('02', K02, "The world's largest OSAT, shifting to advanced packaging", '', '', ''),
        cs('2-1 ASE in the Semiconductor Value Chain', K02, 'ASE sits between the wafer fab and the system maker: it packages and tests the chips',
           'The semiconductor value chain', value_chain(), '',
           'Source: company business overview; DIGITIMES (29 Jul 2026).', notes('2-1')),
        cs('2-2 Group Structure and Profit Drivers', K02, f'ATM is {r22[0]:.0f}% of 2026E revenue but {r22[1]:.0f}% of gross profit',
           'Group structure, 3Q26 segment gross margin, and revenue and gross profit mix 2024A–2028E', group_structure(),
           swatches([('ATM', BLUE), ('EMS', NAVY), ('Others', 'var(--muted)')]),
           f'Source: {MODEL_FILE}, Sales-buildup CQ:CU, BR119/BR122; ASEH 3Q26 earnings release. 2026–28E model estimates.', notes('2-2')),
        cs('2-3 Breakdown of ATM & LEAP Mix Shift', K02, f'Within ATM, LEAP rises from {fy}',
           'ATM portfolio; LEAP share of ATM revenue and ATM gross margin (right axis)', leap_mix(),
           swatches([('LEAP', TEAL), ('Non-LEAP', 'var(--muted)'), ('ATM gross margin', ORANGE)]),
           f'Source: {MODEL_FILE}, Sales-buildup CQ:CU rows 7–8, 110. 2026–28E model estimates.', notes('2-3')),
        cs('2-4 Business Model & Value Creation', K02, 'Chip designers pay ASE fees to package and test, instead of building their own lines',
           'Business model and why customers outsource', business_model(), '',
           'Source: ASE Technology Holding FY2025 Form 20-F, Item 4. The three reasons are our categories, not company classifications.', notes('2-4')),
        cs('2-5 What Determines Service Revenue?', K02, 'Revenue is volume times price, and the drivers differ for packaging and testing',
           'Revenue drivers by service', revenue_drivers(), '',
           'Source: team analysis based on ASE business economics.', notes('2-5'))]
    economics = [divider('03', K03, "LEAP drives ASE's earnings growth", '', '', ''),
        cs('3-2 CoWoS Enables High-Performance AI Computing', K03, 'CoWoS puts the AI chip and its HBM side by side on one interposer',
           'Chip-on-Wafer-on-Substrate: logic and HBM integrated in one package', cowos(), '',
           'Source: TSMC 3DFabric, CoWoS technology overview (3dfabric.tsmc.com); schematic redrawn, not to scale.', notes('3-2')),
        cs('3-3 TSMC CoWoS Variants and ASE’s Full-Process Solutions', K03, 'ASE has its own version of each TSMC CoWoS variant',
           'CoWoS-S, -R and -L, and the ASE packages that match them', cowos_variants(), '',
           'Sources: TSMC 3DFabric CoWoS; ASE VIPack, FOCoS and FOCoS-Bridge.', notes('3-3')),
        cs('3-4 Two Business Models of Advanced Packaging', K03, f'Full process earns ASE {ASP_FULL / ASP_WOS:.1f}× the revenue per wafer of WoS outsourcing',
           'Two ways ASE gets CoWoS-class work, with the 2027E price per wafer', business_models(), '',
           f'Source: {MODEL_FILE}, Sales-buildup CT97:CT98 (2027E ASP, US$/wafer).', notes('3-4')),
        cs('3-5 Rising CoWoS Output Drives Outsourced WoS Demand', K03, "TSMC's in-house WoS stays near 420k, so almost all new CoWoS output goes outside",
           "TSMC CoWoS output by back-end route, '000 wafers", cowos_routes(),
           swatches([('TSMC in-house WoS', 'var(--muted)'), ('Outsourced WoS (ASE + Xintec)', BLUE)]),
           f'Source: {MODEL_FILE}, Sales-buildup CQ:CV rows 80, 82, 84. 2024–25 historical inputs; 2026–29E estimates.', notes('3-5')),
        cs('3-6 Non-TSMC Demand Creates a Full-Process Opportunity', K03, f'Non-TSMC CoWoS reaches {NON36[2]:.0f}k wafers in 2028E: the market for full process',
           "Total CoWoS demand, TSMC and non-TSMC, '000 wafers", non_tsmc(),
           swatches([('TSMC CoWoS', 'var(--muted)'), ('Non-TSMC CoWoS', TEAL)]),
           f'Source: {MODEL_FILE}, Sales-buildup CS:CU rows 80–83. *2026E: GS global forecast less Fubon TSMC total; 2027–28E: GS less MS. The residual is a market proxy.', notes('3-6')),
        cs("3-7 Two Growth Engines Drive ASE's LEAP Revenue Expansion", K03, 'WoS and full process lift LEAP packaging revenue 3.3× from 2026E to 2028E',
           'WoS and full-process revenue, NT$bn', growth_engines(),
           swatches([('TSMC-outsourced WoS', BLUE), ('Full process', TEAL)]),
           f'Source: {MODEL_FILE}, Sales-buildup CR:CU rows 10–11, 66–67.', notes('3-7')),
        cs('3-8 ASE ATM Gross Margin Breaks Above 30%', K03, f"ASE's ATM gross margin reached {PM['ASE ATM'][7]:.1f}% in 3Q26, {PM['ASE ATM'][7] - PM['Amkor'][7]:.0f} pp above Amkor",
           'Gross margin, full year 2021–25 and quarterly 2026', margins(),
           swatches([('ASE ATM', BLUE), ('Amkor', 'var(--text-2)'), ('PTI, JCET', 'var(--muted)')]),
           f'Sources: {MODEL_FILE}, Sales-buildup; ASEH earnings releases; Amkor, PTI and JCET financials and research.', notes('3-8')),
        cs('3-9 Strong Cash Generation Supports Capacity Expansion', K03, 'Operating cash flow funds the build-out; free cash flow turns positive only in 2028E',
           'Net income, operating and free cash flow, NT$bn (dashed = forecast)', cash(),
           swatches([('Net income', NAVY), ('Operating cash flow', BLUE), ('Free cash flow', ORANGE)]),
           f'Source: {MODEL_FILE}, Model (C) rows 35, 163, 166, 171, 173. FCF = OCF + investing cash flow, as in 6-2.', notes('3-9'))]
    appendix = [
        cs('A-8 LEAP revenue build-up', KA, 'LEAP revenue reaches US$14.3bn in 2028E', 'LEAP revenue by driver, US$mn unless stated', a8(), '',
           f'Source: {MODEL_FILE}, Sales-buildup rows 8–14, 52–55, 66–67, 97–102. Annual NT$ revenue ÷ FX (31.76 / 31.96 / 31.96); rounding may affect sums.', ''),
        cs('A-9 WoS outsourcing: volume and revenue derivation', KA, "ASE's WoS volume is TSMC CoWoS output less TSMC in-house and Xintec",
           "From global CoWoS supply to ASE outsourced WoS volume, '000 wafers", a9(), '',
           f'Source: {MODEL_FILE}, Sales-buildup rows 66, 77–87, 97, 102, 161. FY27–28 assume the residual goes to ASE.', ''),
        cs('A-10 Full Process: customer-level revenue mix', KA, 'AMD and NVIDIA CPUs are about two thirds of 2027E full-process revenue',
           'Full-process volume and revenue by customer', a10(), '',
           f'Source: {MODEL_FILE}, Sales-buildup rows 11, 67, 92, 94, 98, 144–157, 166. Rounded values may not sum.', ''),
        cs('A-11 What does ASE mean by LEAP?', KA, "ASE's LEAP covers fan-out, 2.5D / 3D IC and co-packaged optics",
           'ASE advanced package types', a11(), '',
           'Source: ASE Technology Holding FY2025 Form 20-F, Item 4 (package type table; descriptions omitted here).', '')]
    clean = lambda ss: '\n'.join(r.rstrip() for r in '\n'.join(ss).splitlines())
    return clean(company), clean(economics), appendix
