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


def overview_slide(item, thesis2, thesis3):
    """Keep the supplied overview header and give all three theses the same treatment.

    The copy comes from the same labels/headlines as chapter 04/05 dividers.
    Cards cover the original rows on the PPTX's 1280 x 720 canvas.
    """
    item = dict(item, label='Investment thesis overview', notes=[
        'Our three investment theses are LEAP-driven earnings growth, LEAP sustainability, '
        'and competitors. ' + thesis2[1] + '. ' + thesis3[1] + '.'
    ])
    rows = [('Investment thesis 1 · LEAP-driven earnings growth',
             'WoS outsourcing • Full Process • ATM margin expansion'), thesis2, thesis3]
    edits = []
    for n, (label, headline) in enumerate(rows, 1):
        top = 202.52 + (n-1)*144
        edits.append(f'<div class="pptx-overview-row" data-thesis="{n}" style="top:{top/720*100:.6f}%">'
                     f'<span class="pptx-overview-number">{n:02d}</span><div class="pptx-overview-copy">'
                     f'<div class="pptx-overview-title">{html.escape(label)}</div>'
                     f'<div class="pptx-overview-detail">{html.escape(headline)}</div></div></div>')
    return source_slide(item).replace('<div class="notes">', '\n  '.join(edits)+'\n  <div class="notes">', 1)


def build_sections(divider, thesis2, thesis3):
    company = [divider('02', 'Company overview', 'Company Overview', '', '', '')]
    economics = [divider('03', 'Investment thesis 1 · LEAP growth',
                        "LEAP drives ASE's earnings growth", '', '', '')]
    overview = None
    for item in SOURCE['slides']:
        if item['source_slide'] == 6:
            overview = overview_slide(item, thesis2, thesis3)
            continue
        (company if item['section']=='02' else economics).append(source_slide(item))
    # The existing overview moves ahead of chapter 03; it is not duplicated.
    if overview:
        company.append(overview)
    clean = lambda ss: '\n'.join(line.rstrip() for line in '\n'.join(ss).splitlines())
    return clean(company), clean(economics)


EXTRA_CSS = '''
.slide[data-source-deck]{padding:0;background:#fff;letter-spacing:normal;line-height:normal}
.slide[data-source-deck]>.pptx-visual{width:100%;height:100%;max-width:none;flex:none;object-fit:contain}
.slide[data-source-deck]>.pptx-semantic-title{display:none}
.slide[data-source-deck]>.pptx-number-mask{position:absolute;background:#fff;pointer-events:none}
.slide[data-source-deck]>.pptx-overview-row{position:absolute;left:4.796875%;width:90.38125%;height:17.611111%;display:grid;grid-template-columns:170px 1fr;align-items:center;background:#f5f8fa;border:1.5px solid #d5e1e7;border-left:10px solid #d5e1e7;color:#536675;font-family:Aptos,Arial,sans-serif;letter-spacing:normal;line-height:1.15}
.pptx-overview-number{display:flex;align-items:center;justify-content:center;height:65%;border-right:1.5px solid #d5e1e7;font-size:56px;font-weight:700}
.pptx-overview-copy{padding:0 34px}
.pptx-overview-title{font-size:38px;font-weight:700;white-space:nowrap}
.pptx-overview-detail{font-size:24px;font-weight:400;margin-top:20px;white-space:nowrap}
'''
