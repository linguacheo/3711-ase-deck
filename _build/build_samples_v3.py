"""Round-3 style samples: variations around A (Sell-side Navy) and H (Ice Slate).

Same slides as round 2 (one full-width chart, no bullet column).
Run:  python -I _build/build_samples_v3.py   (from the Slides folder)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_samples import STYLES as V1, page  # noqa: E402
from build_samples_v2 import STYLES as V2, slides  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "samples"

CARD = """
.s-full .fig{background:#fff;border-radius:14px;padding:22px 30px 12px;box-shadow:0 1px 2px rgba(15,36,51,.06),0 8px 28px rgba(15,36,51,.07)}
.src{border-top:0}
"""

STYLES = [
    dict(key="J", file="v3-J-navy-card.html", name="Navy Card", theme="corporate-clean",
         blurb="A × H：A 的海軍藍粗線與分隔頁，加上 H 的淺灰藍底和白色圖表卡片。",
         css=V2[0]["css"] + CARD + """
:root{--bg:#eef2f6}
.slide .top{margin-bottom:18px}
"""),
    dict(key="J+", file="v3-J-final.html", name="Navy Card + H divider", theme="corporate-clean",
         blurb="定稿候選：內容頁用 J，分隔頁改成 H 的樣式（淺底、細體大數字、晶圓圖），顏色換成 J 的海軍藍。",
         css=V2[0]["css"] + CARD + """
:root{--bg:#eef2f6}
.slide .top{margin-bottom:18px}
.s-divider{background:var(--bg)}
.s-divider .dv{grid-template-columns:auto 1fr;gap:72px;margin-left:0}
.s-divider .dv-num{color:#1d4ed8;font-weight:200;font-size:300px;text-align:left}
.s-divider .h1{color:var(--accent)}
.s-divider .dv-art{display:block;opacity:.8}
"""),
    dict(key="K", file="v3-K-research-paper.html", name="Research Paper", theme="corporate-clean",
         blurb="券商報告紙本感：暖白紙底、襯線標題（Source Serif）、雙細線頁首、圖表放在細框白卡裡。",
         css="""
:root{--bg:#f7f5f0;--surface:#fff;--text-1:#13233a;--text-2:#4a5568;--text-3:#8a8f98;
  --accent:#13233a;--accent-2:#1f5fa8;--accent-ink:#fff;--border:rgba(19,35,58,.14);
  --c1:#1f5fa8;--c2:#0f8a7a;--c3:#b8641a;--c4:#a8467a;--muted:#b3b8c0}
.action,.s-divider .h1,.s-divider .dv-num,.stat .big{font-family:'Source Serif 4',Georgia,serif}
.action{font-weight:600;letter-spacing:-.01em}
.slide .top{border-bottom:0;box-shadow:0 1px 0 var(--text-1),0 5px 0 -1px var(--bg),0 6px 0 var(--text-1);padding-bottom:12px;margin-bottom:28px}
.slide .top .kicker{color:var(--accent-2)}
.s-full .fig{background:#fff;border:1px solid var(--border);padding:22px 30px 12px}
.src{border-top:0}
.s-divider .dv-num{font-weight:400;font-size:300px;color:var(--accent-2)}
.s-divider .h1{font-weight:600}
.s-divider .stat .big{font-weight:600}
"""),
    dict(key="L", file="v3-L-teal-ledger.html", name="Teal Ledger", theme="corporate-clean",
         blurb="A 的骨架換成 H 的青綠色：白底、青綠粗線、IBM Plex Sans，分隔頁左側青綠色塊。",
         css="""
:root{--bg:#ffffff;--text-1:#0f2433;--text-2:#46606f;--text-3:#7f95a3;
  --accent:#0f766e;--accent-2:#0f766e;--accent-ink:#fff;
  --c1:#0d9488;--c2:#1d4ed8;--c3:#d97706;--c4:#be5a8a;--muted:#a7b4bf;
  --font-sans:'IBM Plex Sans',sans-serif;--font-display:'IBM Plex Sans',sans-serif}
.action{font-weight:700;color:var(--text-1)}
.slide .top{border-bottom:4px solid var(--accent)}
.s-divider{background:linear-gradient(90deg,#0f766e 0 34%,var(--bg) 34%)}
.s-divider .dv{grid-template-columns:34% 1fr;gap:96px;margin-left:-88px}
.s-divider .dv-num{color:#fff;text-align:center;font-size:300px;font-weight:600}
.s-divider .h1{color:var(--text-1)}
"""),
    dict(key="M", file="v3-M-indigo-fog.html", name="Indigo Fog", theme="corporate-clean",
         blurb="H 的卡片換成靛藍：霧灰藍底、左側一條靛藍色邊、膠囊形 kicker。比 A 現代一點。",
         css=CARD + """
:root{--bg:#f1f3f9;--text-1:#151b3a;--text-2:#4b5274;--text-3:#8a90ab;
  --accent:#4338ca;--accent-2:#4338ca;--accent-ink:#fff;
  --c1:#4f46e5;--c2:#0d9488;--c3:#d97706;--c4:#be5a8a;--muted:#b0b6c9}
.slide::before{content:'';position:absolute;left:0;top:0;bottom:0;width:10px;background:var(--accent)}
.slide .top{border-bottom:0;margin-bottom:8px}
.slide .top .kicker{background:#e0e3fb;color:var(--accent);padding:6px 14px;border-radius:999px;font-size:14px}
.action{font-weight:700;color:var(--text-1)}
.s-divider .dv-num{color:var(--accent);font-weight:200;font-size:300px}
.s-divider .dv-art{display:block;opacity:.8}
"""),
    dict(key="N", file="v3-N-forest-sand.html", name="Forest & Sand", theme="corporate-clean",
         blurb="H 的結構換成沙色底與深綠：溫和、沉穩，和一般科技藍做出區隔。",
         css=CARD + """
:root{--bg:#f4f1ea;--text-1:#1c2a22;--text-2:#526158;--text-3:#8c968e;
  --accent:#14532d;--accent-2:#15803d;--accent-ink:#fff;
  --c1:#15803d;--c2:#1d4ed8;--c3:#d97706;--c4:#be5a8a;--muted:#b9bfb6}
.slide .top{border-bottom:2px solid var(--accent);margin-bottom:22px}
.slide .top .kicker{color:var(--accent-2)}
.action{font-weight:700;color:var(--text-1)}
.s-divider .dv-num{color:var(--accent-2);font-weight:300;font-size:300px}
.s-divider .dv-art{display:block;opacity:.7}
"""),
]


def index():
    def cards(sts, n):
        return ''.join(f'''
  <a class="card" href="{s["file"]}">
    <iframe src="{s["file"]}?preview={n}" loading="lazy" tabindex="-1"></iframe>
    <div class="meta"><b>{s["key"]} · {s["name"]}</b><span>{s["blurb"]}</span></div>
  </a>''' for s in sts)
    keep2 = [s for s in V2 if s["key"] in ("A2", "H")]
    return f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><title>3711 簡報風格樣張</title>
<link rel="stylesheet" href="../assets/fonts.css">
<style>
body{{margin:0;padding:48px 56px;font-family:Inter,'Microsoft JhengHei',sans-serif;background:#f3f4f6;color:#111}}
h1{{margin:0 0 6px;font-size:28px}} h2{{margin:48px 0 6px;font-size:22px}} p.sub{{margin:0 0 24px;color:#555}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,576px);gap:28px}}
.card{{display:block;width:576px;background:#fff;border-radius:10px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 10px rgba(0,0,0,.08)}}
.card:hover{{box-shadow:0 6px 24px rgba(0,0,0,.16)}}
iframe{{width:1920px;height:1080px;border:0;transform:scale(.3);transform-origin:0 0;pointer-events:none;display:block;margin-bottom:-756px}}
.meta{{padding:14px 18px 18px;display:flex;flex-direction:column;gap:4px}} .meta span{{color:#555;font-size:14px}}
details{{margin-top:40px}} summary{{cursor:pointer;font-size:18px;font-weight:600}}
</style></head><body>
<h1>日月光（3711）期末簡報：風格樣張</h1>
<p class="sub">點進去後用 → 逐步播放動畫，F 全螢幕，S 簡報者模式。每個樣張三頁：Duration 分隔頁、4-1 LEAP、5-1 市占。</p>
<h2>第三輪（12/03）：圍繞 A 與 H 的變化</h2>
<p class="sub">第一排 4-1、第二排 5-1、第三排分隔頁。最右邊兩個是上一輪的 A2、H 供對照。</p>
<div class="grid">{cards(STYLES + keep2, 2)}</div>
<div class="grid" style="margin-top:28px">{cards(STYLES + keep2, 3)}</div>
<div class="grid" style="margin-top:28px">{cards(STYLES + keep2, 1)}</div>
<details><summary>第二輪：一頁一張圖（6 款）</summary><div class="grid" style="margin-top:20px">{cards(V2, 2)}</div></details>
<details><summary>第一輪：圖＋右側列點（5 款）</summary><div class="grid" style="margin-top:20px">{cards(V1, 2)}</div></details>
</body></html>'''


if __name__ == "__main__":
    body = slides()
    for st in STYLES:
        (OUT / st["file"]).write_text(page(st, body), encoding="utf-8")
    (OUT / "index.html").write_text(index(), encoding="utf-8")
    print("wrote", [s["file"] for s in STYLES])
