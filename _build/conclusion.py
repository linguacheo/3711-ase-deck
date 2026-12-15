"""Chapter 01 conclusion, rebuilt from the user's supplied reference slide.

Financial values and quote date retain the reference's displayed precision.
Native SVG charts distinguish actuals (grey) and forecasts (blue); each thesis
is one sentence. Source image, transcription and hash are retained for review.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / '_build/data/conclusion_source.json').read_text(encoding='utf-8'))


def mini_chart(chart):
    values = chart['values']
    xs = [58, 154, 250, 346, 442]
    baseline, plot_height = 186, 146
    ys = [baseline - value / chart['max'] * plot_height for value in values]
    o = [f'<svg viewBox="0 0 500 230" role="img" aria-label="{html.escape(chart["title"], quote=True)}, 2024A–2028E">',
         '<line class="cn-baseline" x1="18" y1="186" x2="482" y2="186"/>']
    if chart['kind'] == 'bar':
        for i, (x, y) in enumerate(zip(xs, ys)):
            kind = 'actual' if i < DATA['actual_count'] else 'forecast'
            o.append(f'<rect class="cn-bar cn-{kind}" x="{x-26}" y="{y:.3f}" width="52" height="{baseline-y:.3f}"/>')
    else:
        def points(start, end):
            return ' '.join(f'{xs[i]},{ys[i]:.3f}' for i in range(start, end))
        o.append(f'<polyline class="cn-line cn-actual" points="{points(0, 2)}"/>')
        o.append(f'<polyline class="cn-line cn-forecast" points="{points(1, 5)}"/>')
        for i, (x, y) in enumerate(zip(xs, ys)):
            kind = 'actual' if i < DATA['actual_count'] else 'forecast'
            o.append(f'<circle class="cn-dot cn-{kind}" cx="{x}" cy="{y:.3f}" r="6"/>')
    for i, (value, x, y) in enumerate(zip(values, xs, ys)):
        label = f'{value:,.{chart["decimals"]}f}' + chart.get('suffix', '')
        kind = 'actual' if i < DATA['actual_count'] else 'forecast'
        o.append(f'<text class="cn-value cn-{kind}{" cn-last" if i==4 else ""}" x="{x}" y="{y-14:.3f}">{label}</text>')
        o.append(f'<text class="cn-year" x="{x}" y="216">{DATA["years"][i]}</text>')
    o.append('</svg>')
    return '\n'.join(o)


def build_slide():
    metrics = [('Rating', DATA['rating'], 'cn-emphasis'),
               ('Current price', f'NT${DATA["current_price_ntd"]}', ''),
               ('12-month target', f'NT${DATA["target_price_ntd"]}', ''),
               ('Upside potential', f'+{DATA["upside_pct"]:.0f}%', 'cn-emphasis')]
    scorecard = ''.join(f'<div class="cn-metric"><span>{label}</span><strong class="{cls}">{value}</strong></div>' for label, value, cls in metrics)
    charts = ''.join(f'<article class="cn-chart"><h3>{html.escape(c["title"])}</h3>{mini_chart(c)}</article>' for c in DATA['charts'])
    theses = ''.join(f'<div class="cn-thesis"><span>{i:02d}</span><p>{html.escape(text)}</p></div>' for i, text in enumerate(DATA['theses'], 1))
    notes = (f"We rate ASE BUY, with a displayed 12-month target of NT${DATA['target_price_ntd']} versus NT${DATA['current_price_ntd']}, and {DATA['upside_pct']:.1f}% upside. "
             "LEAP growth lifts earnings and ATM margins. WoS outsourcing and full-process support continued LEAP growth. "
             "ASE's scale and technology widen its lead over peers. "
             "Sources: user-provided Conclusion_reference.png, transcribed in _build/data/conclusion_source.json. "
             f"The financial outlook and displayed quote precision follow that source; the share-price date is {DATA['share_price_as_of']}. "
             "Actuals are 2024A–2025A; 2026E–2028E are estimates. Revenue is in NT$bn, EPS in NT$, gross margin and ROE in percent.")
    return f'''<section class="slide s-conclusion" data-title="01 · Conclusion" data-conclusion="true">
  <div class="top"><span class="kicker">Conclusion</span><span class="ticker">ASE Technology (3711 TT)</span></div>
  <h1 class="h2 cn-title">{html.escape(DATA['company'])}</h1>
  <div class="cn-scorecard">{scorecard}</div>
  <div class="cn-main">
    <div class="cn-outlook"><h2>Financial outlook, 2024A–2028E</h2><div class="cn-charts">{charts}</div></div>
    <div class="cn-theses"><h2>Three investment theses</h2><div class="cn-thesis-list">{theses}</div></div>
  </div>
  <div class="cn-footer"><div class="cn-key"><span><i class="cn-key-actual"></i>Actual</span><span><i class="cn-key-forecast"></i>Forecast</span></div><span>Source: Team financial model and estimates. Share price as of {DATA['share_price_as_of']}.</span></div>
  <div class="notes"><p>{html.escape(notes)}</p></div>
</section>'''


EXTRA_CSS = '''
.slide[data-conclusion]{justify-content:flex-start;background:#eef2f6;color:#0a2540}
.slide[data-conclusion] .cn-title{font-size:46px;line-height:1.15;margin:0 0 26px;color:#0a2540}
.slide[data-conclusion] .cn-scorecard{display:grid;grid-template-columns:repeat(4,1fr);background:#fff;border:1.5px solid rgba(10,37,64,.22);padding:22px 0;margin-bottom:26px;flex:none}
.slide[data-conclusion] .cn-metric{display:flex;flex-direction:column;align-items:center;gap:7px;border-right:1.5px solid rgba(10,37,64,.12)}
.slide[data-conclusion] .cn-metric:last-child{border-right:0}
.slide[data-conclusion] .cn-metric>span{font-size:18px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#60758a}
.slide[data-conclusion] .cn-metric strong{font-size:50px;font-weight:800;line-height:1.1;color:#0a2540}
.slide[data-conclusion] .cn-metric strong.cn-emphasis{color:#1d4ed8}
.slide[data-conclusion] .cn-main{display:grid;grid-template-columns:1.62fr 1fr;gap:32px;flex:1;min-height:0}
.slide[data-conclusion] .cn-main h2{font-size:28px;line-height:1.2;margin:0 0 18px;color:#0a2540}
.slide[data-conclusion] .cn-outlook,.slide[data-conclusion] .cn-theses{display:flex;flex-direction:column;min-height:0}
.slide[data-conclusion] .cn-charts{display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:18px;flex:1;min-height:0}
.slide[data-conclusion] .cn-chart{background:#fff;border:1.5px solid rgba(10,37,64,.22);padding:17px 20px 10px;display:flex;flex-direction:column;min-height:0}
.slide[data-conclusion] .cn-chart h3{font-size:23px;font-weight:700;line-height:1.2;margin:0 0 3px;color:#0a2540}
.slide[data-conclusion] .cn-chart svg{width:100%;flex:1;min-height:0;overflow:visible}
.slide[data-conclusion] svg text{font-family:var(--font-sans);text-anchor:middle;letter-spacing:normal}
.slide[data-conclusion] .cn-baseline{stroke:#d4dde8;stroke-width:1.4}
.slide[data-conclusion] .cn-bar.cn-actual,.slide[data-conclusion] .cn-dot.cn-actual{fill:#8597ab}
.slide[data-conclusion] .cn-bar.cn-forecast,.slide[data-conclusion] .cn-dot.cn-forecast{fill:#1d4ed8}
.slide[data-conclusion] .cn-line{fill:none;stroke-width:4;stroke-linejoin:round;stroke-linecap:round}
.slide[data-conclusion] .cn-line.cn-actual{stroke:#8597ab}
.slide[data-conclusion] .cn-line.cn-forecast{stroke:#1d4ed8;stroke-dasharray:10 7}
.slide[data-conclusion] .cn-dot{stroke:#fff;stroke-width:2}
.slide[data-conclusion] .cn-value{font-size:21px;font-weight:500;fill:#60758a}
.slide[data-conclusion] .cn-value.cn-forecast{fill:#1d4ed8}
.slide[data-conclusion] .cn-value.cn-last{font-weight:800}
.slide[data-conclusion] .cn-year{font-size:18px;fill:#60758a}
.slide[data-conclusion] .cn-thesis-list{display:grid;grid-template-rows:repeat(3,minmax(0,1fr));gap:18px;flex:1;min-height:0}
.slide[data-conclusion] .cn-thesis{display:grid;grid-template-columns:42px 1fr;align-items:center;gap:20px;background:#fff;border:1.5px solid rgba(10,37,64,.22);padding:24px}
.slide[data-conclusion] .cn-thesis>span{align-self:start;padding-top:4px;font-size:20px;font-weight:700;color:#1d4ed8}
.slide[data-conclusion] .cn-thesis p{margin:0;font-size:32px;font-weight:600;line-height:1.3;color:#0a2540}
.slide[data-conclusion] .cn-footer{display:flex;align-items:center;justify-content:space-between;gap:30px;padding-top:16px;font-size:14px;color:#60758a;flex:none}
.slide[data-conclusion] .cn-key{display:flex;gap:24px;font-size:16px}
.slide[data-conclusion] .cn-key span{white-space:nowrap}
.slide[data-conclusion] .cn-key i{display:inline-block;width:16px;height:16px;margin-right:8px;vertical-align:-2px}
.slide[data-conclusion] .cn-key-actual{background:#8597ab}.slide[data-conclusion] .cn-key-forecast{background:#1d4ed8}
'''
