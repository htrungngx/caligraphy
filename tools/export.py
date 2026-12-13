"""Exports generated from entries.json (never edit the outputs by hand).

Phase 2 (2026-12-12, after the calligrapher approved batch 01): every entry is a two-way bridge.
- Visitor side (English): how to say the Vietnamese word, what it means, when to use it.
- Calligrapher side (Vietnamese): the meaning, the English word to say aloud, written in Vietnamese
  letters (say_en_vi from tools/enphon.py), and when to use it.
Not published (kept in entries.json as the record): cultural_note ("Ghi chú") and calligrapher_gloss
("Bản in trong quyển mẫu của ông").

Outputs:
1. output/batch-01/collection.csv: spreadsheet.
2. output/batch-01/booklet/index.html: printable A4 booklet, two entries per page.
Usage: python3 -I tools/export.py
"""
import csv
import html
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "output", os.environ.get("BATCH", "batch-01"))  # BATCH=batch-02 selects another batch
SECTION = {
    "DT": ("Chữ đơn", "Single characters"),
    "A": ("Kinh doanh – Thương mại", "Business and trade"),
    "B": ("Cuộc sống – Sức khỏe", "Life and health"),
    "C": ("Chúc thọ – Sức mạnh – Ý thức", "Long life, strength and resolve"),
    "D": ("Học hành thi cử – Cần mẫn thành công", "Study, exams and hard work"),
    "E": ("Tâm tưởng sự thành", "May your wishes come true"),
    "TN": ("Thành ngữ bốn chữ", "Four-character sayings"),
    "BR": ("Bút tích của ông", "From the calligrapher's own hand"),
}
SCRIPT = {"han": ("chữ Hán", "Chinese character"), "nom": ("chữ Nôm", "Vietnamese Nôm character")}
ORDER = ["DT", "A", "B", "C", "D", "E", "TN", "BR"]


def load(p, default):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def esc(s):
    return html.escape(s or "")


def sort_key(e):
    lst = e["id"].split("-")[0]
    return (ORDER.index(lst) if lst in ORDER else 99, [int(x) for x in e["id"].split("-")[1:]])


def chars(e):
    return "".join(c["char"] or "□" for c in e["characters"])


