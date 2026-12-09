"""Render the exact user-designated chapters 02/03 from native PowerPoint pages.

The December 8 source is ASE_Investment_Thesis_Final.pptx (5 company pages,
9 economics/investment-thesis pages). Native PNG pages preserve its typography
and chart contents. Editable PPTX and vector SVGs are retained alongside hashes.
The old svg_anim rules and rewritten headings refer to a previous 12-page deck
and must not be applied to this source. Other chapters keep their own animations.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = json.loads((ROOT / '_build/data/company_economics_pptx.json').read_text(encoding='utf-8'))


def source_slide(item):
    title = html.escape(item['title'], quote=True)
    label = html.escape(item['label'], quote=True)
    deck = html.escape(item['source_deck'], quote=True)
    image = html.escape(item['image'], quote=True)
    notes = ''.join('<p>'+html.escape(p)+'</p>' for p in item['notes'])
    masks = []
    for box in item.get('page_number_masks', []):
        style = (f"left:{box['left']/1280*100:.6f}%;top:{box['top']/720*100:.6f}%;"
                 f"width:{box['width']/1280*100:.6f}%;height:{box['height']/720*100:.6f}%")
        masks.append(f'<span class="pptx-number-mask" aria-hidden="true" style="{style}"></span>')
    page = f'''<section class="slide pptx-page" data-title="{label}" data-source-deck="{deck}" data-source-slide="{item['source_slide']}" aria-label="{title}">
  <h2 class="h2 pptx-semantic-title" hidden>{title}</h2>
  <img class="pptx-visual" src="{image}" alt="{title}" width="2560" height="1440" loading="eager" decoding="sync">
  {''.join(masks)}
  <div class="notes">{notes}</div>
</section>'''
    return '\n'.join(line.rstrip() for line in page.splitlines())


def build_sections(divider, thesis2, thesis3):
    company = [divider('02', 'Company overview', 'Company Overview', '', '', '')]
    economics = [divider('03', 'Investment thesis 1 · LEAP growth',
                        "LEAP drives ASE's earnings growth", '', '', '')]
    for item in SOURCE['slides']:
        # 12/09: source slide 6 (Investment thesis overview) dropped; 01 Conclusion
        # already lists the three theses and the 03-05 dividers carry the roadmap.
        if item['source_slide'] == 6:
            continue
        (company if item['section']=='02' else economics).append(source_slide(item))
    clean = lambda ss: '\n'.join(line.rstrip() for line in '\n'.join(ss).splitlines())
    return clean(company), clean(economics)


EXTRA_CSS = '''
.slide[data-source-deck]{padding:0;background:#fff;letter-spacing:normal;line-height:normal}
.slide[data-source-deck]>.pptx-visual{width:100%;height:100%;max-width:none;flex:none;object-fit:contain}
.slide[data-source-deck]>.pptx-semantic-title{display:none}
.slide[data-source-deck]>.pptx-number-mask{position:absolute;background:#fff;pointer-events:none}
'''
