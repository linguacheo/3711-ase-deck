"""A-14: two packaging examples behind the mainstream demand discussion.

The product examples illustrate applications, not disclosed ASE customer awards.
Diagrams are editable SVG concepts, not cross-sections of the named products.
Claim scope and direct sources are recorded in data/non_leap_sources.json.
"""
import json
from pathlib import Path

from company_economics import BLUE, NAVY, esc, line, rect, text

DATA = json.loads((Path(__file__).parent / 'data/non_leap_sources.json').read_text(encoding='utf-8'))
PALE, EDGE, INK = '#e9eef5', '#c9d3e0', 'var(--text-2)'


def path(d, color=BLUE, width=3):
    return f'<path d="{d}" style="fill:none;stroke:{color};stroke-width:{width};stroke-linejoin:round;stroke-linecap:round"/>'


def fcbga(x, y):
    """Generic flip-chip BGA cutaway, 310 x 180, with separated label rails."""
    b = rect(x + 20, y + 72, 270, 37, '#9fb3cf', 3)
    b += line(x + 24, y + 88, x + 286, y + 88, '#dce5f2', 2)
    b += rect(x + 78, y + 19, 154, 38, BLUE, 3)
    b += text(x + 155, y + 46, 'Switch die', 23, '#fff', 700, 'middle')
    for p in range(89, 231, 20):
        b += rect(x + p, y + 57, 12, 15, '#d39b43', 2)
    for p in range(43, 288, 32):
        b += f'<circle cx="{x + p}" cy="{y + 125}" r="10" style="fill:#7489a6"/>'
    b += text(x + 155, y + 167, 'BGA solder balls', 22, INK, 400, 'middle')
    b += text(x + 306, y + 102, 'Substrate', 21, INK)
    b += line(x + 290, y + 96, x + 297, y + 96, '#8b9aaf', 1.5)
    return b


def qfn(x, y):
    """Generic wire-bond QFN concept, not a product-specific cross-section."""
    b = rect(x + 22, y + 33, 270, 78, '#d6e1f1', 6, EDGE)
    b += rect(x + 107, y + 60, 100, 32, BLUE, 3)
    b += text(x + 157, y + 84, 'Die', 23, '#fff', 700, 'middle')
    b += rect(x + 85, y + 93, 144, 24, '#94a8c3', 2)
    for p in (33, 52, 261, 280):
        b += rect(x + p, y + 102, 13, 15, '#94a8c3', 1)
    b += path(f'M{x+111},{y+68} Q{x+68},{y+4} {x+40},{y+103}', '#b8842f', 3)
    b += path(f'M{x+203},{y+68} Q{x+246},{y+4} {x+268},{y+103}', '#b8842f', 3)
    b += line(x + 157, y + 118, x + 157, y + 139, '#8b9aaf', 1.5)
    b += text(x + 157, y + 166, 'Exposed thermal pad', 22, INK, 400, 'middle')
    b += text(x + 307, y + 31, 'Bond wire', 21, INK)
    b += line(x + 244, y + 26, x + 295, y + 26, '#8b9aaf', 1.5)
    return b


def car(x, y):
    return (path(f'M{x},{y+35} V{y+18} H{x+12} L{x+24},{y+4} H{x+55} L{x+67},{y+18} H{x+78} V{y+35} Z', BLUE, 3)
            + f'<circle cx="{x+18}" cy="{y+35}" r="8" style="fill:{BLUE}"/><circle cx="{x+60}" cy="{y+35}" r="8" style="fill:{BLUE}"/>'
            + path(f'M{x+29},{y+7} V{y+18} H{x+58}', BLUE, 2))


def factory(x, y):
    return (path(f'M{x},{y+42} V{y+15} L{x+20},{y+25} V{y+15} L{x+42},{y+25} V{y+4} H{x+55} V{y+42} Z', BLUE, 3)
            + ''.join(rect(x+p, y+31, 7, 8, BLUE) for p in (8, 23, 38)))