def export_csv(entries):
    cols = ["id", "chu", "doc", "chu_viet", "nghia_vi", "meaning_en", "visitor_says_it", "tone_hints",
            "ong_noi_tieng_anh", "doc_tieng_anh", "dung_khi", "when_to_use", "muc", "section_en"]
    with open(os.path.join(B, "collection.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for e in sorted(entries, key=sort_key):
            p = e.get("pronunciation") or {}
            sec = SECTION.get(e["id"].split("-")[0], ("", ""))
            w.writerow([
                e["id"], chars(e), e["reading"],
                " · ".join(f"{c['char'] or '□'} {SCRIPT.get(c['script'], ('', ''))[0]}" for c in e["characters"]),
                e["meaning_vi"], e["meaning_en"], p.get("respelling", ""),
                " / ".join(s["tone_hint"] for s in p.get("syllables", [])),
                e.get("say_en", ""), e.get("say_en_vi", ""),
                (e.get("usage") or {}).get("vi", ""), (e.get("usage") or {}).get("en", ""), sec[0], sec[1],
            ])


CSS = """
@font-face { font-family: 'NomNaTong'; src: url('fonts/NomNaTong-Regular.ttf'); }
@page { size: A4; margin: 11mm; }
body { font-family: 'Times New Roman', 'Noto Serif', serif; font-size: 13pt; color: #111; line-height: 1.3; }
h1 { font-size: 28pt; margin: 0 0 2mm; } h2 { font-size: 20pt; border-bottom: 2px solid #333; margin-top: 8mm; }
.sub { font-size: 15pt; color: #444; margin: 0 0 6mm; }
.cover { page-break-after: always; } .cover p { font-size: 15pt; }
.card { border: 1.5px solid #444; border-radius: 6px; padding: 4mm; margin: 0 0 4mm; page-break-inside: avoid; }
.top { display: grid; grid-template-columns: 34mm 1fr; gap: 5mm; align-items: center; margin-bottom: 3mm; }
.top img { width: 34mm; border: 1px solid #aaa; }
.han { font-family: 'NomNaTong', serif; font-size: 34pt; line-height: 1; }
.read { font-size: 22pt; font-weight: bold; } .script { font-size: 11pt; color: #555; font-weight: normal; }
.sides { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.side { border-radius: 4px; padding: 3mm; }
.vi { background: #fbf3e6; } .en { background: #eef3fb; }
.side h3 { margin: 0 0 1.5mm; font-size: 11pt; text-transform: uppercase; letter-spacing: .04em; color: #555; }
.say { font-size: 17pt; font-weight: bold; } .say-vi { font-size: 19pt; font-weight: bold; letter-spacing: .02em; }
.ong-read { display: block; font-size: 15pt; color: #7a7a7a; font-weight: bold; text-transform: none; letter-spacing: 0; margin-top: 1mm; }
.lbl { font-weight: bold; } p { margin: 1.2mm 0; } .hint { font-size: 11pt; color: #444; }
"""


def card(e):
    p = e.get("pronunciation") or {}
    u = e.get("usage") or {}
    scripts = " · ".join(f"{c['char'] or '□'} {SCRIPT.get(c['script'], ('', ''))[0]}" for c in e["characters"])
    hints = " / ".join(f"{s['syllable']}: {s['tone_hint']}" for s in p.get("syllables", []))
    title = f"{esc(e['title_vi'])} · " if e.get("title_vi") else ""
    return f"""
<div class="card">
  <div class="top">
    <img src="crops/{esc(e['id'])}.jpg" alt="{esc(e['reading'])}">
    <div><div class="han">{esc(chars(e))}</div><div class="read">{title}{esc(e['reading'])}</div>
    <div class="script">{esc(scripts)}</div></div>
  </div>
  <div class="sides">
    <div class="side vi" lang="vi">
      <h3>Tiếng Việt</h3>
      <p><span class="lbl">Nghĩa:</span> {esc(e['meaning_vi'])}</p>
      <p><span class="lbl">Dùng khi:</span> {esc(u.get('vi'))}</p>
    </div>
    <div class="side en" lang="en">
      <h3>English · <span class="say">{esc(e.get('say_en'))}</span>
          <span class="ong-read" lang="vi">{esc(e.get('say_en_vi'))}</span></h3>
      <p><span class="lbl">Say it:</span> <span class="say">{esc(p.get('respelling'))}</span>
         <span class="hint">({esc(hints)})</span></p>
      <p><span class="lbl">Meaning:</span> {esc(e['meaning_en'])}</p>
      <p><span class="lbl">When to use:</span> {esc(u.get('en'))}</p>
    </div>
  </div>
</div>"""


POCKET_CSS = """
@page { size: A4; margin: 12mm; }
body { font-family: 'Times New Roman', 'Noto Serif', serif; color: #111; }
h1 { font-size: 24pt; margin: 0 0 2mm; } p { font-size: 14pt; margin: 0 0 5mm; }
h2 { font-size: 16pt; margin: 6mm 0 2mm; border-bottom: 2px solid #333; }
table { width: 100%; border-collapse: collapse; font-size: 15pt; }
td { border-bottom: 1px solid #bbb; padding: 1.6mm 2mm; vertical-align: top; }
td.r { font-weight: bold; width: 34%; } td.en { width: 30%; } td.say { font-weight: bold; font-size: 17pt; }
tr { page-break-inside: avoid; }
"""


def export_pocket(entries):
    """The calligrapher's own list (not for customers): English word + how to read it aloud."""
    rows, current = [], None
    for e in sorted(entries, key=sort_key):
        sec = e["id"].split("-")[0]
        if sec != current:
            current = sec
            rows.append(f"</table><h2>{esc(SECTION.get(sec, (sec, ''))[0])}</h2><table>")
        rows.append(f"<tr><td class='r'>{esc(e['reading'])}</td><td class='en'>{esc(e.get('say_en'))}</td>"
                    f"<td class='say'>{esc(e.get('say_en_vi'))}</td></tr>")
    doc = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Sổ tay tiếng Anh của ông</title>
<style>{POCKET_CSS}</style></head><body>
<h1>Sổ tay tiếng Anh của ông</h1>
<p>Cột cuối là cách đọc từ tiếng Anh bằng chữ Việt. Đọc mạnh phần IN HOA.
Ví dụ: Phúc → Happiness → <b>HÉP-pi-nẹt</b>.</p>
<table>{''.join(rows)}</table></body></html>"""
    out = os.path.join(B, "booklet", "so-tay-cua-ong.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc.replace("<table></table>", ""))


def export_booklet(entries):
    out = os.path.join(B, "booklet")
    os.makedirs(os.path.join(out, "crops"), exist_ok=True)
    os.makedirs(os.path.join(out, "fonts"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "reference", "fonts", "NomNaTong-Regular.ttf"), os.path.join(out, "fonts"))
    for e in entries:
        src = os.path.join(B, "crops", e["id"] + ".jpg")
        if os.path.exists(src):
            shutil.copy(src, os.path.join(out, "crops"))
    parts = [f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<title>Bộ chữ thư pháp của ông · The calligrapher's collection</title><style>{CSS}</style></head><body>
<div class="cover">
<h1>Bộ chữ thư pháp của ông</h1><p class="sub">The calligrapher's collection · {len(entries)} chữ / words</p>
<p><b>Cách xem:</b> mỗi chữ có phần tiếng Việt (nghĩa và lúc nên dùng) và phần tiếng Anh cho khách nước ngoài.</p>
<p lang="en"><b>How to read:</b> each word has a Vietnamese part and an English part. Under English, "Say it" shows
how to pronounce the Vietnamese word, with a short hint for its tone.</p>
</div>"""]
    current = None
    for e in sorted(entries, key=sort_key):
        sec = e["id"].split("-")[0]
        if sec != current:
            current = sec
            vi, en = SECTION.get(sec, (sec, ""))
            parts.append(f"<h2>{esc(vi)} <span class='script'>· {esc(en)}</span></h2>")
        parts.append(card(e))
    parts.append("</body></html>")
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


if __name__ == "__main__":
    entries = load(os.path.join(B, "entries.json"), [])
    export_csv(entries)
    export_booklet(entries)
    export_pocket(entries)
    print(f"exported {len(entries)} entries → collection.csv, booklet/index.html, booklet/so-tay-cua-ong.html")
