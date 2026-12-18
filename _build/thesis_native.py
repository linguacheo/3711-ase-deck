"""Chapters 02-03 and appendix A-8 to A-11, rebuilt natively in the Navy Card style (12/09).

Replaces the PNG pages exported from ASE_Investment_Thesis_Final_bn.pptx and ASE_Appendix.pptx
(still kept in _build/source and assets/investment-thesis-pptx for reference). Every number below is
the one printed on those pages, which come from the same team model (3711_Model_Final_latest_line.xlsx;
the PPTX footers called it 3711_Model_Alltime.xlsx). 12/09: titles, captions, labels, takeaway bars and
sources follow the PPTX pages word for word; only the visual style is Navy Card. Content changes need the
user's OK first.

Colour meaning, fixed across these pages:
  ASE / ASE-side volume ... var(--c1) blue        LEAP / full process / non-TSMC demand ... var(--c2) teal
  TSMC, peers, non-LEAP ... var(--muted) gray     EMS, net income ... navy        ATM gross margin ... orange
Animation: step 0 title; step 1 the main figure; step 2 the takeaway. Appendix tables show at once.
"""
import json
import re

from company_economics import (MODEL, SOURCE as CE_SOURCE, NAVY, ORANGE, TEAL, BLUE, esc, text, lines, rect,
                               line, group, svg, swatches)
from company_economics_pptx import ROOT

PPTX = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))
# 12/09 polish: boxes were #f4f6f9 on the white card and almost vanished on a projector; now a firmer grey-blue
# fill plus a 1.5px edge (see _rect below). SOFT, the ASE highlight, moves up one step so it still reads as blue.
MUTED, SOFT, PALE, INK2 = 'var(--muted)', '#dfe8f8', '#e9eef5', 'var(--text-2)'
PALE_EDGE = '#c9d3e0'
MODEL_FILE = '3711_Model_Alltime_final.xlsx'
K02, K03, KA = 'Company overview', 'Investment thesis 1 · LEAP growth', 'Appendix'


_rect = rect


_EDGE = {PALE: PALE_EDGE, SOFT: '#b7c9ea', '#dbe7f7': '#b7c9ea'}


def rect(x, y, w, h, fill, radius=0, stroke='none'):
    """Pale boxes get a thin edge so they hold on a projector (12/09 polish)."""
    edge = _EDGE.get(fill) if stroke == 'none' and h > 20 else None
    r = _rect(x, y, w, h, fill, radius, edge or stroke)
    return r.replace('"/>', ';stroke-width:1.5"/>', 1) if edge else r


def _notes_by_label():
    """Source notes from the PPTX. From source slide 8 on, each page's notes were saved one page early."""
    s = {x['source_slide']: x['notes'] for x in PPTX['slides']}
    fix = lambda ps: [p.replace('3711_Model_Alltime.xlsx', MODEL_FILE) for p in ps]
    out = {k: fix(s[n]) for k, n in (('2-1', 1), ('2-2', 2), ('2-3', 3), ('2-4', 4), ('2-5', 5))}
    out.update({k: fix(s[n]) for k, n in (('3-3', 8), ('3-4', 9), ('3-5', 10), ('3-6', 11), ('3-7', 12), ('3-8', 13))})
    return out


NOTES = _notes_by_label()


def notes(label, *extra):
    return ''.join(f'<p>{esc(p)}</p>' for p in NOTES.get(label, []) + list(extra) if p.strip())


def centered(s, h):
    """12/09: crop the empty bottom of the 1600x600 canvas and centre the drawing in its card."""
    return s.replace('class="ce-svg" viewBox="0 0 1600 600"', f'class="ce-svg ce-center" viewBox="0 0 1600 {h}"', 1)


def arrow(x1, y, x2, color=MUTED, width=3):
    return (line(x1, y, x2 - 4, y, color, width) +
            f'<path d="M{x2 - 12},{y - 8} L{x2},{y} L{x2 - 12},{y + 8}" style="fill:none;stroke:{color};stroke-width:{width}"/>')


def down_arrow(x, y1, y2, color=MUTED, width=3):
    return (line(x, y1, x, y2 - 4, color, width) +
            f'<path d="M{x - 8},{y2 - 12} L{x},{y2} L{x + 8},{y2 - 12}" style="fill:none;stroke:{color};stroke-width:{width}"/>')


def draw_g(part, step, delay=0.0):
    """12/09 fix: 'draw' only reveals strokes, so dots and value labels inside the same group showed before the
    line. Each <path> now draws itself; dots and labels fade in once the line is drawn."""
    paths = re.findall(r'<path [^>]*/>', part)
    rest = re.sub(r'<path [^>]*/>', '', part)
    # a dashed path (forecast) would be squeezed by the grow-from-left reveal, so it fades in after the solid part
    lines_ = ''.join(p_.replace('<path ', (f'<path data-step="{step}" data-fx="fade" data-delay="{delay + .5:.2f}" ' if 'dasharray' in p_
                                           else f'<path data-step="{step}" data-fx="draw" data-delay="{delay:.2f}" '), 1) for p_ in paths)
    return lines_ + f'<g data-step="{step}" data-fx="fade" data-delay="{delay + .65:.2f}">{rest}</g>'


def bars_g(body, step=1, delay=0):
    return f'<g data-step="{step}" data-fx="grow-y" data-delay="{delay:.2f}">{body}</g>'


def labels_g(body, step=1, bar_delay=0):
    """12/09 polish: value labels fade in once their bar has finished growing (grow-y runs .8s)."""
    return f'<g data-step="{step}" data-fx="fade" data-delay="{bar_delay + .55:.2f}">{body}</g>'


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
    'bars': '<rect x="7" y="26" width="8" height="14" style="fill:{c}"/><rect x="20" y="17" width="8" height="23" style="fill:{c}"/>'
            '<rect x="33" y="7" width="8" height="33" style="fill:{c}"/><rect x="5" y="42" width="38" height="2.5" style="fill:{c}"/>',
    'layers': ''.join(f'<rect x="7" y="{y}" width="34" height="5" rx="1" style="fill:{{c}}"/>' for y in (13, 21.5, 30)),
    'scale': '<path d="M24,7 V40 M14,41 H34 M9,13 H39" style="fill:none;stroke:{c};stroke-width:3"/>'
             '<path d="M9,13 L4,27 H14 Z M39,13 L34,27 H44 Z" style="fill:none;stroke:{c};stroke-width:2.5;stroke-linejoin:round"/>',
    'swap': '<path d="M8,17 H38 M31,10 L38,17 L31,24 M40,31 H10 M17,24 L10,31 L17,38" style="fill:none;stroke:{c};stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round"/>',
    'link': '<path d="M5,14 H20 L28,30 H43" style="fill:none;stroke:{c};stroke-width:7;stroke-linejoin:round"/>',
}


def icon(name, cx, cy, size=64, c=BLUE, bg=None, c2=BLUE):
    """Icon centred on (cx, cy); with bg, sits in a filled circle like the PPTX originals."""
    k = size / 48
    inner = _ICON[name].format(c=c, c2=c2, bg=bg or '#fff')
    disc = f'<circle cx="{cx}" cy="{cy}" r="{size * .82:.1f}" style="fill:{bg}"/>' if bg else ''
    return disc + f'<g transform="translate({cx - 24 * k:.1f},{cy - 24 * k:.1f}) scale({k:.3f})">{inner}</g>'


# ------------------------------------------------------------------ 2-1 value chain
def value_chain():
    stages = [('01', 'IC Design', '', 'chip'), ('02', 'Wafer Fabrication', '', 'wafer'),
              ('03', 'Packaging & Testing', 'ASE / Amkor / JCET / PTI', 'package'), ('04', 'System Integration', '', 'server')]
    w, gap = 330, 80
    body = ''
    for k, (n, name, firms, ic) in enumerate(stages):
        x = 20 + k * (w + gap)
        ase = k == 2
        part = rect(x, 10, w, 220, SOFT if ase else PALE, 10, BLUE if ase else 'none')
        part += text(x + 24, 50, n, 22, BLUE if ase else 'var(--text-3)', 700)
        part += icon(ic, x + w / 2, 76, 76, BLUE if ase else NAVY, c2=NAVY if ase else BLUE)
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
        split += rect(x, 300, 760, 200, PALE, 10) + icon(ic, x + 90, 400, 84, NAVY)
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


