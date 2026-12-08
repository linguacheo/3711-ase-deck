"""Render chapters 02/03 directly from the user's final PPTX exports.

Visible text and graphics are PowerPoint-native page renders, not reconstructed charts.
The original editable PPTX is retained in source/ and its SHA-256 is recorded in
data/company_economics_pptx.json. Other sections still use company_economics.py.
"""
import html
import json
import re
from pathlib import Path

import svg_anim

ROOT = Path(__file__).resolve().parent.parent
SOURCE = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))

# 12/08 style pass: bring the PPTX pages into the deck's J Navy Card look (grey page, white card,
# Inter, section kicker + ticker, sentence titles, deck palette). The PPTX in source/ is unchanged;
# data-title labels (and so script_edit.md keys) stay as they were.
TITLES = {
    1: "ASE packages and tests the chips that foundries make",
    2: "ATM is 64% of revenue but 85% of gross profit",
    3: "LEAP is 24% of ATM revenue; mainstream work is the other 76%",
    4: "Computing rose from 22% to 34% of ATM revenue since 1Q25",
    5: "Customers outsource for expertise, scale and flexible capacity",
    6: "Service revenue = volume × price, for packaging and testing",
    7: "Full-process earns US$7.0k per wafer, ~2× oS-only",
    8: "Rising CoWoS output drives outsourced oS demand",
    9: "Non-TSMC demand creates a full-process opportunity",
    10: "Two growth engines drive ASE's LEAP revenue expansion",
    11: "ASE ATM gross margin breaks above 30%",
    12: "Profit and OCF rise, but expansion weighs on FCF",
}
PALETTE = {'#117C83': '#1D4ED8', '#E8F3F3': '#E8EEFB', '#14334D': '#0A2540', '#15344E': '#0A2540',
           '#1D3253': '#0A2540', '#171717': '#0A2540', '#60758A': '#425466'}
TEXT_RE = re.compile(r'<text\b[^>]*font-size="([\d.]+)"[^>]*translate\(([\d.]+) ([\d.]+)\)"[^>]*>[^<]*</text>')
RULE_RE = re.compile(r'<path d="M6[0-9.]+ 1(?:7[5-9]|8[0-2])(?:\.5)? 121[0-9.]+ 1(?:7[5-9]|8[0-2])(?:\.5)?"[^>]*/>')
FONT = 'font-family="Inter,sans-serif"'


def kicker_for(item):
    if item['section'] == '02':
        return 'COMPANY OVERVIEW'
    return 'INVESTMENT THESIS 1 · LEAP GROWTH' if item['source_slide'] >= 7 else 'ECONOMICS'


RUN_RE = re.compile(r'<text\b([^>]*?)transform="translate\(([\d.]+) ([\d.]+)\)"([^>]*)>([^<]*)</text>')


def merge_runs(svg):
    """The PPTX export splits a line at every hyphen into separate runs placed for the export font;
    in the browser's font they overlap ("back-end" -> "bacend"). Join back-to-back runs of one style
    on one baseline into a single text element at the first run's position."""
    out, last, i = [], None, 0
    for m in RUN_RE.finditer(svg):
        style, y = (m.group(1), m.group(4)), m.group(3)
        if (last and m.start() == last['end'] and last['style'] == style and last['y'] == y
                and (last['text'][-1:] in '-–' or m.group(5) in ('-', '–')
                     or (last['text'][-1:].islower() and m.group(5)[:1].islower()))):
            last['text'] += m.group(5)
            last['end'] = m.end()
            continue
        if last:
            out.append(last)
        last = dict(start=m.start(), end=m.end(), style=style, x=m.group(2), y=y, text=m.group(5))
    if last:
        out.append(last)
    parts = []
    for r in out:
        parts.append(svg[i:r['start']])
        parts.append(f'<text{r["style"][0]}transform="translate({r["x"]} {r["y"]})"{r["style"][1]}>{r["text"]}</text>')
        i = r['end']
    parts.append(svg[i:])
    return ''.join(parts)


