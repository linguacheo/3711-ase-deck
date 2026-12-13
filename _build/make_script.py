"""Generate script.md (the speaking script) from the speaker notes in index.html.

script.md is a generated file, like index.html: do not edit it by hand.
To change what someone says, edit Slides/script_edit.md (see script_edit.py), or, for slides
not listed there, the notes in the build scripts (build_deck.py, company_economics.py, gov_val.py), and rebuild.

Runs automatically at the end of `python -I _build/build_deck.py`;
can also be run on its own: `python -I _build/make_script.py` (from the Slides folder).
"""
import hashlib
import html
import json
import re

import script_edit
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "script.md"
ZH = Path(__file__).resolve().parent / "data" / "講稿_zh.json"   # Chinese side of the script

WPM = 140          # assumed English speaking pace, words per minute
TOTAL_MIN = 15     # presentation length

# Sections included in script.md. Each presenter adds their own section number
# here when their notes are ready to read out (e.g. "06").
INCLUDE = ["00", "01", "02", "03", "04", "05", "06", "07", "08"]

# Who presents each section (section number -> name).
SPEAKERS = {
    "00": "黃振維", "01": "黃振維", "02": "黃振維", "03": "黃振維",
    "04": "林冠丞", "05": "林冠丞",
    "06": "黃杉彬", "07": "黃杉彬", "08": "黃杉彬",
}

SECTION_RE = re.compile(r'<section class="slide([^"]*)" data-title="([^"]*)"[^>]*>(.*?)</section>', re.S)
NOTES_RE = re.compile(r'<div class="notes">(.*?)</div>', re.S)
TITLE_RE = re.compile(r'<h[12] class="h[12][^"]*"[^>]*>(.*?)</h[12]>', re.S)
MONEY_RE = re.compile(r'(?:NT|US)\$\s?\d{1,3}(?:,\d{3})*(?:\.\d+)?(?:bn|mn)?')


def clean(fragment):
    text = re.sub(r'<br\s*/?>', '\n', fragment)
    text = re.sub(r'<[^>]+>', '', text)
    return re.sub(r'[ \t]+', ' ', html.unescape(text)).strip()


def parse(page):
    slides, section = [], "00"
    for no, (cls, data_title, body) in enumerate(SECTION_RE.findall(page), 1):
        m = re.match(r'(\d\d|A) · ', data_title)
        if m:
            section = m.group(1)
        notes = NOTES_RE.search(body)
        title = TITLE_RE.search(body)
        slides.append({
            "no": no,
            "section": section,
            "label": html.unescape(data_title),
            "title": clean(title.group(1)) if title else "",
            "notes": clean(notes.group(1)) if notes else "",
            "source": clean(script_edit.unmark_cues(notes.group(1))) if notes else "",   # wording before the [Click N] cues
            "todo": "s-todo" in cls,
            "divider": "s-divider" in cls,
        })
    return slides


def words(text):
    return len(re.findall(r"[A-Za-z0-9$%.,'’\-–]+", text))


