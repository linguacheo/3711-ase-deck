"""A-14: two packaging examples behind the mainstream demand discussion.

The product examples illustrate applications, not disclosed ASE customer awards.
Diagrams are editable SVG concepts, not cross-sections of the named products.
Claim scope and direct sources are recorded in data/non_leap_sources.json.
"""
import json
from pathlib import Path

from company_economics import BLUE, NAVY, esc, line, lines, rect, text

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
    b += text(x + 306, y + 69, 'Bumps', 21, INK)
    b += line(x + 234, y + 63, x + 294, y + 63, '#8b9aaf', 1.5)
    b += text(x + 306, y + 102, 'Substrate', 21, INK)
    b += line(x + 290, y + 96, x + 297, y + 96, '#8b9aaf', 1.5)
    return b


def qfn(x, y):
    """Generic wire-bond QFN cutaway, not the internal construction of TI's IC."""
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
    b += text(x + 307, y + 91, 'Leadframe', 21, INK)
    b += line(x + 281, y + 101, x + 297, y + 85, '#8b9aaf', 1.5)
    return b


def arrow(x1, y, x2):
    return line(x1, y, x2, y, BLUE, 2.5) + path(f'M{x2-9},{y-6} L{x2},{y} L{x2-9},{y+6}', BLUE, 2.5)


def switch_icon(x, y):
    b = rect(x, y, 103, 46, NAVY, 4)
    for p in range(12, 86, 16):
        b += rect(x + p, y + 16, 10, 14, '#fff', 1)
    return b


def dimm(x, y):
    b = rect(x, y, 164, 49, '#a7bad5', 3)
    for p in (9, 44, 114):
        b += rect(x + p, y + 9, 27, 26, NAVY, 2)
    b += rect(x + 80, y + 10, 25, 25, BLUE, 2)
    for p in range(8, 156, 9):
        b += rect(x + p, y + 43, 5, 9, '#c39b51')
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
    b = rect(12, 0, 1576, 81, '#dfe8f8', 8, '#b7c9ea')
    b += text(34, 26, '2026 GENERAL MARKET OUTLOOK [1]', 21, INK, 600)
    b += text(34, 66, '>20% revenue growth', 32, BLUE, 800)
    b += lines(655, 32, ['Management cites AI-adjacent demand and automotive / industrial recovery',
                         'as offsets to weak smartphone and PC demand'], 23, NAVY, gap=32)

    for x, n, title_, subtitle in ((12, '01', 'AI networking', 'FCBGA capability [2]'),
                                  (816, '02', 'Power management', 'QFN capability [2]')):
        b += rect(x, 103, 772, 369, PALE, 8, EDGE)
        b += text(x + 23, 140, n, 25, BLUE, 800)
        b += text(x + 77, 140, title_, 30, NAVY, 700)
        b += text(x + 23, 173, subtitle, 23, INK, 600)
        b += line(x + 23, 188, x + 749, 188, EDGE, 1.5)

    b += fcbga(30, 202)
    b += qfn(831, 202)

    # Application mini-diagrams beside the package cutaways.
    b += switch_icon(608, 216)
    b += text(663, 298, 'Data-center', 23, NAVY, 600, 'middle')
    b += text(663, 327, 'switches', 23, NAVY, 600, 'middle')
    b += arrow(494, 247, 587)
    b += dimm(1391, 216)
    b += text(1473, 298, 'DDR5 server', 23, NAVY, 600, 'middle')
    b += text(1473, 327, 'memory', 23, NAVY, 600, 'middle')
    b += arrow(1297, 247, 1370)

    b += text(35, 400, 'Demand: higher bandwidth in AI cluster networks', 24, NAVY, 600)
    b += text(35, 440, 'Examples: Broadcom Tomahawk 5 / NVIDIA Spectrum-4 [3]', 22, INK)
    b += text(839, 400, 'Demand: local voltage regulation for server memory', 24, NAVY, 600)
    b += text(839, 440, 'Example: TI TPS53830, 35-pin QFN, 5 × 5 mm [4]', 22, INK)

    b += rect(12, 494, 1576, 97, '#dfe8f8', 8, '#b7c9ea')
    b += car(37, 519) + factory(154, 518)
    b += text(245, 532, 'Automotive & industrial recovery [1]', 29, NAVY, 700)
    b += text(245, 570, 'Management identifies both as additional support for mainstream demand', 25, INK)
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
        'TI TPS53830 powers DDR5 server DIMMs, so the PMIC example connects directly to server memory. '
        'These examples explain the demand mechanism, not each product\'s contribution to ASE revenue.</p>'
        '<p><b>中文</b></p><p>這頁用來回應：手機與 PC 偏弱，主流封測為何仍能成長？'
        '管理層在 2026 年 10 月 29 日法說預期，當年 general market business 成長超過 20%，'
        '動能來自車用、工業復甦，以及更重要的 AI 周邊晶片需求。左圖說明交換器晶片的高密度連接需求，'
        '右圖以 TI TPS53830 說明 DDR5 伺服器記憶體的電源管理需求。TI、Broadcom、NVIDIA 是產品供應商例子，'
        '此頁沒有宣稱日月光承接這些具體產品。下方再補上管理層指出的車用與工業復甦。</p>'
        '<p><b>Scope and interpretation</b></p>'
        + ''.join(f'<p>{esc(s)}</p>' for s in DATA['scope_notes'])
        + '<p><b>Sources</b></p><ol>' + links + '</ol>'
    )
    src = (
        'Sources: [1] <a href="' + sources[0]['url'] + '" target="_blank" rel="noopener">ASE 3Q26 call, 29 Oct 2026 (transcript)</a>'
        ' · [2] <a href="' + sources[1]['url'] + '" target="_blank" rel="noopener">ASE Flip Chip</a> / '
        '<a href="' + sources[2]['url'] + '" target="_blank" rel="noopener">QFN</a>'
        ' · [3] <a href="' + sources[3]['url'] + '" target="_blank" rel="noopener">Broadcom Tomahawk 5</a> / '
        '<a href="' + sources[4]['url'] + '" target="_blank" rel="noopener">NVIDIA Spectrum-4</a>'
        ' · [4] <a href="' + sources[5]['url'] + '" target="_blank" rel="noopener">TI TPS53830</a>'
        '<br>Concept diagrams and application examples. No confirmed ASE product awards implied. '
        'General market guidance and the team\'s Non-LEAP model use distinct scopes.'
    )
    return chart_slide(
        'A-14 Non-LEAP growth drivers', 'Appendix',
        'AI Peripherals and End-Market Recovery Support Non-LEAP',
        'Packaging capabilities and product examples behind the mainstream demand discussion',
        exhibit(), '', src, notes,
    )