def restyle(svg, item):
    n = item['source_slide']

    def drop(m):
        size, y = float(m.group(1)), float(m.group(3))
        if y < 60 and size <= 16:            # old kicker and PPTX page counter
            return ''
        if 90 <= y <= 140 and size >= 30:    # old title (may be split into runs)
            return ''
        return m.group(0)
    svg = RULE_RE.sub('', TEXT_RE.sub(drop, svg))
    for a, b in PALETTE.items():
        svg = re.sub(a, b, svg, flags=re.I)
    svg = re.sub(r'aria-label="[^"]*"', f'aria-label="{html.escape(TITLES[n], quote=True)}"', svg, count=1)
    card_top = 140 if n in (8, 9, 10) else 166
    page = ('<rect x="0" y="0" width="1280" height="720" fill="#EEF2F6"/>'
            f'<rect x="54" y="{card_top}" width="1172" height="{682 - card_top}" rx="6" fill="#FFFFFF" stroke="rgba(10,37,64,.12)"/>')
    svg = svg.replace('<rect x="0" y="0" width="1280" height="720" fill="#FFFFFF" />', page, 1)
    top = (f'<text fill="#0A2540" {FONT} font-weight="600" font-size="10.7" letter-spacing="0.85" x="62.4" y="40">{kicker_for(item)}</text>'
           f'<text fill="#8898AA" {FONT} font-size="10" letter-spacing="0.6" x="1217.5" y="40" text-anchor="end">ASE Technology (3711 TT)</text>'
           '<path d="M62.5 52.5 1217.5 52.5" stroke="rgba(10,37,64,.12)" stroke-width="1"/>'
           f'<text fill="#0A2540" {FONT} font-weight="700" font-size="30.7" letter-spacing="-0.3" x="62.4" y="104">{html.escape(TITLES[n])}</text>')
    i = svg.rfind('</svg>')
    return svg[:i] + top + svg[i:]


def source_slide(item):
    title = html.escape(TITLES.get(item['source_slide'], item['title']))
    label = html.escape(item['label'], quote=True)
    n = item['source_slide']
    svg_file = ROOT / item['image'].replace('.png', '.svg')
    cues = svg_anim.CUES.get(n, [])
    cue_line = '; '.join(f'click {k}: {c}' for k, c in enumerate(cues, 1))
    notes = (f'<p>[{html.escape(cue_line)}]</p>' if cue_line else '') + ''.join('<p>'+html.escape(p)+'</p>' for p in item['notes'])
    image = html.escape(item['image'], quote=True)
    if n in svg_anim.RULES and svg_file.exists():   # inline SVG, animated element by element (svg_anim.py)
        svg, _ = svg_anim.annotate(svg_anim.inline(merge_runs(svg_file.read_text(encoding='utf-8')), n), n)
        svg = restyle(svg, item)
        return f'''<section class="slide pptx-page" data-title="{label}" data-source-slide="{n}" aria-label="{title}">
  <h2 class="h2 pptx-semantic-title" hidden>{title}</h2>
  {svg}
  <div class="notes">{notes}</div>
</section>'''
    return f'''<section class="slide pptx-page" data-title="{label}" data-source-slide="{item['source_slide']}" aria-label="{title}">
  <h2 class="h2 pptx-semantic-title" hidden>{title}</h2>
  <img class="pptx-visual" src="{image}" alt="{title}" width="2560" height="1440" loading="eager" decoding="sync">
  <div class="notes">{notes}</div>
</section>'''


def build_sections(divider):
    company = [divider('02', 'Company overview', 'Company Overview',
                       '', '', '')]
    economics = [divider('03', 'Economics', 'Economics',
                         '', '', '')]
    for item in SOURCE['slides']:
        if item['label'].startswith('3-3 '):   # 12/08 new outline: investment thesis 1 starts at 3-3 (see OUTLINE.md)
            economics.append(divider('03', 'Investment thesis 1 · LEAP growth',
                                     'Two engines drive LEAP growth', '', '',
                                     "<p>Our first investment thesis is LEAP growth: how fast ASE's advanced packaging revenue grows, "
                                     "and where the growth comes from: TSMC's CoWoS outsourcing and full-process orders outside TSMC.</p>"))
        (company if item['section']=='02' else economics).append(source_slide(item))
    clean = lambda ss: '\n'.join(line.rstrip() for line in '\n'.join(ss).splitlines())
    return clean(company), clean(economics)


EXTRA_CSS = '''
.slide[data-source-slide]{padding:0;background:#eef2f6;letter-spacing:normal;line-height:normal}
.slide[data-source-slide]>.pptx-visual{width:100%;height:100%;max-width:none;flex:none;object-fit:contain}
.slide[data-source-slide] .pptx-visual text,.slide[data-source-slide] .pptx-visual tspan{letter-spacing:normal}
.slide[data-source-slide]>.pptx-semantic-title{display:none}
'''