def _frame(x, y, w, h):
    """Empty card shown on entry; the click that fills it draws the tinted card on top."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" style="fill:#fff;stroke:#c9d3e0;stroke-width:1.5"/>'


def group_structure():
    body = rect(20, 20, 470, 96, NAVY, 8) + text(255, 62, 'ASE Technology Holding', 30, '#fff', 700, 'middle')
    body += text(255, 98, '3711 TT', 22, '#fff', 400, 'middle')
    body += line(255, 116, 255, 146, MUTED, 2) + line(132, 146, 378, 146, MUTED, 2)
    body += down_arrow(132, 146, 172, MUTED, 2) + down_arrow(378, 146, 172, MUTED, 2)
    left = ''   # 12/10: frames and headings are there on entry, so the audience sees where each click will land
    for x, name, firms, gm, col in ((20, 'ATM', 'ASE / SPIL', '30.6%', BLUE), (265, 'EMS', 'USI', '8.3%', NAVY)):
        body += _frame(x, 172, 225, 182) + text(x + 112, 274, name, 32, INK2, 700, 'middle')
        left += rect(x, 172, 225, 182, SOFT if col == BLUE else PALE, 8)
        full_name = ('Assembly, Testing', 'and Materials') if name == 'ATM' else ('Electronics', 'Manufacturing Services')
        left += text(x + 112, 215, name, 30, col, 700, 'middle')
        left += lines(x + 112, 254, full_name, 18, INK2, gap=26, anchor='middle')
        left += text(x + 112, 330, firms, 20, NAVY, 600, 'middle')
        left += text(x + 112, 475, gm, 56, col, 700, 'middle') + text(x + 112, 514, name, 22, INK2, 400, 'middle')
    body += text(20, 408, '3Q26 Segment Gross Margin', 23, INK2, 600)
    body += line(545, 10, 545, 540, 'var(--grid)', 1.5) + group(left, 1)   # click 1: left; click 2: both right charts
    x0, x1 = 700, 1480
    cols = (BLUE, NAVY, MUTED)
    for i, (title, top, step) in enumerate((('Revenue Mix', 24, 2), ('Gross Profit Mix', 300, 2))):
        # Both charts run together; shorter row delays and .4s bars keep this reveal quick.
        body += text(590, top + 6, title, 27, NAVY, 700)
        for r, (yr, vals) in enumerate(mix22(i).items()):
            y = top + 28 + r * 46
            x, parts, labels, d = x0, [], '', r * .04
            for j, v in enumerate(vals):
                wd = (x1 - x0) * v / 100
                parts.append(rect(x, y, wd, 34, cols[j]))
                if j < 2:
                    labels += text(x + wd / 2, y + 25, f'{v:.1f}%', 21, '#fff', 700, 'middle')
                x += wd
            labels += text(1500, y + 25, f'{vals[2]:.1f}%', 19, 'var(--text-3)')
            at = lambda fx, dl, inner, extra='': f'<g data-step="{step}" data-fx="{fx}" data-delay="{dl:.2f}"{extra}>{inner}</g>'
            body += at('fade', d, text(590, y + 26, yr, 22, INK2)) + at('grow-x', d, parts[0], ' data-dur=".4"')
            body += at('grow-x', d, ''.join(parts[1:]), ' data-from-right="1" data-dur=".4"') + at('fade', d + .3, labels)
    return svg(body, 'ASE group structure, revenue and gross profit mix 2024A to 2028E')


# ------------------------------------------------------------------ 2-3 ATM portfolio and LEAP mix
MIX23 = [.060, .130, .254, .390, .435]   # LEAP share of ATM revenue, as printed on the PPTX 2-3
GM23 = [.225, .234, .292, .320, .326]    # ATM gross margin, as printed on the PPTX 2-3


def leap_mix():
    head = rect(20, 10, 470, 60, NAVY) + text(255, 49, 'ATM  |  Assembly, Testing & Materials', 23, '#fff', 700, 'middle')
    left = ''
    for y, name, col, rows in ((86, 'LEAP', TEAL, (('Leading Packaging', 'WoS / Full Process / Other'), ('Leading Testing', 'Advanced CP / FT'))),
                               (300, 'Non-LEAP', NAVY, (('Mainstream Packaging', 'FC / FCBGA / WB / QFN / SiP'), ('Testing & Others', 'Mainstream testing / materials')))):
        head += _frame(20, y, 470, 200) + text(50, y + 46, name, 32, INK2, 700)
        left += rect(20, y, 470, 200, PALE, 8) + rect(20, y, 6, 200, col) + text(50, y + 46, name, 32, col, 700)
        for k, (a, b) in enumerate(rows):
            left += text(50, y + 94 + k * 66, a, 24, NAVY, 600) + text(50, y + 124 + k * 66, b, 21, INK2)
    left += text(255, 540, '3Q26 model estimate', 20, 'var(--text-3)', 400, 'middle')
    body = head + left + line(545, 10, 545, 540, 'var(--grid)', 1.5)
    yrs = ['2024', '2025', '2026E', '2027E', '2028E']
    x0, x1, yt, yb = 680, 1430, 50, 470
    sy = lambda p: yb - (yb - yt) * p
    gy = lambda p: yb - (yb - yt) * p / .4
    body += y_grid(x0, x1, sy, (0, .25, .5, .75, 1), lambda v: f'{v * 100:.0f}%')
    for v in (0, .1, .2, .3, .4):
        body += text(x1 + 16, gy(v) + 8, f'{v * 100:.0f}%', 21, ORANGE)
    xs = [x0 + (x1 - x0) * (k + .5) / 5 for k in range(5)]
    bars = labs = ''
    for x, yr, s in zip(xs, yrs, MIX23):
        bars += rect(x - 50, yt, 100, yb - yt, MUTED) + rect(x - 50, sy(s), 100, yb - sy(s), TEAL)
        labs += text(x, sy(s) + 30 if s > .1 else sy(s) - 12, f'{s * 100:.1f}%', 22, '#fff' if s > .1 else TEAL, 700, 'middle')
        labs += text(x, sy(s + (1 - s) * .38) + 8, f'{(1 - s) * 100:.1f}%', 21, NAVY, 600, 'middle')
        body += text(x, yb + 38, yr, 22, INK2, 400, 'middle')
    body += bars_g(bars, 1) + labels_g(labs, 1)   # left details are visible on entry; one click reveals the chart
    path = 'M' + ' L'.join(f'{x:.1f},{gy(v):.1f}' for x, v in zip(xs, GM23))
    ln = f'<path d="{path}" style="fill:none;stroke:{ORANGE};stroke-width:4"/>'
    for x, v in zip(xs, GM23):
        ln += f'<circle cx="{x:.1f}" cy="{gy(v):.1f}" r="6" style="fill:{ORANGE}"/>'
        ln += rect(x - 44, gy(v) - 46, 88, 32, '#fff', 4) + text(x, gy(v) - 22, f'{v * 100:.1f}%', 21, ORANGE, 700, 'middle')
    body += draw_g(ln, 1)
    return svg(body, 'ATM portfolio and ATM revenue mix with ATM gross margin, 2024 to 2028E')


# ------------------------------------------------------------------ 2-4 business model
def business_model():
    why = text(20, 320, 'Why outsource?', 27, NAVY, 700) + line(20, 340, 1580, 340, 'var(--grid)', 1.5)
    frames = text(20, 30, 'Business model', 27, NAVY, 700) + why + ''.join(   # 12/10: headings and empty cards on entry
        _frame(20 + k * 540, 52, 480, 200) + _frame(20 + k * 540, 370, 480, 140) for k in range(3))
    body = ''
    for k, (name, sub, ic) in enumerate((('Customers', 'Fabless / Foundry / IDM', 'building'), ('ASE', 'Packaging & Testing', 'chip'),
                                         ('Service Revenue', 'Packaging & testing fees', 'dollar'))):
        x = 20 + k * 540
        ase = k == 1
        body += rect(x, 52, 480, 200, SOFT if ase else PALE, 10, BLUE if ase else 'none')
        body += icon(ic, x + 240, 104, 48, BLUE, '#fff' if ase else SOFT)
        body += text(x + 240, 190, name, 36, BLUE if ase else NAVY, 700, 'middle') + text(x + 240, 230, sub, 23, INK2, 400, 'middle')
        if k < 2:
            body += arrow(x + 492, 152, x + 528)
    body, why = frames + group(body, 1), ''
    for k, (name, ic) in enumerate((('Technology Expertise', 'chip'), ('Capital Efficiency', 'trend'), ('Capacity Flexibility', 'factory'))):
        x = 20 + k * 540
        why += rect(x, 370, 480, 140, PALE, 10) + icon(ic, x + 70, 440, 46, BLUE, SOFT) + text(x + 136, 451, name, 31, NAVY, 700)
    body += group(why, 2)
    return centered(svg(body, 'ASE business model and why customers outsource'), 530)


# ------------------------------------------------------------------ 2-5 revenue drivers
ICONS25 = ((('trend', 'factory'), ('chip', 'clock')), (('layers', 'scale'), ('chip', 'scale')))   # as in the PPTX


def revenue_drivers():
    """12/09 redesign: read as revenue = Q x P. Columns are Volume (Q) and Price (P) with a x between them;
    rows are Packaging and Testing. Same text and icons as the PPTX; click 1 shows Q, click 2 shows P."""
    xl, xq, xp, cw = 20, 270, 960, 620          # row labels, Q column, P column, column width
    xm = (xq + cw + xp) / 2                      # centre of the gap, where the x sits
    y0, rh, gap = 130, 190, 20
    body = ''
    for x, name in ((xq, 'Volume (Q)'), (xp, 'Price (P)')):
        body += rect(x, 20, cw, 80, NAVY, 8) + text(x + cw / 2, 71, name, 32, '#fff', 700, 'middle')
    for k, name in enumerate(('Packaging', 'Testing')):
        y = y0 + k * (rh + gap)
        body += text(xl, y + rh / 2 + 12, name, 34, NAVY, 800) + _frame(xq, y, cw, rh) + _frame(xp, y, cw, rh)
    # cells[r][k]: r = Q/P column, k = Packaging/Testing row (ICONS25 keeps the PPTX order)
    cells = ((('End-market / outsourcing demand', 'Capacity & utilization'), ('Chip shipments', 'Test time / frequency / utilization')),
             (('Process complexity / scope', 'Supply & demand'), ('Test complexity / equipment', 'Supply & demand')))
    for r, x in enumerate((xq, xp)):
        part = ''
        for k in range(2):
            y = y0 + k * (rh + gap)
            part += rect(x, y, cw, rh, PALE, 8)
            for j, t in enumerate(cells[r][k]):
                yy = y + rh / 2 - 32 + j * 64
                part += icon(ICONS25[r][k][j], x + 50, yy, 34, BLUE, '#fff') + text(x + 96, yy + 10, t, 27, NAVY, 600)
            if r == 1:
                part += text(xm, y + rh / 2 + 16, '×', 52, 'var(--text-3)', 400, 'middle')
        body += group(part, r + 1)
    return centered(svg(body, 'What determines packaging and testing revenue: volume times price'), 560)


# ------------------------------------------------------------------ 3-1 CoWoS cross-section
def _hbm(x, y, w, layers=5, h=24, gap=6):
    return ''.join(rect(x, y + i * (h + gap), w, h, '#6f94ea' if i % 2 == 0 else '#b4c8f5') for i in range(layers))


def _bumps(x0, x1, y, n, r, col):
    step = (x1 - x0) / (n - 1)
    return ''.join(f'<circle cx="{x0 + i * step:.1f}" cy="{y}" r="{r}" style="fill:{col}"/>' for i in range(n))


def cowos():
    # 12/09: the package is a 3D model (assets/cowos3d.js, source in _build/cowos3d/) drawn in the foreignObject;
    # the flat drawing below stays as the fallback for presenter previews, print and machines without WebGL.
    panel = ('<defs><linearGradient id="c3dbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaf0f7"/>'
             '<stop offset="1" stop-color="#d8e2ee"/></linearGradient></defs>' + rect(10, 3, 1580, 594, 'url(#c3dbg)', 10)
             + text(50, 66, 'CoWoS-S package', 25, NAVY, 700))
    fo = ('<foreignObject class="c3d-fo" x="20" y="20" width="1000" height="520">'
          '<div xmlns="http://www.w3.org/1999/xhtml" class="c3d-box"><div class="c3d-host"></div>'
          '<svg class="c3d-lines" viewBox="0 0 1000 520"></svg><div class="c3d-labels"></div></div></foreignObject>')
    sch = rect(90, 412, 860, 64, '#5b6b80', 4) + text(520, 452, 'Package substrate', 25, '#fff', 700, 'middle')
    sch += _bumps(110, 930, 492, 13, 9, MUTED) + _bumps(130, 910, 396, 15, 8, '#c59a5b')
    sch += rect(110, 336, 820, 50, '#9fb3c8', 4) + text(520, 370, 'Silicon interposer', 24, NAVY, 700, 'middle')
    sch += _bumps(150, 890, 322, 19, 6, '#c59a5b')
    sch += _hbm(140, 160, 150) + _hbm(750, 160, 150) + text(215, 145, 'HBM', 25, BLUE, 700, 'middle') + text(825, 145, 'HBM', 25, BLUE, 700, 'middle')
    sch += rect(320, 160, 400, 144, BLUE, 4) + text(520, 226, 'GPU / AI', 32, '#fff', 700, 'middle') + text(520, 266, 'Accelerator', 32, '#fff', 700, 'middle')
    # Keep the model and its labels in the same 1000 x 520 coordinate space.
    body = panel + '<g transform="translate(95,0)"><g transform="translate(212,-16) scale(1.13)">'
    body += '<g class="c3d-fallback">' + sch + '</g>' + fo + '</g>'
    body += '<g data-step="1" data-fx="fade"><g class="cow-module">'
    # Keep both labels in one column. Only the leader length and bracket follow the zoom.
    body += text(155, 91, 'CoW', 32, NAVY, 700, 'end')
    body += '<path class="cow-leader" d="M175 80 H275" stroke="#859bb3" stroke-width="2"/>'
    body += '<path class="cow-bracket" d="M25 0 H0 V160 H25" fill="none" stroke="#748ca6" stroke-width="2.6" stroke-linejoin="round"/></g></g>'
    body += '<g data-step="2" data-fx="fade"><g class="wos-label">' + text(155, 401, 'WoS', 32, BLUE, 700, 'end')
    body += line(175, 390, 296, 390, '#6183d5', 2) + '</g>'
    body += '<g class="c3d-fallback">' + rect(300, 421, 1000, 147, 'none', 8, BLUE) + '</g></g></g>'
    return svg(body, 'CoWoS-S package with CoW and outsourced WoS stages')


# ------------------------------------------------------------------ 3-2 CoWoS variants
HBM_A, HBM_B, SI, BUMP = '#6f94ea', '#b4c8f5', '#9fb3c8', '#c59a5b'   # 12/10: HBM blue tints (teal means LEAP / full process), same parts drawn alike on 3-1 to 3-3


def _dram(x, y, w, h, gap):
    return ''.join(rect(x, y + i * (h + gap), w, h, (HBM_A, HBM_B)[i % 2], 1) for i in range(4))


def _variant(x, w, kind):
    out = _dram(x + 30, 114, 80, 16, 5) + _dram(x + w - 110, 114, 80, 16, 5)
    out += rect(x + 130, 114, w - 260, 79, BLUE, 3) + text(x + w / 2, 162, 'Logic', 24, '#fff', 700, 'middle')
    out += _bumps(x + 30, x + w - 30, 201, 16, 4, BUMP)
    if kind == 'S':
        out += rect(x + 15, 210, w - 30, 60, SI, 3)
    else:
        out += rect(x + 15, 210, w - 30, 60, '#efd9b0', 3) + ''.join(line(x + 25, 225 + i * 15, x + w - 25, 225 + i * 15, BUMP, 1.5) for i in range(3))
        if kind == 'L':   # silicon bridges sit under the HBM / logic seams
            out += rect(x + 75, 216, 90, 32, SI) + rect(x + w - 165, 216, 90, 32, SI)
    out += _bumps(x + 30, x + w - 30, 282, 12, 6, BUMP)
    out += rect(x + 5, 294, w - 10, 44, '#5b6b80', 3) + text(x + w / 2, 323, 'Package substrate', 20, '#fff', 700, 'middle')
    return out


def cowos_variants():
    body = ''
    w = 500
    for k, (name, kind, inter) in enumerate((('CoWoS-S', 'S', 'Silicon interposer'), ('CoWoS-R', 'R', 'RDL interposer'),
                                             ('CoWoS-L', 'L', 'RDL + local silicon interconnect'))):
        x = 20 + k * (w + 30)
        body += group(text(x + w / 2, 28, name, 34, NAVY, 700, 'middle') + text(x + w / 2, 62, inter, 25, NAVY, 600, 'middle') + _variant(x, w, kind) +
                      text(x + 70, 104, 'HBM', 22, INK2, 700, 'middle') + text(x + w - 70, 104, 'HBM', 22, INK2, 700, 'middle'), 1, 'fade')
    body += rect(20, 376, 1560, 48, NAVY, 8) + text(800, 408, 'ASE Technology', 25, '#fff', 700, 'middle')   # spans the three columns
    fill = ''
    for k, ase in enumerate(('2.5D IC', 'FOCoS', 'FOCoS-Bridge')):
        x = 20 + k * (w + 30)
        body += _frame(x, 436, w, 104)
        fill += rect(x, 436, w, 104, SOFT, 8) + text(x + w / 2, 502, ase, 40, TEAL, 800, 'middle')
    body += group(fill, 2)
    return svg(body, 'TSMC CoWoS variants and ASE equivalents')


# ------------------------------------------------------------------ 3-3 two business models
ASP_WOS, ASP_FULL = 3675, 7000   # Sales-buildup CT97:CT98, 2027E US$/wafer


def _stack(x, y, wos):
    """Package module, 202 wide: HBM | logic | HBM on micro-bumps and interposer; with wos also C4 bumps and substrate."""
    out = _dram(x, y, 58, 8, 8 / 3) + rect(x + 64, y, 58, 40, BLUE) + _dram(x + 128, y, 58, 8, 8 / 3)
    out += _bumps(x + 6, x + 180, y + 47, 13, 4, BUMP) + rect(x - 8, y + 54, 202, 20, SI)
    if wos:
        out += _bumps(x + 6, x + 180, y + 84, 7, 6, BUMP) + rect(x - 14, y + 93, 214, 26, '#5b6b80')
    return out


def business_models():
    """12/10: the outlined box is ASE's scope: only WoS in the first model, CoW and WoS in the second; the price follows."""
    scope = lambda x, y, c: f'<rect x="{x}" y="{y + 12}" width="{1100 - x}" height="226" rx="8" style="fill:#fff;stroke:{c};stroke-width:3"/>'
    body = text(20, 26, 'ORDER FLOW & SERVICE SCOPE', 21, 'var(--text-3)', 700) + text(1400, 26, 'PRICE PER WAFER, 2027E', 21, 'var(--text-3)', 700, 'middle')
    for r, (name, full, price, col) in enumerate((('TSMC-outsourced WoS', False, 'US$3.7k', BLUE), ('ASE Full Process', True, 'US$7.0k', TEAL))):
        y = 46 + r * 270
        body += _frame(20, y, 1560, 250) + text(50, y + 50, name, 30, INK2, 700)
        part = rect(20, y, 1560, 250, PALE if r == 0 else SOFT, 8)
        part += text(50, y + 50, name, 30, NAVY, 700)
        part += icon('building', 86, y + 142, 34, BLUE, '#fff') + text(140, y + 134, 'AI chip', 23, INK2) + text(140, y + 164, 'designer', 23, INK2)
        part += arrow(290, y + 142, 370)
        part += scope(400 if full else 820, y, col)
        if full:
            part += text(750, y + 50, 'ASE  |  CoW + WoS', 25, TEAL, 700, 'middle')
        else:
            part += text(530, y + 50, 'TSMC', 25, NAVY, 700, 'middle') + text(960, y + 50, 'ASE', 25, BLUE, 700, 'middle')
        for cx, lab in ((530, 'CoW'), (960, 'WoS')):
            part += _stack(cx - 93, y + 74, lab == 'WoS') + text(cx, y + 225, lab, 23, NAVY, 700, 'middle')
        part += arrow(680, y + 142, 800, TEAL if full else MUTED)
        part += line(1220, y + 30, 1220, y + 220, 'var(--grid)', 1.5)
        body += group(part, r + 1)
        body += f'<g data-step="{r + 1}" data-fx="fade" data-delay=".5">{text(1400, y + 147, price, 60, col, 800, "middle")}</g>'
    return svg(body, 'TSMC-outsourced WoS versus ASE full process, price per wafer')


