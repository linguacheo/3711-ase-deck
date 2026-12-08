"""Speaker notes you can edit directly: Slides/script_edit.md.

Each slide is one block, keyed by its data-title (the text after "第 N 頁 · " in script.md):

    ## 4-1 Xintec

    ### 中文標題
    ...

    ### English
    ...

    ### 中文
    ...

A slide listed in script_edit.md takes its English notes (and Chinese translation) from there;
any other slide keeps the notes written in the build scripts. build_deck.py applies the file when it
writes index.html, and checks that the "Click one / two ..." count matches the slide's animation steps.
"""
import html
import re
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "script_edit.md"

SECTION_RE = re.compile(r'(<section class="slide[^"]*" data-title="([^"]*)"[^>]*>)(.*?)(</section>)', re.S)
NOTES_RE = re.compile(r'<div class="notes">.*?</div>', re.S)
STEP_RE = re.compile(r'data-step="(\d+)"')
EN_CLICK = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
            "seven": 7, "eight": 8, "nine": 9, "ten": 10}
ZH_CLICK = {"一": 1, "兩": 2, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


def load(path=PATH):
    """{label: {"en": str, "zh": str}} from script_edit.md; {} if the file does not exist."""
    if not path.exists():
        return {}
    text = re.sub(r'<!--.*?-->', '', path.read_text(encoding="utf-8"), flags=re.S)
    out = {}
    for block in re.split(r'^## ', text, flags=re.M)[1:]:
        label, _, body = block.partition("\n")
        parts = dict(re.findall(r'^### (English|中文標題|中文)\s*\n(.*?)(?=^### |\Z)', body, flags=re.M | re.S))
        out[label.strip()] = {"en": " ".join(parts.get("English", "").split()),
                              "zh": " ".join(parts.get("中文", "").split()),
                              "zh_title": " ".join(parts.get("中文標題", "").split())}
    return out


def clicks(en, zh):
    n_en = max([EN_CLICK[w.lower()] for w in re.findall(r'\bClick (\w+)\b', en) if w.lower() in EN_CLICK] or [0])
    n_zh = max([ZH_CLICK[w] for w in re.findall(r'（點(.)下）', zh) if w in ZH_CLICK] or [0])
    return n_en, n_zh


def apply(page, edits=None):
    """Put the English notes from script_edit.md into the deck; print warnings for mismatches."""
    edits = load() if edits is None else edits
    seen = set()

    def swap(m):
        head, label, body, tail = m.groups()
        label = html.unescape(label)
        if label not in edits:
            return m.group(0)
        seen.add(label)
        e = edits[label]
        steps = max([int(x) for x in STEP_RE.findall(body)] or [0])
        n_en, n_zh = clicks(e["en"], e["zh"])
        if n_en != steps:
            print(f"script_edit.md · {label}: English says {n_en} click(s), the slide has {steps} animation step(s)")
        if e["zh"] and n_zh != n_en:
            print(f"script_edit.md · {label}: 中文寫了 {n_zh} 次點擊，英文是 {n_en} 次")
        notes = f'<div class="notes">{html.escape(e["en"], quote=False)}</div>'
        body = NOTES_RE.sub(lambda _: notes, body, count=1) if NOTES_RE.search(body) else body + notes
        return head + body + tail

    page = SECTION_RE.sub(swap, page)
    for label in sorted(set(edits) - seen):
        print(f"script_edit.md · {label}: no slide has this data-title (check the spelling)")
    return page
