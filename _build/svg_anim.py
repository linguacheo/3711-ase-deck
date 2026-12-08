"""Animate the PowerPoint SVG exports of sections 02-03 the way sections 04-05 are animated.

The SVG pages (assets/company-economics-pptx/slide-NN.svg) are flat lists of <rect>, <path> and
<text> in a 1280 x 720 space. Each page gets a list of rules; an element whose centre falls inside
a rule's box (and whose fill or stroke matches the rule's colours, if given) is assigned that
rule's click step. The effect follows the element: bars grow, lines draw, markers pop, text fades,
boxes rise. Elements that match no rule stay static (titles, axes, gridlines, legends, sources).
Added 12/08; replaces the region fade-in.
"""
import re

EL = re.compile(r'<(rect|path|text)\b([^>]*?)(/>|>(.*?)</text>)', re.S)

# rule: (step, (x1, y1, x2, y2), options)
#   colors: fill/stroke colours to match; fx: effect for rects; stagger: 'x' or 'y';
#   minh: skip rects thinner than this (axis lines); maxw: skip anything wider (gridlines, thresholds)
CHART = dict(maxw=260, minh=3)
RULES = {
    1: [(1, (57, 202, 569, 408), {}), (2, (569, 202, 923, 408), {}), (3, (923, 202, 1222, 408), {}),
        (4, (57, 408, 1222, 595), {})],
    2: [(1, (57, 205, 500, 605), {}),
        (2, (520, 182, 1222, 417), dict(fx='grow-x', stagger='y')),
        (3, (520, 420, 1222, 632), dict(fx='grow-x', stagger='y'))],
    3: [(1, (57, 253, 631, 595), {}), (2, (631, 253, 1222, 595), {})],
    4: [(2, (807, 242, 1222, 402), {}), (3, (807, 407, 1222, 582), {})],   # the chart itself is a picture: see PICTURE
    5: [(1, (57, 227, 1222, 322), {}), (2, (57, 342, 442, 557), {}), (3, (447, 392, 835, 557), {}),
        (4, (845, 392, 1222, 557), {})],
    6: [(1, (57, 267, 635, 582), {}), (2, (645, 267, 1222, 582), {})],
    7: [(1, (72, 227, 812, 367), {}), (2, (72, 395, 812, 542), {}),
        (3, (845, 265, 1210, 542), dict(fx='grow-x')), (3, (57, 605, 1222, 670), {})],
    8: [(1, (170, 240, 1120, 531), dict(colors=['#94A3B8', '#1D3253'], fx='grow-y', stagger='x', **CHART)),
        (2, (170, 240, 1120, 531), dict(colors=['#2563EB', '#FFFFFF'], fx='grow-y', stagger='x', **CHART)),
        (3, (170, 230, 1120, 500), dict(colors=["#171717"], stagger="x")),
        (3, (57, 605, 1222, 670), {})],
    9: [(1, (190, 225, 1120, 530), dict(colors=['#94A3B8', '#1D3253'], fx='grow-y', stagger='x', **CHART)),
        (2, (190, 225, 1120, 530), dict(colors=['#0D9488', '#FFFFFF'], fx='grow-y', stagger='x', maxw=260)),
        (3, (190, 225, 1120, 425), dict(colors=['#171717'], stagger='x')),
        (4, (57, 605, 1222, 670), {})],
    10: [(1, (140, 225, 740, 537), dict(colors=['#2563EB', '#0D9488'], fx='grow-y', stagger='x', **CHART)),
         (1, (140, 225, 740, 510), dict(colors=['#171717'], stagger='x')),
         (2, (140, 225, 760, 537), dict(colors=['#D97706', '#9333EA', '#FFFFFF'], fx='fade', stagger='x', maxw=260)),
         (3, (820, 255, 1240, 385), {}), (4, (820, 400, 1240, 530), {})],
    11: [(1, (100, 260, 760, 535), dict(colors=['#117C83'], stagger='x', maxw=200)),
         (2, (100, 260, 760, 535), dict(colors=['#B9632E', '#B96832', '#52799C', '#577C9E', '#8A799D', '#8B7C9B'],
                                         stagger='x', maxw=200)),
         (3, (830, 200, 1230, 318), {}), (4, (830, 330, 1230, 545), {})],
    12: [(1, (150, 250, 760, 545), dict(colors=['#15344E', '#117C83'], stagger='x', maxw=200)),
         (2, (150, 250, 760, 560), dict(colors=['#B65A40'], stagger='x', maxw=200)),
         (3, (810, 230, 1230, 330), {}), (4, (810, 340, 1230, 445), {}), (5, (810, 450, 1230, 560), {})],
}
# what each click shows, for the presenter's notes
CUES = {
    1: ["IC design and wafer fab", "packaging and testing, where ASE sits", "system integration", "packaging vs. testing"],
    2: ["group structure and segment margins", "revenue mix bars", "gross profit mix bars"],
    3: ["LEAP", "non-LEAP"],
    4: ["end-market chart", "rising computing", "declining non-computing"],
    5: ["business model flow", "why outsource: 01", "02", "03"],
    6: ["packaging Q x P", "testing Q x P"],
    7: ["oS order flow", "full-process order flow", "revenue per wafer bars + takeaway"],
    8: ["TSMC in-house bars grow", "outsourced oS bars grow", "totals + takeaway"],
    9: ["TSMC CoWoS bars grow", "non-TSMC bars grow", "totals", "takeaway"],
    10: ["revenue bars grow", "growth lines draw", "volume-led growth", "higher value per wafer"],
    11: ["ASE ATM margin line draws", "peer lines draw", "30.6% in 3Q26", "why higher margins"],
    12: ["net income and OCF lines draw", "FCF line draws", "01", "02", "03"],
}
# pages whose chart is an embedded picture: (step, the <g> that holds it)
PICTURE = {4: (1, '<g clip-path="url(#pptx04-clip0)"')}