# ------------------------------------------------------------------ 3-4 CoWoS output by back-end route
YRS35 = ['2024A', '2025A', '2026E', '2027E', '2028E', '2029E']
INHOUSE35 = [300, 420, 406, 420, 420, 420]          # Sales-buildup row 84
OUT35 = [0, 255, 750, 1670, 2160, 2700]             # TSMC total (rows 80/82) less in-house = ASE oS + Xintec
TOTAL35 = [a + b for a, b in zip(INHOUSE35, OUT35)]


def cowos_routes():
    x0, x1, yt, yb = 110, 1560, 40, 500
    sy = lambda v: yb - (yb - yt) * v / 3200
    body = y_grid(x0, x1, sy, (0, 1000, 2000, 3000))
    n = len(YRS35)
    gap = (x1 - x0) / n
    for k, yr in enumerate(YRS35):
        cx = x0 + gap * (k + .5)
        b = rect(cx - 70, sy(INHOUSE35[k]), 140, sy(0) - sy(INHOUSE35[k]), MUTED)
        if OUT35[k]:
            b += rect(cx - 70, sy(TOTAL35[k]), 140, sy(INHOUSE35[k]) - sy(TOTAL35[k]), BLUE)
        body += bars_g(b, 1, k * .05)
        body += text(cx, yb + 36, yr, 22, INK2, 400, 'middle')
        lab = text(cx, sy(TOTAL35[k]) - 14, f'{TOTAL35[k]:,}', 25, NAVY, 700, 'middle')
        if OUT35[k] >= 400:
            lab += text(cx, sy(INHOUSE35[k] + OUT35[k] / 2) + 9, f'{OUT35[k]:,}', 23, '#fff', 700, 'middle')
        if OUT35[k]:
            lab += text(cx, sy(INHOUSE35[k] / 2) + 8, f'{INHOUSE35[k]:,}', 20, NAVY, 600, 'middle')
        body += labels_g(lab, 1, k * .05)
    return svg(body, 'TSMC CoWoS output by back-end route, 2024A to 2029E')


