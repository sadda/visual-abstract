from pathlib import Path

from visual_abstract import svg

svg.FONT = "Inter, Helvetica Neue, Helvetica, Arial, sans-serif"

from banner_icons import MONO, icon_check, icon_draw, icon_files, icon_read
from visual_abstract.svg import DARK, GREY, LIGHTGREY, add, arrow, circle, esc, lines, rect, save, text

HERE = Path(__file__).parent

W = 1500
H = 400

NAVY = "#2f4a7a"
NAVYBG = "#eef1f7"
YOU = "#d4862b"
YOUBG = "#fbf2e6"

CARD_Y = 44
CARD_H = 312
CARD_W = 236
GAP = 30
FLOW_X = W - 36 - 4 * CARD_W - 3 * GAP
ICON_Y = 66
ICON_SCALE = 1.2
DESC_Y = 262

STEPS = [
    ("Read", ["README, paper, code", "→ a story in steps"], icon_read, NAVY, NAVYBG),
    ("Draw in Python", ["panels, cards, arrows", "from a tested toolkit"], icon_draw, NAVY, NAVYBG),
    ("Look and fix", ["render, check, fix", "overflows and overlaps"], icon_check, NAVY, NAVYBG),
    ("Figure + script", ["SVG, PDF, PNG; edit", "a line and rebuild"], icon_files, YOU, YOUBG),
]

rect(0, 0, 10, H, fill=NAVY)
lines(56, 108, ["Visual", "Abstract"], size=58, lh=64, weight="bold", fill=NAVY)
lines(58, 222, ["Graphical abstracts, banners", "and posters for your repo,", "drawn by Claude Code"], size=22, lh=30,
      fill=DARK)
rect(58, 322, 330, 1.5, fill=LIGHTGREY)
add(f'<text x="58" y="354" font-family="{MONO}" font-size="18" fill="{GREY}">{esc("/visual-abstract:abstract")}</text>')

for k, (title, desc, icon, color, bg) in enumerate(STEPS):
    x = FLOW_X + k * (CARD_W + GAP)
    rect(x, CARD_Y, CARD_W, CARD_H, fill=bg, stroke=color, sw=1.4, rx=16, opacity=1)
    circle(x + 30, CARD_Y + 32, 15, fill=color)
    text(x + 30, CARD_Y + 38, str(k + 1), 17, "bold", fill="white", anchor="middle")
    text(x + 54, CARD_Y + 40, title, 21, "bold", fill=DARK)
    svg.group(x + (CARD_W - 176 * ICON_SCALE) / 2, CARD_Y + ICON_Y, ICON_SCALE)
    icon(color)
    svg.endgroup()
    lines(x + CARD_W / 2, CARD_Y + DESC_Y, desc, size=17, lh=23, fill=GREY, anchor="middle")
    if k < 3:
        ay = CARD_Y + CARD_H / 2
        arrow(x + CARD_W + 5, ay, x + CARD_W + GAP - 4, ay, NAVY, 3, 13)

save(HERE / "banner.svg", W, H)
print("wrote", HERE / "banner.svg")
