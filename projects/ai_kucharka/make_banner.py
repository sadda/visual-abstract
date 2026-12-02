import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from visual_abstract import svg
from visual_abstract.svg import DARK, GREY, LIGHTGREY, add, arrow, circle, lines, path, rect, save, text

svg.FONT = "Inter, Helvetica Neue, Helvetica, Arial, sans-serif"

HERE = Path(__file__).parent

W = 1500
H = 400

NAVY = "#2f4a7a"
NAVYBG = "#eef1f7"
WORD = "#2b579a"
EXCEL = "#217346"
RULES = "#d4862b"
RULESBG = "#fbf2e6"
MONO = "DejaVu Sans Mono, Menlo, Consolas, monospace"

CARD_Y = 44
CARD_H = 312
CARD_W = 236
GAP = 30
FLOW_X = W - 36 - 4 * CARD_W - 3 * GAP
ICON_Y = 70
DESC_Y = 258


def mono(x: float, y: float, s: str, size: float, fill: str = DARK, weight: str = "normal") -> None:
    add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" xml:space="preserve">{s}</text>')


def document(x: float, y: float, w: float, h: float, color: str, letter: str) -> None:
    fold = w * 0.28
    path(f"M{x},{y} H{x + w - fold} L{x + w},{y + fold} V{y + h} H{x} Z", stroke="#9aa1aa", sw=1.6, fill="white")
    path(f"M{x + w - fold},{y} V{y + fold} H{x + w}", stroke="#9aa1aa", sw=1.6)
    for k in range(3):
        ly = y + 42 + k * 9
        path(f"M{x + 10},{ly} H{x + w - 10}", stroke=LIGHTLINE, sw=3)
    rect(x - 8, y + 8, 28, 24, fill=color, rx=4)
    text(x + 6, y + 26, letter, 17, "bold", fill="white", anchor="middle")


LIGHTLINE = "#d5d9df"


def icon_folders(x: float, y: float) -> None:
    path(f"M{x + 10},{y + 70} V{y + 14} Q{x + 10},{y + 6} {x + 18},{y + 6} H{x + 70} L{x + 82},{y + 20} "
         f"H{x + 196} Q{x + 204},{y + 20} {x + 204},{y + 28} V{y + 70}", stroke="#c9a24a", sw=2, fill="#f2d48a")
    document(x + 34, y + 30, 50, 66, WORD, "W")
    document(x + 88, y + 22, 50, 66, EXCEL, "X")
    document(x + 142, y + 34, 50, 66, WORD, "W")
    path(f"M{x},{y + 84} H{x + 214} L{x + 204},{y + 152} Q{x + 203},{y + 160} {x + 195},{y + 160} "
         f"H{x + 19} Q{x + 11},{y + 160} {x + 10},{y + 152} Z", stroke="#c9a24a", sw=2, fill="#f7dd9c")
    text(x + 107, y + 128, "ZAK001 / ZAK002 / …", 17, "bold", fill="#7a5a17", anchor="middle")


def icon_crawler(x: float, y: float) -> None:
    rect(x, y + 6, 214, 72, fill="white", stroke=NAVY, sw=1.8, rx=10)
    text(x + 107, y + 34, "core", 21, "bold", fill=NAVY, anchor="middle")
    text(x + 107, y + 60, "procházení · převod · hledání", 14, fill=GREY, anchor="middle")
    arrow(x + 107, y + 80, x + 107, y + 104, NAVY, 2.2, 10)
    rect(x, y + 106, 214, 56, fill=RULESBG, stroke=RULES, sw=1.8, rx=10)
    text(x + 107, y + 130, "pravidla firmy", 19, "bold", fill=RULES, anchor="middle")
    text(x + 107, y + 152, "COMTES · CPF · …", 15, fill=GREY, anchor="middle")