# ------------------------------------------------------------------ 3-5 non-TSMC CoWoS
# 12/10: user corrected the 2026E split to 1,156 / 238, total 1,394; later years retain the existing figures.
DEMAND36 = json.loads((ROOT / '_build/data/cowos_demand_20261210.json').read_text(encoding='utf-8'))
YRS36 = [r['year'] for r in DEMAND36['rows']]
TSMC36 = [r['tsmc'] for r in DEMAND36['rows']]
NON36 = [r['non_tsmc'] for r in DEMAND36['rows']]
NON_YOY36 = [(NON36[i] / NON36[i-1] - 1) * 100 for i in range(1, len(NON36))]
NOTES['3-5'] = [
    'Source: team model, Sales-buildup, with the user-confirmed 2026E split correction. Total CoWoS is '
    f'{TSMC36[0]+NON36[0]:,}k wafers, TSMC {TSMC36[0]:,}k and non-TSMC {NON36[0]:,}k. '
    f'2027E and 2028E retain TSMC {TSMC36[1]:,}k / {TSMC36[2]:,}k and non-TSMC {NON36[1]:,}k / {NON36[2]:,}k. '
    f'Non-TSMC YoY is {NON_YOY36[0]:.1f}% in 2027E and {NON_YOY36[1]:.1f}% in 2028E. '
    'This residual is a market proxy, not confirmed unmet demand or ASE-only orders.'
]


def non_tsmc():
    x0, x1, yt, yb = 110, 1560, 40, 500
    sy = lambda v: yb - (yb - yt) * v / 3600
    body = y_grid(x0, x1, sy, (0, 1000, 2000, 3000))
    gap = (x1 - x0) / 3
    for k, yr in enumerate(YRS36):
        cx, t, nt = x0 + gap * (k + .5), TSMC36[k], NON36[k]
        b = rect(cx - 120, sy(t), 240, sy(0) - sy(t), MUTED) + rect(cx - 120, sy(t + nt), 240, sy(t) - sy(t + nt), TEAL)
        body += bars_g(b, 1, k * .05)
        body += text(cx, yb + 36, yr, 22, INK2, 400, 'middle')
        lab = text(cx, sy(t / 2) + 9, f'{t:,.0f}', 25, NAVY, 700, 'middle') + text(cx, sy(t + nt) - 14, f'{t + nt:,.0f}', 26, NAVY, 700, 'middle')
        if nt > 100:
            lab += text(cx, sy(t + nt / 2) + 10, f'{nt:,.0f}', 27, '#fff', 800, 'middle')
        else:
            lab += line(cx + 124, sy(t + nt / 2), cx + 160, sy(t + nt / 2), TEAL, 2) + text(cx + 168, sy(t + nt / 2) + 8, f'{nt:.1f}', 23, TEAL, 700)
        body += labels_g(lab, 1, k * .05)
    return svg(body, 'Total CoWoS demand, TSMC and non-TSMC, 2026E to 2028E')


# ------------------------------------------------------------------ 3-6 two growth engines
YRS37 = ['2025A', '2026E', '2027E', '2028E']
WOS37 = [27799.1, 82735.7, 194384.7, 232675.0]    # Sales-buildup row 10, NT$mn
FULL37 = [4218.9, 27040.2, 57719.8, 132362.1]     # row 11