def exhibit():
    # Match the deck's 1600-unit native illustrations, gray-blue panels and navy headings.
    b = ''
    for x, n, title_, subtitle in ((12, '01', 'FCBGA', 'AI networking [2]'),
                                  (816, '02', 'PMIC', 'QFN packaging example [2]')):
        b += rect(x, 12, 772, 455, PALE, 8, EDGE)
        b += text(x + 28, 58, n, 25, BLUE, 800)
        b += text(x + 82, 58, title_, 32, NAVY, 700)
        b += text(x + 28, 94, subtitle, 23, INK, 600)
        b += line(x + 28, 111, x + 744, 111, EDGE, 1.5)
        b += line(x + 28, 333, x + 744, 333, EDGE, 1.5)

    # Equal scale, placement and label styles for both packaging cutaways.
    b += fcbga(176, 137)
    b += qfn(980, 137)
    b += text(40, 382, 'Use: Data-center switches', 27, NAVY, 600)
    b += text(40, 426, 'Demand: AI networks need higher bandwidth', 25, INK)
    b += text(844, 382, 'Use: AI server and peripheral power', 27, NAVY, 600)
    b += text(844, 426, 'Demand: AI expansion needs power management', 25, INK)

    b += rect(12, 494, 1576, 97, '#dfe8f8', 8, '#b7c9ea')
    b += car(37, 519) + factory(154, 518)
    b += text(245, 532, 'Automotive & Industrial: Gradual Recovery [1]', 29, NAVY, 700)
    b += text(245, 570, 'Gradually recovering demand provides additional support for Non-LEAP growth.', 25, INK)
    return ('<svg class="ce-svg ce-center" viewBox="0 0 1600 605" role="img" '
            'aria-label="AI networking FCBGA and PMIC QFN packaging concepts, with automotive and industrial recovery">'
            + b + '</svg>')


def build_slide(chart_slide):
    sources = DATA['sources']
    links = ''.join(f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["title"])}</a>: {esc(s["supports"])}</li>' for s in sources)
    notes = (
        '<p><b>English</b></p><p>This page answers why mainstream packaging can grow despite weak phones and PCs. '
        'In the 29 October 2026 call, management expected more than 20 percent growth in its general market business, '
        'supported by automotive and industrial recovery and, more importantly, AI-adjacent chips. '
        'The two concepts illustrate where these applications use packaging: flip-chip BGA for high-I/O networking, '
        'and QFN for power management. Tomahawk 5 and Spectrum-4 are networking product examples. '
        'Both panels use the same layout: a generic packaging cutaway, its use, and a demand driver. '
        'Product model names and the general-market growth outlook are retained here rather than on the slide. '
        'Power management serves AI servers, automotive and industrial systems. '
        'DDR5 memory is one PMIC application, not the sole source of demand. '
        'These examples explain the demand mechanism, not each product\'s contribution to ASE revenue.</p>'
        '<p><b>中文</b></p><p>這頁用來回應：手機與 PC 偏弱，主流封測為何仍能成長？'
        '管理層在 2026 年 10 月 29 日法說預期，當年 general market business 成長超過 20%，'
        '動能來自車用、工業復甦，以及更重要的 AI 周邊晶片需求。左圖說明交換器晶片的高密度連接需求，'
        '右圖簡化為 QFN 封裝示意，下方各用一句說明用途與需求：AI 伺服器、車用及工業系統都需要電源管理，'
        '成長背景為 AI 擴建與車用／工業復甦。DDR5 只是應用之一，並非 PMIC 唯一需求來源。'
        'QFN 是封裝例子，並非所有 PMIC 的唯一封裝。此頁沒有宣稱日月光承接圖中產品或量化 PMIC 的營收貢獻。'
        '兩邊統一為封裝圖、用途、需求動能；型號與成長率背景放在備註，降低畫面字量。'
        '下方保留車用與工業緩步復甦。緩步復甦為定性表述，並非管理層逐字引述或量化速度預測。</p>'
        '<p><b>Scope and interpretation</b></p>'
        + ''.join(f'<p>{esc(s)}</p>' for s in DATA['scope_notes'])
        + '<p><b>Sources</b></p><ol>' + links + '</ol>'
    )
    src = (
        'Sources: [1] <a href="' + sources[0]['url'] + '" target="_blank" rel="noopener">ASE 3Q26 call, 29 Oct 2026 (transcript)</a>'
        ' · [2] <a href="' + sources[1]['url'] + '" target="_blank" rel="noopener">ASE Flip Chip</a> / '
        '<a href="' + sources[2]['url'] + '" target="_blank" rel="noopener">QFN</a>'
        ' · <a href="' + sources[5]['url'] + '" target="_blank" rel="noopener">TI PMIC applications</a> / '
        '<a href="' + sources[6]['url'] + '" target="_blank" rel="noopener">data-center power</a>'
        '<br>Illustrative packaging concepts; QFN is one PMIC packaging option.'
    )
    return chart_slide(
        'A-14 Non-LEAP growth drivers', 'Appendix',
        'AI Peripherals and End-Market Recovery Support Non-LEAP',
        'Two packaging applications supporting AI infrastructure',
        exhibit(), '', src, notes,
    )