def fingerprint(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def render(slides, zh, edits):
    by_sec = {}
    for s in slides:
        by_sec.setdefault(s["section"], []).append(s)
    total_words = sum(words(s["notes"]) for s in slides if not s["todo"])
    out = [
        "# script：講稿（自動產生，請勿手動修改）",
        "",
        "這份檔案由 `_build/make_script.py` 從 `index.html` 的講者備註產生，每次執行 `python -I _build/build_deck.py` 都會一起更新。",
        "要改講稿，直接改 `script_edit.md`（格式見檔頭說明），重建後再提交。還沒搬進 `script_edit.md` 的頁面，講稿仍在 build 程式的 notes 裡（`build_deck.py`、`company_economics.py`、`gov_val.py`）。",
        f"目前收錄的段落：{'、'.join(INCLUDE)}。要把自己的段落放進來，在 `_build/make_script.py` 的 `INCLUDE` 加上段落編號，講者名字填在 `SPEAKERS`。",
        "頁碼是整份簡報的頁碼。",
        "",
        "中文對照：`script_edit.md` 裡的頁面，中英文寫在同一段。其他頁面的中文寫在 `_build/data/講稿_zh.json`，以投影片的 data-title 對應（就是每頁粗體「第 N 頁 · 」後面那串）；那些頁的英文改了，會標「中文需更新」，改好中文後，把那一頁的 `en` 欄位刪掉，重建時會重新記錄。",
        "",
        f"時間以每分鐘 {WPM} 個英文字估算；佔位頁（還沒寫講稿）不計。整場 {TOTAL_MIN} 分鐘。",
        "",
        "## 各段時間",
        "",
        "| 段落 | 講者 | 頁數 | 字數 | 估計時間 | 狀態 |",
        "|---|---|---:|---:|---:|---|",
    ]
    for sec, ss in by_sec.items():
        w = sum(words(s["notes"]) for s in ss if not s["todo"])
        todo = sum(s["todo"] for s in ss)
        name = ss[0]["label"].split(" · ", 1)[-1]
        status = f"{todo} 頁待寫" if todo else "已有講稿"
        out.append(f"| {sec} {name} | {SPEAKERS.get(sec, '待定')} | {len(ss)} | {w} | {w / WPM:.1f} 分 | {status} |")
    out += [
        f"| **已收段落合計** | | **{len(slides)}** | **{total_words}** | **{total_words / WPM:.1f} 分** | |",
        "",
        "## 數字對照",
        "",
        "講稿與標題裡出現的 NT$ 和 US$ 金額，以及出現在哪幾頁。同一件事在不同頁寫成不同數字時，從這裡最容易看出來。",
        "",
        "| 數字 | 頁 |",
        "|---|---|",
    ]
    where = {}
    for s in slides:
        for v in MONEY_RE.findall(s["title"] + " " + s["notes"]):
            if v.startswith("NT$") or v.startswith("US$"):
                where.setdefault(v.replace(" ", ""), []).append(str(s["no"]))
    for v in sorted(where, key=lambda x: (x[:3], float(re.sub(r'[^\d.]', '', x) or 0))):
        pages = sorted(set(where[v]), key=int)
        out.append(f"| {v} | {', '.join(pages)} |")
    if not where:
        out[-2:] = ["（目前收錄的段落裡，標題和講稿沒有寫成 NT$／US$ 的金額。）"]
    out += ["", "## 逐頁講稿", ""]
    for sec, ss in by_sec.items():
        out += [f"### {ss[0]['label']}（講者：{SPEAKERS.get(sec, '待定')}）", ""]
        for s in ss:
            w = words(s["notes"])
            head = f"**第 {s['no']} 頁 · {s['label']}**"
            if s["todo"]:
                out += [head, "", f"> 標題：{s['title']}", "", "（佔位頁，講稿待寫；草稿見 `Outline.md`）", ""]
                continue
            fp = fingerprint(s["source"])
            if s["label"] in edits:   # script_edit.md: English and Chinese are kept together
                z = {"title": edits[s["label"]]["zh_title"] or "（待補）", "notes": edits[s["label"]]["zh"] or "（中文待補）", "en": fp}
            else:
                z = zh.get(s["label"], {})
            if z and "en" not in z:
                z["en"] = fp
            if not z:
                zh_note = "（中文待補）"
            elif z["en"] != fp:
                zh_note = "**⚠ 英文講稿已修改，中文需更新。**\n\n" + z.get("notes", "")
            else:
                zh_note = z.get("notes", "")
            out += [head, "",
                    f"> 標題：{s['title']}  ",
                    f"> 中文：{z.get('title', '（待補）')}", "",
                    "**English**", "", script_edit.mark_cues_md(s["notes"]) or "（沒有講者備註）", "",
                    "**中文**", "", script_edit.mark_cues_md(zh_note), "",
                    f"<sub>{w} 字，約 {w / WPM * 60:.0f} 秒</sub>", ""]
    return "\n".join(out).rstrip() + "\n"


def main():
    page = (ROOT / "index.html").read_text(encoding="utf-8")
    slides = [s for s in parse(page) if s["section"] in INCLUDE]
    zh = json.loads(ZH.read_text(encoding="utf-8")) if ZH.exists() else {}
    before = json.dumps(zh, ensure_ascii=False, sort_keys=True)
    OUT.write_text(render(slides, zh, script_edit.load()), encoding="utf-8")
    if json.dumps(zh, ensure_ascii=False, sort_keys=True) != before:   # first fingerprint of new translations
        ZH.write_text(json.dumps(zh, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}")


if __name__ == "__main__":
    main()