def growth_engines():
    x0, x1, yt, yb = 110, 1010, 55, 545
    sy = lambda v: yb - (yb - yt) * v / 400
    gy = lambda p: yb - (yb - yt) * p / .4
    body = text(20, 22, 'Revenue (NT$ bn)', 21, 'var(--text-3)', 700)
    gm_axis = text(1100, 22, 'ATM GM (%)', 21, ORANGE, 700, 'end')
    body += y_grid(x0, x1, sy, (0, 100, 200, 300, 400), lambda v: f'{v:.1f}')
    for v in (0, .1, .2, .3, .4):
        gm_axis += text(x1 + 16, gy(v) + 8, f'{v * 100:.0f}%', 21, ORANGE)
    body += group(gm_axis, 2)
    gap = (x1 - x0) / 4
    tot = [(a + b) / 1000 for a, b in zip(WOS37, FULL37)]
    xs = [x0 + gap * (k + .5) for k in range(4)]
    for k, yr in enumerate(YRS37):
        cx, w, f = xs[k], WOS37[k] / 1000, FULL37[k] / 1000
        body += bars_g(rect(cx - 67, sy(w), 134, sy(0) - sy(w), BLUE) + rect(cx - 67, sy(w + f), 134, sy(w) - sy(w + f), TEAL), 1, k * .05)
        body += text(cx, yb + 38, yr, 22, INK2, 400, 'middle')
        body += labels_g(text(cx, sy(tot[k]) - 14, f'{tot[k]:.1f}', 26, NAVY, 700, 'middle'), 1, k * .05)
    # Same shipment endpoints as the WoS and Full Process appendix tables (k wafers).
    metrics = [
        ('WoS shipments', 1981 / 750, '750k → 1,981k wafers', BLUE),
        ('Full Process shipments', 591.6 / 122, '122k → 591.6k wafers', TEAL),
        ('Combined revenue', tot[-1] / tot[1], f'NT${tot[1]:.1f}bn → NT${tot[-1]:.1f}bn', NAVY),
    ]
    summary = line(1120, 1, 1120, 586, width=2) + text(1162, 25, '2026E–2028E', 27, NAVY, 700)
    for i, (name, multiple, detail, color) in enumerate(metrics):
        y = 143 + 177 * i
        summary += line(1162, y - 88, 1590, y - 88, width=2)
        summary += text(1162, y + 19, f'{multiple:.1f}×', 54, color, 750)
        summary += text(1301, y - 9, name, 24, NAVY, 700)
        summary += text(1301, y + 30, detail, 21, INK2, 450)
    body += '<g data-step="1" data-fx="fade" data-delay="0.30">' + summary + '</g>'
    points = list(zip(xs, GM23[1:]))
    path = 'M' + ' L'.join(f'{x:.1f},{gy(v):.1f}' for x, v in points)
    gm_line = f'<path d="{path}" style="fill:none;stroke:{ORANGE};stroke-width:4"/>'
    for (x, v), revenue in zip(points, tot):
        y = gy(v)
        gm_line += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" style="fill:{ORANGE}"/>'
        if y - 25 > sy(revenue):
            gm_line += rect(x - 51, y - 51, 102, 36, '#fff', 4)
        gm_line += text(x, y - 25, f'{v * 100:.1f}%', 24, ORANGE, 700, 'middle')
    return svg(body + draw_g(gm_line, 2), 'WoS and full-process revenue with ATM gross margin, 2025A to 2028E')


# ------------------------------------------------------------------ 3-7 gross margin vs peers
PM = {r['name']: list(r['values']) for r in CE_SOURCE['peer_margin']}   # 2021-25 annual, 1Q-3Q26 quarterly
PM['ASE ATM'][3:5] = [22.5, 23.4]   # 2024-25 as printed on the PPTX 3-8 (model basis, same as 2-3)
# 12/18 (user): five greys were hard to tell apart; one hue per peer, Amkor stays navy as the main rival (5-2)
PEER_COL = {'Amkor': 'var(--text-1)', 'PTI': '#0f8a7e', 'JCET': '#7c3aed', 'TFME': '#c2410c', 'Huatian': '#be185d'}
# 12/18 (user): A-17 adds TFME and Huatian. Annual: 3711_同業營收預測.xlsx 日月光與LEAP C65:G65, C67:G67 (GM5, GM7).
# 2026 quarters from press coverage of the 1Q/1H/9M reports (not checked against the filings):
#   TFME: 1Q 13.32%, 3Q 16.68% (10jqka), 9M 15.89% -> 2Q 17.3% derived (matches "3Q -0.63 pp QoQ")
#   Huatian: 1Q 11.32%, 2Q 16.88%, 1H 14.34% (Sina 1H review), 9M 15.88% (stockstar) -> 3Q 18.5% derived
PM_EXTRA = {'TFME': [17.16, 13.90, 11.67, 14.84, 14.59, 13.3, 17.3, 16.7],
            'Huatian': [24.61, 16.84, 8.91, 12.07, 13.26, 11.3, 16.9, 18.5]}
PEER_DASH = {}   # 12/09: peers in greys, Amkor navy as the main rival (5-2)


def margins(panel=True):
    """panel=False (12/18, user): appendix version, peers only and full width; the ASE story moved to 3-6."""
    if panel:
        xs = [110 + k * 130 for k in range(5)] + [780 + k * 125 for k in range(3)]
        xg, xdiv, xfy, xqt = 1050, 715, 370, 905
    else:
        xs = [120 + k * 190 for k in range(5)] + [1110 + k * 170 for k in range(3)]
        xg, xdiv, xfy, xqt = 1500, 1000, 500, 1280
    yt, yb = 30, 470
    lo = 10 if panel else 5   # Huatian 2023 is 8.9%
    sy = lambda v: yb - (yb - yt) * (v - lo) / (35 - lo)
    body = y_grid(100, xg, sy, tuple(range(lo, 36, 5)), lambda v: f'{v}%')
    series = dict(PM) if panel else {**PM, **PM_EXTRA}
    body += line(xdiv, 20, xdiv, 500, 'var(--grid)', 1.5, '6 6')
    for x, lab in zip(xs, ['2021', '2022', '2023', '2024', '2025', '1Q26', '2Q26', '3Q26']):
        body += text(x, yb + 38, lab, 21, INK2, 400, 'middle')
    body += text(xfy, yb + 76, 'Full year', 21, 'var(--text-3)', 600, 'middle') + text(xqt, yb + 76, 'Quarterly', 21, 'var(--text-3)', 600, 'middle')
    for seg, idx, step in (('a', range(5), 1), ('q', range(5, 8), 2)):
        part = ''
        for name, vals in series.items():
            main = name == 'ASE ATM'
            col, wd = (BLUE, 5) if main else (PEER_COL.get(name, MUTED), 2.5)
            have = [i for i in idx if vals[i] is not None]
            if not have:
                continue
            dash = f';stroke-dasharray:{PEER_DASH[name]}' if name in PEER_DASH else ''
            pts = ' L'.join(f'{xs[i]},{sy(vals[i]):.1f}' for i in have)
            part += f'<path d="M{pts}" style="fill:none;stroke:{col};stroke-width:{wd}{dash}"/>'
            part += ''.join(f'<circle cx="{xs[i]}" cy="{sy(vals[i]):.1f}" r="{6 if main else 4}" style="fill:{col}"/>' for i in have)
            if main:
                part += ''.join(text(xs[i], sy(vals[i]) + (34 if i == 2 else -16), f'{vals[i]:.1f}%', 21, BLUE, 700, 'middle') for i in idx)   # 2023 is the low: label below the line
            elif seg == 'q' and panel and name in ('PTI', 'Amkor', 'JCET'):
                dy = {'PTI': 0, 'Amkor': -6, 'JCET': 14}[name]
                part += text(xs[7] + 18, sy(vals[7]) + 7 + dy, f'{vals[7]:.1f}%', 20, col, 700)
        if seg == 'q' and not panel:   # end values for every peer (names are in the legend), pushed apart so none overlap
            ends = sorted(((sy(v[7]), n) for n, v in series.items() if n != 'ASE ATM'), reverse=True)
            ys, prev = {}, None
            for y, n in ends:   # bottom to top
                y = y if prev is None else min(y, prev - 26)
                ys[n], prev = y, y
            for n, y in ys.items():
                part += text(xs[7] + 18, y + 7, f'{series[n][7]:.1f}%', 20, PEER_COL[n], 700)
        body += draw_g(part, step)
    if not panel:
        return svg(body, 'ASE ATM gross margin against Amkor, PTI, JCET, TFME and Huatian, 2021 to 3Q26')
    gap = PM['ASE ATM'][7] - PM['Amkor'][7]
    right = line(1190, 20, 1190, 540, 'var(--grid)', 1.5) + text(1220, 34, 'Margin Advantage', 27, NAVY, 700)
    right += rect(1220, 56, 360, 222, SOFT, 12) + text(1246, 124, f"{PM['ASE ATM'][7]:.1f}%", 58, BLUE, 800) + text(1246, 156, '3Q26 ATM GM', 21, INK2)
    right += line(1246, 176, 1554, 176, 'var(--grid)', 1.5) + text(1246, 218, f'+{gap:.1f} ppts', 30, NAVY, 800) + text(1246, 252, 'vs. Amkor', 21, INK2)
    right += text(1220, 324, 'Key Margin Drivers', 27, NAVY, 700)
    for k, (name, ic) in enumerate((('Service Mix', 'layers'), ('Economies of Scale', 'bars'), ('Technology & Pricing', 'chip'))):
        y = 344 + k * 70
        right += rect(1220, y, 360, 60, PALE, 8) + icon(ic, 1256, y + 30, 30, BLUE, SOFT) + text(1300, y + 39, name, 23, NAVY, 700)
    body += group(right, 2, 'rise')
    return svg(body, 'ASE ATM gross margin against Amkor, PTI and JCET, 2021 to 3Q26')