def _attrs(a):
    return dict(re.findall(r'([\w:-]+)="([^"]*)"', a))


def _bbox(tag, a, inner):
    if tag == 'rect':
        x, y, w, h = (float(a.get(k, 0)) for k in ('x', 'y', 'width', 'height'))
        return x, y, x + w, y + h
    if tag == 'text':
        m = re.search(r'translate\(([-\d.]+) ([-\d.]+)\)', a.get('transform', ''))
        fs = float(a.get('font-size', 12))
        t = re.sub('<[^>]+>', '', inner or '')
        x, y = (float(m.group(1)), float(m.group(2))) if m else (0, 0)
        return x, y - fs * .8, x + len(t) * fs * .52, y
    nums = [float(v) for v in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?', a.get('d', ''))]
    pts = list(zip(nums[0::2], nums[1::2]))
    m = re.search(r'matrix\(([^)]*)\)', a.get('transform', ''))
    if m:
        p, q, r, s, e, f = (float(v) for v in m.group(1).replace(',', ' ').split())
        pts = [(p * x + r * y + e, q * x + s * y + f) for x, y in pts]
    if not pts:
        return 0, 0, 0, 0
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def _match(tag, a, b, box, o):
    x1, y1, x2, y2 = box
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    if not (x1 <= cx <= x2 and y1 <= cy <= y2):
        return False
    w, h = b[2] - b[0], b[3] - b[1]
    if 'maxw' in o and w > o['maxw']:
        return False
    if tag == 'rect' and 'minh' in o and h < o['minh'] and w > 40:
        return False
    if 'colors' in o:
        cols = {a.get('fill', '').upper(), a.get('stroke', '').upper()} if a.get('fill') == 'none' else {a.get('fill', '').upper()}
        return bool(cols & {c.upper() for c in o['colors']})
    return True


def _fx(tag, a, b, o):
    w, h = b[2] - b[0], b[3] - b[1]
    if tag == 'text':
        return 'fade'
    if tag == 'path' and a.get('fill') == 'none':
        # steps.js draws dashed lines by scaleX from (x1, y1), which a <path> does not have
        return 'fade' if a.get('stroke-dasharray') else 'draw'
    if tag == 'path' and w < 16 and h < 16:
        return 'pop'
    if tag == 'rect' and o.get('fx') and (w > 3 and h > 3):
        return o['fx']
    if tag == 'rect' and o.get('fx') == 'fade':
        return 'fade'
    return 'rise' if not o.get('fx') else 'fade'


def annotate(svg, n):
    rules = RULES.get(n)
    if not rules:
        return svg, 0
    head, sep, body = svg.partition('</defs>') if '</defs>' in svg else ('', '', svg)
    found = []
    for m in EL.finditer(body):
        tag, a = m.group(1), _attrs(m.group(2))
        b = _bbox(tag, a, m.group(4))
        if b[2] - b[0] > 1200 and b[3] - b[1] > 700:     # page background
            continue
        for step, box, o in rules:
            if _match(tag, a, b, box, o):
                found.append(((m.start(), m.end()), m.group(1), b, step, o, _fx(tag, a, b, o)))
                break
    # stagger within a step: by x for charts (left to right), by y for horizontal bars
    spans = {}
    for _, tag, b, step, o, fx in found:
        if o.get('stagger'):
            k = (step, o['stagger'])
            v = b[0] if o['stagger'] == 'x' else b[1]
            lo, hi = spans.get(k, (v, v))
            spans[k] = (min(lo, v), max(hi, v))
    out, last = [], 0
    for (pos, end), tag, b, step, o, fx in found:
        delay = 0.0
        if o.get('stagger'):
            lo, hi = spans[(step, o['stagger'])]
            v = b[0] if o['stagger'] == 'x' else b[1]
            delay = .5 * (v - lo) / (hi - lo) if hi > lo else 0
        if tag == 'text' or fx == 'pop':
            delay += .35
        attrs = f' data-step="{step}" data-fx="{fx}"' + (f' data-delay="{delay:.2f}"' if delay else '')
        el = body[pos:end]
        # GSAP reads an element's transform attribute as its own x/y/scale and resets it, which would
        # throw PowerPoint's translate()/matrix() positions away; move it onto a wrapper <g> instead.
        t = re.search(r'\stransform="([^"]*)"', el[:el.index('>') + 1])
        if t:
            el = el[:t.start()] + el[t.end():]
            el = f'<g transform="{t.group(1)}">' + el[:1 + len(tag)] + attrs + el[1 + len(tag):] + '</g>'
        else:
            el = el[:1 + len(tag)] + attrs + el[1 + len(tag):]
        out.append(body[last:pos])
        out.append(el)
        last = end
    out.append(body[last:])
    body = ''.join(out)
    steps = max(s for _, _, _, s, _, _ in found) if found else 0
    if n in PICTURE:
        st, g = PICTURE[n]
        i = body.find(g)
        j = body.find('</g></g>', i) + len('</g></g>')
        body = body[:i] + f'<g data-step="{st}" data-fx="fade">' + body[i:j] + '</g>' + body[j:]
        steps = max(steps, st)
    return head + sep + body, steps


def inline(svg, n):
    """Make one SVG page safe to inline next to the others: each page embeds its own font
    subset under the same family name, so give every page its own name."""
    fam = f'Pptx Noto Sans TC p{n:02d}'
    svg = svg.replace('Pptx Noto Sans TC', fam)
    svg = re.sub(r'<\?xml[^>]*\?>', '', svg)
    return svg
