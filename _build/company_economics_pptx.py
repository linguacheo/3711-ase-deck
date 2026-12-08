"""Render chapters 02/03 directly from the user's final PPTX exports.

Visible text and graphics are PowerPoint-native page renders, not reconstructed charts.
The original editable PPTX is retained in source/ and its SHA-256 is recorded in
data/company_economics_pptx.json. Other sections still use company_economics.py.
"""
import html
import json
from pathlib import Path

import svg_anim

ROOT = Path(__file__).resolve().parent.parent
SOURCE = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))


def source_slide(item):
    title = html.escape(item['title'])
    label = html.escape(item['label'], quote=True)
    n = item['source_slide']
    svg_file = ROOT / item['image'].replace('.png', '.svg')
    cues = svg_anim.CUES.get(n, [])
    cue_line = '; '.join(f'click {k}: {c}' for k, c in enumerate(cues, 1))
    notes = (f'<p>[{html.escape(cue_line)}]</p>' if cue_line else '') + ''.join('<p>'+html.escape(p)+'</p>' for p in item['notes'])
    image = html.escape(item['image'], quote=True)
    if n in svg_anim.RULES and svg_file.exists():   # inline SVG, animated element by element (svg_anim.py)
        svg, _ = svg_anim.annotate(svg_anim.inline(svg_file.read_text(encoding='utf-8'), n), n)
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
                       '', '', '', art=False)]
    economics = [divider('03', 'Economics', 'Economics',
                         '', '', '', art=False)]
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
.slide[data-source-slide]{padding:0;background:#fff;letter-spacing:normal;line-height:normal}
.slide[data-source-slide]>.pptx-visual{width:100%;height:100%;max-width:none;flex:none;object-fit:contain}
.slide[data-source-slide] .pptx-visual text,.slide[data-source-slide] .pptx-visual tspan{letter-spacing:normal}
.slide[data-source-slide]>.pptx-semantic-title{display:none}
/* Original PPTX page counters occupy this otherwise empty white header area.
   Scope to source pages so the same removal also applies to overview/presenter clones. */
.slide[data-source-slide]::after{content:"";position:absolute;left:86.7%;top:3.3%;width:8.8%;height:4.9%;background:#fff;pointer-events:none}
'''