# ------------------------------------------------------------------ 3-8 cash generation
def cash():
    yrs = ['2024', '2025', '2026E', '2027E', '2028E']
    ser = (('Net Income', MODEL['net_income'], NAVY), ('OCF', MODEL['ocf'], BLUE), ('FCF', MODEL['fcf'], ORANGE))
    xs = [140 + k * 220 for k in range(5)]
    yt, yb = 40, 450
    sy = lambda v: yb - (yb - yt) * (v + 200) / 600
    body = text(20, 18, 'NT$ bn', 21, 'var(--text-3)', 700)
    body += y_grid(110, 1060, sy, (-200, -100, 0, 100, 200, 300, 400), lambda v: f'{v}')
    body += line(110, sy(0), 1060, sy(0), NAVY, 2)
    body += line(470, 30, 470, 460, 'var(--grid)', 1.5, '6 6')
    for x, yr in zip(xs, yrs):
        body += text(x, yb + 52, yr, 22, INK2, 400, 'middle')
    body += text(580, yb + 96, '2024–25 actuals  |  2026–28E model estimates (dashed lines)', 20, 'var(--text-3)', 400, 'middle')
    part = ''
    for name, vals, col in ser:
        v = [x / 1000 for x in vals]
        part += f'<path d="M{xs[0]},{sy(v[0]):.1f} L{xs[1]},{sy(v[1]):.1f}" style="fill:none;stroke:{col};stroke-width:4"/>'
        part += f'<path d="M' + ' L'.join(f'{xs[i]},{sy(v[i]):.1f}' for i in range(1, 5)) + f'" style="fill:none;stroke:{col};stroke-width:4;stroke-dasharray:10 7"/>'
        for i in range(5):
            part += f'<circle cx="{xs[i]}" cy="{sy(v[i]):.1f}" r="6" style="fill:{col}"/>'
            part += text(xs[i], sy(v[i]) + (30 if name == 'FCF' else -14), f'{v[i]:.0f}', 20, col, 700, 'middle')
    body += draw_g(part, 1)
    o, c, f = MODEL['ocf'][4] / 1000, max(MODEL['capex']) / 1000, MODEL['fcf'][4] / 1000
    right = line(1110, 20, 1110, 540, 'var(--grid)', 1.5)
    for k, (ic, lab, big, col, sub) in enumerate((('bars', 'Strong Operating Cash Flow', f'NT${o:.0f}bn', BLUE, f"2028E  |  {o / (MODEL['ocf'][1] / 1000):.1f}× vs. 2025A"),
                                                  ('factory', 'Investment-driven Cash Outflow', f'NT${c:.0f}bn', NAVY, 'Peak CapEx in 2027E'),
                                                  ('trend', 'Free Cash Flow Recovery', f'+NT${f:.1f}bn', ORANGE, 'FCF Turns Positive in 2028E'))):
        y = 40 + k * 175
        right += icon(ic, 1170, y + 20, 30, BLUE, SOFT) + text(1222, y + 12, lab, 23, NAVY, 700)
        right += text(1222, y + 72, big, 46, col, 800) + text(1222, y + 108, sub, 20, NAVY, 600)
        if k < 2:
            right += line(1150, y + 140, 1580, y + 140, 'var(--grid)', 1.5)
    body += group(right, 2, 'rise')
    return svg(body, 'Net income, operating cash flow and free cash flow, 2024 to 2028E')


# ------------------------------------------------------------------ appendix tables (A-8 to A-11): shown at once, no clicks
def table(head, rows, widths, total_rows=(), notes=(), bold_rows=(), text_cols=(0,), cls=''):
    """notes: list of (text, strong). Columns not in text_cols (and not the last) are right-aligned numbers."""
    tc = set(text_cols) | {len(head) - 1}
    al = lambda i: '' if i in tc else 'num'
    cols = ''.join(f'<col style="width:{w}%">' for w in widths)
    th = ''.join(f'<th class="{al(i)}">{esc(h)}</th>' for i, h in enumerate(head))
    body = ''
    for r, row in enumerate(rows):
        c = 'tot' if r in total_rows else 'b' if r in bold_rows else ''
        body += f'<tr class="{c}">' + ''.join(f'<td class="{al(i)}">{esc(x)}</td>' for i, x in enumerate(row)) + '</tr>'
    out = f'<table class="nt-table {cls}"><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'
    return out + ''.join(f'<p class="nt-note{" strong" if st else ""}">{esc(t)}</p>' for t, st in notes)


def a8():
    rows = [('WoS shipment (k wafers)', '750', '1,655', '1,981.0', 'See Appendix 2: TSMC outsourcing volume'),
            ('WoS ASP (US$/wafer)', '3,500', '3,675', '3,675', 'FY27 +5%; FY28 flat'),
            ('WoS revenue', '2,605.0', '6,082.1', '7,280.2', 'Σ quarterly Q × ASP × FX / 1,000 ÷ annual FX'),
            ('Full Process shipment (k wafers)', '122', '258', '591.6', 'FY26–27 customer build-up; FY28 capacity × ratio'),
            ('Full Process ASP (US$/wafer)', '7,000', '7,000', '7,000', 'Flat blended ASP assumption'),
            ('Full Process revenue', '851.4', '1,806.0', '4,141.5', 'Σ quarterly Q × ASP × FX / 1,000 ÷ annual FX'),
            ('Other leading packaging', '130.9', '132.7', '135.4', 'Prior quarter × (1.02)^(1/4); annual sum ÷ FX'),
            ('Leading packaging subtotal', '3,587.4', '8,020.9', '11,557.1', 'WoS + Full Process + other packaging'),
            ('Leading testing', '968.0', '1,867.7', '2,276.1', 'Packaging ÷ P/T ratio (3.706 / 4.295 / 5.078)'),
            ('CPO', '0.0', '500.0', '500.0', 'FY27 US$500mn; FY28 flat in model'),
            ('Total LEAP revenue', '4,555.4', '10,388.6', '14,333.2', 'Leading packaging + testing + CPO')]
    return table(('Revenue driver', '2026E', '2027E', '2028E', 'Calculation logic'), rows, (27, 11, 11, 11, 40), (10,), bold_rows=(2, 5, 6, 8, 9))


def a9():
    rows = [('TSMC Total CoWoS shipments', '1,394', '2,567', '3,306', 'FY26 MS (row 82); FY27–28 GS (row 81)'),
            ('TSMC-produced CoWoS', '1,155.6', '2,090', '2,580', 'FY26 Fubon; FY27 MS; FY28 200×6 + (200+260)/2×6'),
            ('Non-TSMC CoWoS', '238.4', '477', '726', 'Global shipments − TSMC-produced'),
            ('TSMC in-house WoS', '405.6', '420', '420', 'FY26 Fubon 1,155.6 − 750; FY27–28 flat vs FY25'),
            ('Xintec WoS outsourcing', '—', '15', '179.0', 'Σ quarterly capacity × 3 × ramp ratio'),
            ('ASE WoS shipments', '750', '1,655', '1,981.0', 'FY26 Fubon; FY27–28 TSMC − in-house − Xintec'),
            ('ASP (US$/wafer)', '3,500', '3,675', '3,675', 'FY27 +5%; FY28 flat'),
            ('WoS revenue (NT$mn)', '82,736', '194,385', '232,675', 'Σ quarterly Q × ASP × FX / 1,000')]
    return table(('Step / assumption', '2026E', '2027E', '2028E', 'Calculation logic'), rows, (27, 11, 11, 11, 40), (5, 7),
                 (('FY28 Xintec: 11×3×50% + 14.3×3×50% + 21.45×3×70% + 40×3×80% = 178.995k', True),
                  ('Quarterly ASE volume = annual ASE WoS shipments × quarterly CoWoS weight (row 81).', False)))


