"""Render chapters 02/03 directly from the user's final PPTX exports.

Visible text and graphics are PowerPoint-native page renders, not reconstructed charts.
The original editable PPTX is retained in source/ and its SHA-256 is recorded in
data/company_economics_pptx.json. Other sections still use company_economics.py.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))

# Click-by-click reveal of the PowerPoint renders (added 12/08). Each region is a box on the
# 2560 x 1440 render: a white cover hides it until its step, then a clipped copy of the same
# image fades in on top. The image itself is untouched. Regions sit on white background only.
# source_slide: [(step, x1, y1, x2, y2, cue), ...]
REVEAL = {
    1: [(1, 115, 405, 1138, 816, "IC design and wafer fab"), (2, 1138, 405, 1847, 816, "packaging and testing, where ASE sits"),
        (3, 1847, 405, 2445, 816, "system integration"), (4, 115, 816, 2445, 1190, "packaging vs. testing")],
    2: [(1, 115, 410, 985, 1210, "group structure and segment margins"), (2, 1040, 365, 2445, 835, "revenue mix"),
        (3, 1040, 840, 2445, 1265, "gross profit mix")],
    3: [(1, 115, 506, 1262, 1190, "LEAP"), (2, 1262, 506, 2445, 1190, "non-LEAP")],
    4: [(1, 130, 395, 1565, 1200, "end-market chart"), (2, 1615, 485, 2445, 805, "rising computing"),
        (3, 1615, 815, 2445, 1165, "declining non-computing")],
    5: [(1, 115, 455, 2445, 645, "business model flow"), (2, 115, 685, 885, 1115, "why outsource: 01"),
        (3, 895, 785, 1670, 1115, "02"), (4, 1690, 785, 2445, 1115, "03")],
    6: [(1, 115, 535, 1270, 1165, "packaging Q x P"), (2, 1290, 535, 2445, 1165, "testing Q x P")],
    7: [(1, 145, 455, 1625, 735, "oS order flow"), (2, 145, 790, 1625, 1085, "full-process order flow"),
        (3, 1690, 530, 2420, 1085, "revenue per wafer"), (3, 115, 1210, 2445, 1340, "")],
    8: [(1, 300, 780, 1260, 1065, "2024A-2026E"), (2, 1260, 470, 2320, 1065, "2027E-2029E"), (3, 115, 1210, 2445, 1340, "takeaway")],
    9: [(1, 400, 795, 880, 1052, "2026E"), (2, 1140, 570, 1500, 1052, "2027E"), (3, 1880, 450, 2230, 1052, "2028E"),
        (4, 115, 1210, 2445, 1340, "takeaway")],
    10: [(1, 125, 385, 1585, 1225, "revenue and growth chart"), (2, 1630, 515, 2445, 775, "volume-led growth"),
         (3, 1630, 805, 2445, 1075, "higher value per wafer")],
    11: [(1, 115, 375, 1565, 1170, "gross margin history"), (2, 1665, 390, 2445, 680, "30.6% in 3Q26"),
         (3, 1665, 690, 2445, 1105, "why higher margins")],
    12: [(1, 115, 375, 1545, 1200, "net income, OCF and FCF"), (2, 1625, 465, 2445, 655, "01"),
         (3, 1625, 685, 2445, 875, "02"), (4, 1625, 905, 2445, 1115, "03")],
}
W_SRC, H_SRC = 2560, 1440


def reveal_layers(n, image):
    out, cues = [], {}
    for step, x1, y1, x2, y2, cue in REVEAL.get(n, []):
        clip = (f"clip-path:inset({y1 / H_SRC * 100:.2f}% {(W_SRC - x2) / W_SRC * 100:.2f}% "
                f"{(H_SRC - y2) / H_SRC * 100:.2f}% {x1 / W_SRC * 100:.2f}%)")
        out.append(f'<div class="src-cover" style="{clip}"></div>'
                   f'<img class="src-layer" src="{image}" alt="" aria-hidden="true" style="{clip}" data-step="{step}" data-fx="fade">')
        if cue:
            cues.setdefault(step, []).append(cue)
    cue_line = '; '.join(f"click {k}: {' + '.join(v)}" for k, v in sorted(cues.items()))
    return '\n  '.join(out), cue_line


def source_slide(item):
    title = html.escape(item['title'])
    label = html.escape(item['label'], quote=True)
    image = html.escape(item['image'], quote=True)
    layers, cue_line = reveal_layers(item['source_slide'], image)
    notes = (f'<p>[{html.escape(cue_line)}]</p>' if cue_line else '') + ''.join('<p>'+html.escape(p)+'</p>' for p in item['notes'])
    return f'''<section class="slide pptx-page" data-title="{label}" data-source-slide="{item['source_slide']}" aria-label="{title}">
  <h2 class="h2 pptx-semantic-title" hidden>{title}</h2>
  <img class="pptx-visual" src="{image}" alt="{title}" width="2560" height="1440" loading="eager" decoding="sync">
  {layers}
  <div class="notes">{notes}</div>
</section>'''


def build_sections(divider):
    company = [divider('02', 'Company overview', 'Company Overview',
                       '', '', '', art=False)]
    economics = [divider('03', 'Economics', 'Economics',
                         '', '', '', art=False)]
    for item in SOURCE['slides']:
        (company if item['section']=='02' else economics).append(source_slide(item))
    clean = lambda ss: '\n'.join(line.rstrip() for line in '\n'.join(ss).splitlines())
    return clean(company), clean(economics)


EXTRA_CSS = '''
.slide[data-source-slide]{padding:0;background:#fff;letter-spacing:normal;line-height:normal}
.slide[data-source-slide]>.pptx-visual{width:100%;height:100%;max-width:none;flex:none;object-fit:contain}
.slide[data-source-slide] .pptx-visual text,.slide[data-source-slide] .pptx-visual tspan{letter-spacing:normal}
.slide[data-source-slide]>.pptx-semantic-title{display:none}
.slide[data-source-slide]>.src-cover,.slide[data-source-slide]>.src-layer{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:contain;pointer-events:none}
.slide[data-source-slide]>.src-cover{background:#fff}
/* Original PPTX page counters occupy this otherwise empty white header area.
   Scope to source pages so the same removal also applies to overview/presenter clones. */
.slide[data-source-slide]::after{content:"";position:absolute;left:86.7%;top:3.3%;width:8.8%;height:4.9%;background:#fff;pointer-events:none}
'''
