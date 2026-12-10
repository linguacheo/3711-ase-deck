"""Appendix annual revenue table, using the user's designated screenshot."""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from company_economics import esc

DATA = json.loads((Path(__file__).parent / 'data/annual_revenue_source.json').read_text(encoding='utf-8'))


def one_decimal(value, percent=False):
    rounded = Decimal(value).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    if rounded == 0:
        rounded = abs(rounded)
    return f'{rounded:,.1f}' + ('%' if percent else '')


def cells_for(row):
    cells = []
    for year in DATA['display_years']:
        i = DATA['years'].index(year)
        current, previous = map(Decimal, row['values'][i-1:i+1][::-1])
        revenue = one_decimal(current / 1000)
        yoy = '—' if previous == 0 else one_decimal((current / previous - 1) * 100, True)
        cells.extend((revenue, yoy))
    return cells


STYLE_CSS = '''
.s-annual-revenue .annual-revenue{width:100%;margin:auto 0}
.s-annual-revenue .ar-table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:28px;color:var(--text-1);font-variant-numeric:tabular-nums}
.s-annual-revenue .ar-table th,.s-annual-revenue .ar-table td{padding:14px 25px;line-height:1.35}
.s-annual-revenue .ar-table thead th{background:var(--text-1);color:#fff;font-weight:700}
.s-annual-revenue .ar-table thead tr:first-child th{font-size:29px;text-align:center;padding-top:14px;padding-bottom:9px}
.s-annual-revenue .ar-table thead tr:first-child th:first-child{text-align:left}
.s-annual-revenue .ar-table thead tr:last-child th{font-size:22px;text-align:right;font-weight:500;padding-top:2px;padding-bottom:14px;color:#cbd9ed}
.s-annual-revenue .ar-table thead .ar-year{border-left:2px solid #52667e}
.s-annual-revenue .ar-table tbody th{text-align:left;font-weight:500;border-bottom:1px solid #d5dee9}
.s-annual-revenue .ar-table tbody td{text-align:right;border-bottom:1px solid #d5dee9}
.s-annual-revenue .ar-table .ar-start{border-left:2px solid #c9d3e0}
.s-annual-revenue .ar-table td.ar-yoy{font-size:25px;color:var(--c1);background:#f0f4fb}
.s-annual-revenue .ar-table tr.ar-major th,.s-annual-revenue .ar-table tr.ar-major td{font-weight:750;background:#e9eef5}
.s-annual-revenue .ar-table tr.ar-major td.ar-yoy{background:#dfe8f8}
.s-annual-revenue .ar-table tr.ar-detail th{padding-left:56px;font-size:26px;color:var(--text-2)}
.s-annual-revenue .ar-table tr.ar-total th,.s-annual-revenue .ar-table tr.ar-total td{font-weight:800;background:#dfe8f8;border-top:2px solid var(--text-1);border-bottom:2px solid var(--text-1)}
'''


def build_slide(chart_slide):
    cols = '<col style="width:28%">' + '<col style="width:12%">' * 6
    years = ''.join(f'<th class="ar-year" colspan="2" scope="colgroup">{y}E</th>' for y in DATA['display_years'])
    header = ('<thead><tr><th rowspan="2" scope="col">Business</th>' + years + '</tr><tr>'
              + '<th class="ar-year" scope="col">Revenue</th><th scope="col">YoY</th>' * 3 + '</tr></thead>')
    body = ''
    for row in DATA['rows']:
        key = row['key']
        cls = 'ar-total' if key == 'total' else 'ar-detail' if row.get('parent') else 'ar-major' if key in ('leap', 'non_leap') else ''
        body += f'<tr class="{cls}"><th scope="row">{esc(row["label"])}</th>'
        for i, value in enumerate(cells_for(row)):
            body += f'<td class="{"ar-start" if i % 2 == 0 else "ar-yoy"}">{value}</td>'
        body += '</tr>'
    table = ('<div class="annual-revenue"><table class="ar-table" aria-label="Annual revenue in NT$bn and YoY growth by business, 2026E to 2028E">'
             f'<colgroup>{cols}</colgroup>{header}<tbody>{body}</tbody></table></div>')
    notes = (
        '<p><b>English</b></p><p>Read each year as a pair: revenue in billions of Taiwan dollars, then its year-on-year growth. '
        'The indented packaging, testing and CPO rows are included in LEAP. They are not additional segments. '
        'The Non-LEAP forecast grows 26.7 percent in 2026, 22.2 percent in 2027, then moderates to 14.8 percent in 2028. '
        'The next appendix page explains the demand mechanisms supporting mainstream packaging.</p>'
        '<p><b>中文</b></p><p>每年先看營收，右側接同年的年增率，營收單位為新台幣十億元。'
        'LEAP 下縮排的 packaging、testing、CPO 已包含在 LEAP 中，不可重複加總。'
        'Non-LEAP 在模型中於 2026、2027 年成長 26.7%、22.2%，2028 年放緩至 14.8%。'
        '下一張附錄接著說明主流封測成長的應用與需求動能。</p>'
        '<p><b>Sources and calculation</b></p>'
        f'<p>{esc(DATA["source_title"])} ({DATA["source_date"]}). '
        f'Saved reference: {esc(DATA["source_image"])}. SHA-256: {DATA["source_sha256"]}.</p>'
        f'<p>{esc(DATA["method"])}</p>'
        + ''.join(f'<p>{esc(note)}</p>' for note in DATA['scope_notes'])
    )
    slide = chart_slide(
        DATA['slide'], 'Appendix', 'Annual Revenue and Growth by Business',
        '2026E–2028E consolidated revenue forecast, NT$bn', table, '',
        'Source: team financial model, Consolidated Overview (user-provided screenshot, 10 Dec 2026). '
        'YoY uses NT$mn inputs before display rounding, with 2025 as the base for 2026E. '
        '— = zero prior-year revenue. Rounded components may not sum.', notes,
    )
    return slide.replace('class="slide s-chart s-full"', 'class="slide s-chart s-full s-annual-revenue"', 1)