def icon_json(x: float, y: float) -> None:
    rect(x, y + 6, 214, 156, fill="#2a2f37", rx=10)
    key = "#9cc3ff"
    val = "#f0c674"
    rows = [
        [("{", "#d0d4da")],
        [('  "Zákazník": ', key)],
        [('    "Pokorný s.r.o."', val)],
        [('  "Materiál": ', key), ('"S355J2"', val)],
        [('  "source": ', key)],
        [('    "Objednavka.docx"', "#a8d8a0")],
        [("}", "#d0d4da")],
    ]
    for i, parts in enumerate(rows):
        cx = x + 14
        for s, c in parts:
            mono(cx, y + 30 + i * 20.5, s.replace('"', "&quot;"), 14.5, c)
            cx += len(s) * 8.75


def icon_table(x: float, y: float) -> None:
    cols = [0, 70, 150, 214]
    rows = 5
    rh = 26
    top = y + 14
    rect(x, top, 214, rows * rh, fill="white", stroke="#9aa1aa", sw=1.6, rx=6)
    rect(x, top, 214, rh, fill=EXCEL, rx=6)
    rect(x, top + rh - 6, 214, 6, fill=EXCEL)
    heads = ["zakázka", "zákazník", "cena"]
    for k, h in enumerate(heads):
        text(x + cols[k] + 8, top + 18, h, 14, "bold", fill="white")
    vals = [["ZAK101", "Pokorný", "42 900"], ["ZAK102", "Kovo a.s.", "18 300"], ["ZAK103", "Hutě", "77 150"],
            ["ZAK104", "Kovex", "9 800"]]
    for r, row in enumerate(vals):
        ry = top + (r + 1) * rh
        if r % 2 == 1:
            rect(x + 1, ry, 212, rh, fill="#eef5f0")
        for k, v in enumerate(row):
            text(x + cols[k] + 8, ry + 18, v, 14, fill=DARK)
    for c in cols[1:-1]:
        path(f"M{x + c},{top + rh} V{top + rows * rh}", stroke=LIGHTLINE, sw=1.2)
    text(x + 107, top + rows * rh + 24, "results.xlsx", 16, "bold", fill=EXCEL, anchor="middle")


STEPS = [
    ("Složky zakázek", ["Word a Excel v libovolné", "hloubce podsložek"], icon_folders),
    ("Crawler", ["společné jádro +", "pravidla pro každou firmu"], icon_crawler),
    ("JSON na zakázku", ["každá hodnota i se", "zdrojovým dokumentem"], icon_json),
    ("Tabulka", ["jeden řádek na zakázku", "v Excelu, k analýze"], icon_table),
]

# ---------------------------------------------------------------- drawing
rect(0, 0, 10, H, fill=NAVY)
text(56, 150, "AI Kuchařka", 58, "bold", fill=NAVY)
lines(58, 200, ["Automatické získávání dat", "z dokumentů Word a Excel", "ve složkách zakázek"], size=25, lh=34,
      fill=DARK)
rect(58, 312, 320, 1.5, fill=LIGHTGREY)
text(58, 342, ".docx · .doc · .xlsx · .xls  →  .json", 18, fill=GREY)

for k, (title, desc, icon) in enumerate(STEPS):
    x = FLOW_X + k * (CARD_W + GAP)
    rect(x, CARD_Y, CARD_W, CARD_H, fill=NAVYBG, stroke="#d5dcea", sw=1.4, rx=16)
    circle(x + 30, CARD_Y + 32, 15, fill=NAVY)
    text(x + 30, CARD_Y + 38, str(k + 1), 17, "bold", fill="white", anchor="middle")
    text(x + 54, CARD_Y + 40, title, 21, "bold", fill=DARK)
    icon(x + (CARD_W - 214) / 2, CARD_Y + ICON_Y - 10)
    lines(x + CARD_W / 2, CARD_Y + DESC_Y, desc, size=17, lh=23, fill=GREY, anchor="middle")
    if k < 3:
        ay = CARD_Y + CARD_H / 2
        arrow(x + CARD_W + 5, ay, x + CARD_W + GAP - 4, ay, NAVY, 3, 13)

save(HERE / "banner.svg", W, H)
