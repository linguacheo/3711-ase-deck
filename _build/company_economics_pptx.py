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


def source_slide(item):
    title = html.escape(item['title'])
    label = html.escape(item['label'], quote=True)
    notes = ''.join('<p>'+html.escape(p)+'</p>' for p in item['notes'])
    image = html.escape(item['image'], quote=True)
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