def a10():
    rows = [('NVIDIA / Vera CPU', '0 / 0', '58 / 12,976', '133.0 / 29,756'),
            ('AMD / Venice CPU', '50 / 11,082', '110 / 24,609', '252.3 / 56,433'),
            ('Broadcom / Tomahawk', '30 / 6,649', '40 / 8,949', '91.7 / 20,521'),
            ('AWS / Annapurna', '30 / 6,649', '36 / 8,054', '82.6 / 18,469'),
            ('Marvell', '12 / 2,660', '14 / 3,132', '32.1 / 7,182'),
            ('Total ASE / SPIL', '122 / 27,040', '258 / 57,720', '591.6 / 132,362')]
    rows = [r + ('Annual Full Process revenue × customer Q share' if i < 5 else 'Sum of customer volume / revenue',) for i, r in enumerate(rows)]
    return table(('Customer / application', '2026E Q / Rev.', '2027E Q / Rev.', '2028E Q / Rev.*', 'Calculation logic'), rows, (22, 15, 15, 15, 33), (5,),
                 (('FY28 volume: Σ (quarterly capacity × shipment-to-capacity ratio × 3 months × base-case factor) = 591.6k', True),
                  ('FY28 capacity (kwpm): 48 / 51 / 54 / 55; shipment ratios: 95.5% / 93.6% / 94.6% / 95.5%.', False)))


def a11(part):
    """12/09: split over two pages (4 + 3 package types) so the text reads at projector size."""
    rows = [('FOWLP (Fan-Out Wafer-Level Package)', '~ 1500+',
             'FOWLP provides an extended solution/package type to integrate most different functional chips or packages and to have good reduction '
             'in resistance and inductance over FCCSP, better thermal performance and smaller form factors of packages, and can be applied for different stack or SiP solutions.',
             'Cellular phones, logic devices, power management, RF, Codec, IoT, wearables, and networking.'),
            ('Fanout Package-on-Package (FOPoP)', '1520',
             'An RDL-based package that integrates a fan-out bottom package with a standard package mounted on the top side, utilizing fine-pitch plated Cu posts '
             'for through-mold vertical interconnections. The bottom package features two RDLs (top and bottom routing planes) connected by the Cu posts, formed '
             'through wafer-level fan-out technology, enabling thinner and finer electrical traces.',
             'Application processors for smartphone and antenna-in-packages for mobile/automotive.'),
            ('Fanout Chip-on-Substrate (FOCoS)', '3000-7000',
             'A fan-out package flip-chip mounted on a high pin count BGA substrate. It incorporates an RDL facilitating shorter die-to-die interconnections between multiple chips.',
             'ASICs and HBM for HPC, networking, server and AI/ML applications.'),
            ('Fanout Chip-on-Substrate-Bridge (FOCoS-Bridge)', '3000-14000',
             'FOCoS—Bridge further utilizes tiny silicon bridge with routing layers as in-package interconnect between chiplets. The silicon bridges are embedded '
             'in the fan-out RDL layer to achieve faster data transfer rates.',
             'Multi-die and HBM integration for AI, data center, server and networking applications. Memory and passive integration for APU/CPU/GPUs and chiplets '
             'for applications across AI, data center, mobile, auto processors, communication infrastructure, and networking.'),
            ('Fanout System-in-Package (FOSiP)', 'Customized', 'FOSiP can achieve higher performance and smaller form factor through fan-out RDL.',
             'Smartphones, tablets, RF infrastructures, edge computing, and IoT devices.'),
            ('2.5D and 3D IC', '3000-14000',
             '2.5D/3D include multiple IC within the same package. In a 2.5D structure, two or more active semiconductor chips are placed side-by-side on a silicon '
             'interposer to achieve extremely high die-to-die interconnect density. In a 3D structure, active chips are integrated through die stacking to achieve '
             'shortest interconnects and smallest package footprint.',
             'High-end GPUs, high-end FPGA, network switch / routers for data center & 5G infrastructure, AI accelerators for AI training.'),
            ('Co-Packaged Optics', '3000-14000',
             'CPO/silicon photonics serve as a conduit for light propagation and leverage the established CMOS ecosystem, encompassing front-end and back-end '
             'processes, to realize high-density photonic integrated circuits. This approach enables the implementation of intricate optical functionalities, '
             'such as filtering or modulation, on a compact chip at a low cost.',
             'ASICs on network switch and stand-alone laser engine for high speed.')]
    rows = rows[:4] if part == 1 else rows[4:]
    return table(('Package Types', 'Number of Leads', 'Description', 'End-Use Applications'), rows, (17, 9, 44, 30), text_cols=(0, 1, 2), cls='nt-dense')


TABLE_CSS = '''
.wos-label{transform:translateY(104px)}
.c3d-on .wos-label{transform:none}
.cow-module,.cow-leader,.cow-bracket{transition:transform .45s ease}
.cow-module{transform:translateY(194px);--reach:1.2}
.cow-leader{transform-origin:175px 80px;transform:scaleX(var(--reach))}
.cow-bracket{transform:translateX(calc(175px + 100px * var(--reach)))}
svg:not(.c3d-on) .cow-bracket{transform:translate(295px,-64px) scaleY(1.8)}
.c3d-on .cow-module{transform:translateY(150px);--reach:2.3}
.c3d-on:has(.c3d-ase) .cow-module{transform:translateY(88px);--reach:1}
.c3d-fo{display:none}.c3d-on .c3d-fo{display:inline}.c3d-on .c3d-fallback{display:none}
.c3d-box{position:relative;width:1000px;height:520px;overflow:hidden;font-family:var(--font-sans)}
.c3d-host,.c3d-lines,.c3d-labels{position:absolute;inset:0;width:1000px;height:520px}
.c3d-host{opacity:0}.c3d-host canvas{display:block}
.c3d-lines line{stroke:#5f6f82;stroke-width:1.5}
.c3d-label,.c3d-group{position:absolute;left:0;top:0;opacity:0;white-space:nowrap;will-change:transform,opacity}
.c3d-label{font-size:22px;font-weight:700;color:var(--text-1);line-height:30px}
.c3d-group{font-size:22px;color:var(--text-1);line-height:1.3;border-left:5px solid var(--muted);padding:2px 0 2px 12px}
.c3d-group b{font-weight:800}.c3d-group span{display:block;font-size:20px;font-weight:700;color:var(--text-2)}
.c3d-wos{border-left-color:var(--c1);background:rgba(29,78,216,.08);padding:10px 16px 10px 14px;border-radius:0 8px 8px 0}.c3d-wos span{color:var(--c1)}.c3d-wos b{color:var(--c1)}.c3d-wos em{display:inline-block;font-style:normal;font-size:17px;font-weight:800;letter-spacing:.06em;color:#fff;background:var(--c1);border-radius:4px;padding:1px 8px;margin-right:10px;vertical-align:2px}.c3d-label.c3d-ase{color:var(--c1)}.c3d-wos .c3d-sub{color:var(--text-1);font-weight:600}
.nt-table{width:100%;border-collapse:collapse;font-size:21px;color:var(--text-1);margin-top:6px;table-layout:fixed}
.nt-table th{background:var(--text-1);color:#fff;font-weight:700;text-align:left;padding:12px 16px}
.nt-table td{padding:10px 16px;border-bottom:1px solid var(--border)}
.nt-table tbody tr:nth-child(even) td{background:#f6f8fb}
.nt-table .num{text-align:right;font-variant-numeric:tabular-nums}
.nt-table tr.tot td{font-weight:800;background:#e8eef8;border-bottom:2px solid var(--text-1)}
.nt-table tr.b td{font-weight:800}
.nt-note{font-size:18px;color:var(--text-2);margin:12px 0 0;line-height:1.45}
.nt-note.strong{font-size:21px;font-weight:800;color:var(--c1)}
.fig:has(> svg.ce-center){justify-content:center}
/* 12/09 polish: the chart sits in the middle of the space left under the caption row, not stuck to the top */
.ce-slide .fig > svg.ce-svg{margin-top:auto;margin-bottom:auto}
.ce-slide .figrow:has(> .figcap:empty:only-child){display:none}
.nt-table.nt-dense{font-size:18.5px;line-height:1.36}
.nt-table.nt-dense th{padding:9px 12px}.nt-table.nt-dense td{padding:9px 12px;vertical-align:top}
'''


def build_sections(chart_slide, divider):
    """Return (company, economics, appendix) HTML. Titles, captions, labels and sources follow the PPTX pages (12/09)."""
    def cs(*args):
        slide = chart_slide(*args).replace('class="slide s-chart s-full"', 'class="slide s-chart s-full ce-slide"', 1)
        # Selected pages show everything immediately, including the title.
        if args[0].startswith(('2-4 ', '2-5 ', 'A-16 ', 'A-17 ')):
            slide = re.sub(r' data-(?:step|fx|delay|dur|from-right)="[^"]*"', '', slide)
        return slide
    company = [divider('02', K02, 'Company Overview', '', '', ''),
        cs('2-1 ASE in the Semiconductor Value Chain', K02, 'ASE in the Semiconductor Value Chain', '', value_chain(), '',
           'Sources: Company business overview; DIGITIMES (29 Jul 2026).', notes('2-1')),
        cs('2-2 Group Structure and Profit Drivers', K02, 'Group Structure and Profit Drivers', '', group_structure(),
           swatches([('ATM', BLUE), ('EMS', NAVY), ('Others', 'var(--muted)')]),
           f'Source: {MODEL_FILE}, Sales-buildup CQ:CU, BR120/123; ASEH 3Q26 earnings release. 2026–28E model estimates.', notes('2-2')),
        cs('2-3 Breakdown of ATM & LEAP Mix Shift', K02, 'Breakdown of ATM & LEAP Mix Shift', 'ATM Revenue Mix & Gross Margin', leap_mix(),
           swatches([('Non-LEAP', 'var(--muted)'), ('LEAP', TEAL), ('ATM GM', ORANGE)]),
           f'Sources: {MODEL_FILE}, Sales-buildup CQ:CU rows 7–8, 111; ASE 3Q26 earnings call; broker research.', notes('2-3')),
        cs('2-4 Business Model & Value Creation', K02, 'Business Model & Value Creation', '', business_model(), '',
           'Source: ASE Technology Holding FY2025 Form 20-F (Item 4).', notes('2-4')),
        cs('2-5 What Determines Service Revenue?', K02, 'What Determines Service Revenue?', '', revenue_drivers(), '',
           'Source: Team analysis based on ASE business economics.', notes('2-5'))]
    economics = [divider('03', K03, "LEAP drives ASE's earnings growth", '', '', ''),
        cs('3-1 CoWoS package in 3D', K03, 'CoWoS',
           'Chip-on-Wafer-on-Substrate  |  Logic and HBM integrated in one package', cowos(), '',
           'Source: TSMC 3DFabric, CoWoS® technology overview (3dfabric.tsmc.com); 3D model redrawn, not to scale.', notes('3-1', 'This is a CoWoS-S package, the format NVIDIA and AMD use for AI accelerators. On screen is the finished package. Click one: the layers come apart. From the top: the GPU and the HBM memory stacks sit side by side on a silicon interposer, joined by micro-bumps; the interposer sits on C4 bumps on the package substrate, which has BGA balls to the board. The interposer is what lets the GPU talk to its memory fast enough for AI. Click two: the two halves of the process. TSMC builds the top half on the wafer, chip-on-wafer. The bottom half, wafer-on-substrate, is where TSMC outsources to ASE, and that is the volume we model next.')),
        cs('3-2 TSMC CoWoS Variants and ASE’s Full-Process Solutions', K03, 'TSMC CoWoS Variants and ASE’s Full-Process Solutions', '', cowos_variants(), '',
           'Sources: TSMC 3DFabric CoWoS®; ASE VIPack™, FOCoS and FOCoS-Bridge. Conceptual schematics; not to scale or identical process equivalence.', notes('3-2')),
        cs('3-3 Two Business Models of Advanced Packaging', K03, 'Two main Business Models of LEAP', '', business_models(), '',
           f'Source: {MODEL_FILE}, Sales-buildup CT98:CT99 (2027E ASP, US$/wafer).', notes('3-3')),
        cs('3-4 Rising CoWoS Output Drives Outsourced WoS Demand', K03, 'Rising CoWoS Output Drives Outsourced WoS Demand',
           'TSMC CoWoS output by back-end processing route ( k wafers)', cowos_routes(),
           swatches([('TSMC in-house WoS', 'var(--muted)'), ('Outsourced WoS demand', BLUE)]),
           f'Source: {MODEL_FILE}, Sales-buildup CQ:CV rows 80, 83, 85. 2024–25 historical inputs; 2026–29 estimates.', notes('3-4')),
        cs('3-5 Non-TSMC Demand Creates a Full-Process Opportunity', K03, 'Non-TSMC Demand Creates a Full-Process Opportunity',
           'Total CoWoS demand by TSMC & other (k wafers)', non_tsmc(),
           swatches([('TSMC CoWoS', 'var(--muted)'), ('Non-TSMC CoWoS', TEAL)]),
           'Source: team model. Total CoWoS: Morgan Stanley (2026E), Goldman Sachs (2027E–28E); TSMC: Fubon (2026E), Morgan Stanley (2027E–28E). Non-TSMC is the difference, a market proxy.', notes('3-5')),
        cs("3-6 Two Growth Engines Drive ASE's LEAP Revenue Expansion", K03, "Two Growth Engines Drive ASE's LEAP Revenue Expansion",
           'TSMC-outsourced WoS + Full Process Revenue', growth_engines(),
           swatches([('TSMC-outsourced WoS', BLUE), ('Full Process', TEAL)]) +
           swatches([('ATM GM', ORANGE)]).replace('<span>', '<span data-step="2" data-fx="fade">'),
           f'Source: {MODEL_FILE}, Sales-buildup CR:CU rows 7–8, 10–11, 66–67, 111. Revenue in NT$ bn. ATM gross margin covers the entire ATM segment.', notes('3-6'))]
    # 12/18 (user): 3-7 left the main deck; the ASE margin story is on 3-6, the peer comparison is Q&A backup (A-17)
    margin_appendix = cs('A-17 Gross margin vs. listed peers', KA, 'ASE has kept a higher gross margin than its largest listed peers',
           'Historical gross margin (%)  |  ASE = ATM segment; peers = company total', margins(panel=False),
           swatches([('ASE ATM', BLUE)] + [(n, PEER_COL[n]) for n in ('Amkor', 'PTI', 'JCET', 'TFME', 'Huatian')]),
           f'Sources: {MODEL_FILE}, Sales-buildup; ASEH earnings releases; Amkor, PTI and JCET financials and research; TFME and Huatian annual reports (team peer workbook, GM5, GM7). '
           'ASE is the ATM segment gross margin (includes testing); peers are company-wide gross margins, so the bases differ. '
           'TFME and Huatian 2026 quarters: press coverage of 1Q/1H/9M reports; TFME 2Q26 and Huatian 3Q26 derived from cumulative figures.', notes('A-17'))
    cash_appendix = cs('A-16 Strong Cash Generation Supports Capacity Expansion', KA, 'Strong Cash Generation Supports Capacity Expansion',
           'Net Income, OCF & FCF', cash(),
           swatches([('Net Income', NAVY), ('OCF', BLUE), ('FCF', ORANGE)]),
           f'Source: {MODEL_FILE}, Model (C), rows 35, 163, 166, 171, 173. FCF = OCF + investing cash flow.', notes('3-8'))
    appendix = [
        cs('A-8 LEAP revenue build-up', KA, 'LEAP revenue build-up', 'LEAP revenue reaches US$14.33bn in FY28E.  |  Revenue: US$mn', a8(), '',
           f'Source: {MODEL_FILE} | Sales-buildup rows 8–14, 52–55, 66–67, 98–103. Annual NT$ revenue / FX (31.76 / 31.96 / 31.96). '
           'FY26 Q1–Q3 use fixed 31.3 in revenue formulas; rounding may affect sums.', ''),
        cs('A-9 WoS outsourcing: volume and revenue derivation', KA, 'WoS outsourcing: volume and revenue derivation',
           'From global CoWoS supply to ASE outsourced WoS volume  |  Shipments: k wafers', a9(), '',
           'Source: Sales-buildup rows 66, 77–87, 98, 103, 162. FY27–28 assumes 100% residual allocated to ASE. '
           '', ''),
        cs('A-10 Full Process: customer-level revenue mix', KA, 'Full Process: customer-level revenue mix',
           'Customer build-up for FY26–27; FY28 customer mix is an illustrative allocation.  |  NT$mn', a10(), '',
           'Source: Sales-buildup rows 11, 67, 93, 95, 99, 145–158, 167. Q = k wafers; revenue = NT$mn. *FY28 customer rows are not populated in Excel; '
           'illustrative allocation holds FY27 customer shares constant. FY28 total is from model. Rounded values may not sum.', ''),
        cs('A-11 What does ASE mean by LEAP? (1/2)', KA, 'What does ASE mean by LEAP? (1/2)', '', a11(1), '', '', ''),
        cs('A-12 What does ASE mean by LEAP? (2/2)', KA, 'What does ASE mean by LEAP? (2/2)', '', a11(2), '', '', '')]
    clean = lambda ss: '\n'.join(r.rstrip() for r in '\n'.join(ss).splitlines())
    return clean(company), clean(economics), appendix, cash_appendix + '\n' + margin_appendix
