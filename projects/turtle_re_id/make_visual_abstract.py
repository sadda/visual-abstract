"""Visual abstract of the multi-body-part re-identification pipeline (turtle_re_id).

Writes visual_abstract.svg next to this script; convert to PDF with
    rsvg-convert -f pdf -o visual_abstract.pdf visual_abstract.svg
Standard library only. Content follows examples/introduction.ipynb of turtle_re_id.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from turtle_icons import icon_detection, icon_propagation, icon_reid, icon_verification, photo_file
from visual_abstract.layout import card, panel, photo_row
from visual_abstract.svg import GREY, arrow, lines, path, save, text

W = 1400
X0, X1 = 24, W - 24
GUT = 20

AUTO, AUTOBG = "#2f4a7a", "#eaeef5"
MANUAL, MANUALBG = "#d4862b", "#fbf2e6"

# query encounter: (date, identity assigned at the end of the notebook)
ENCOUNTERS = {
    "2016-09-11/1": ("2016-09-11", "new"),
    "2018-06-22/1": ("2018-06-22", "t217"),
    "2019-09-01/1": ("2019-09-01", "new"),
    "2019-09-02/1": ("2019-09-02", "t023"),
    "2021-06-22/1": ("2021-06-22", "t243"),
    "2021-06-27/1": ("2021-06-27", "t441"),
}
KNOWN = ["t023", "t217", "t243", "t441"]

# label, title, tag, description, icon, colour, background
STEPS = [
    ("1", "Detection", "automated", ["TurtleDetector finds the", "head and flippers in every", "photo."],
     icon_detection, AUTO, AUTOBG),
    ("2", "Re-identification", "automated", ["Body parts are matched", "separately; the best part", "ranks candidates."],
     icon_reid, AUTO, AUTOBG),
    ("3", "Verification", "manual", ["An expert checks the top", "candidate pairs in the", "Image Comparator app."],
     icon_verification, MANUAL, MANUALBG),
    ("4", "Propagation", "automated", ["Answers give each", "encounter a known", "identity or mark it as new."],
     icon_propagation, AUTO, AUTOBG),
]
NOTES = ["• Database photos processed once", "• Later, only new photos processed", "• No GPU needed",
         "• An expert decides every identity"]

GAP = 32  # between cards; the gaps carry the arrows
CW = (X1 - X0 - 3 * GAP) / 4
CX = [X0 + k * (CW + GAP) for k in range(4)]
ICON_SCALE = 1.4
ICON_W = 176 * ICON_SCALE  # icons are 176 units wide and 120 tall
ICON_H = 120 * ICON_SCALE
ICON_Y = 76
DESC_Y = ICON_Y + ICON_H + 40
DESC_LH = 30
CH = DESC_Y + 2 * DESC_LH + 18
TEXT = {"heading_size": 21, "name_size": 21, "caption_size": 19}  # photo rows
WIDE = (X1 - X0 - GUT) * 0.6  # query and result panels
NARROW = X1 - X0 - GUT - WIDE  # database and notes panels

# ---------------------------------------------------------------- drawing
text(W / 2, 50, "Multi-body-part re-identification of sea turtles", 36, "bold", anchor="middle")

TOP = 80
query_items = [(photo_file("photo_" + e.replace("/", "_")), date, "identity?") for e, (date, _) in ENCOUNTERS.items()]
known_items = [(photo_file(f"photo_{t}"), t, "known turtle") for t in KNOWN]
PH = photo_row(X0, TOP, WIDE, query_items, "QUERY: NEW ENCOUNTERS", **TEXT)
photo_row(X0 + WIDE + GUT, TOP, NARROW, known_items, "DATABASE: KNOWN TURTLES", **TEXT)

CY0 = TOP + PH + 56  # top of the cards
bus = TOP + PH + 24
qx, dx = X0 + WIDE / 2, X0 + WIDE + GUT + NARROW / 2
c1 = CX[0] + CW / 2
path(f"M{qx},{TOP + PH + 2} V{bus} M{dx},{TOP + PH + 2} V{bus} H{c1}", GREY, 2.4)
arrow(c1, bus, c1, CY0 - 4, GREY, 2.4, 12)

for x, (label, title, tag, desc, icon, color, bg) in zip(CX, STEPS):
    card(x, CY0, CW, CH, label, [title], desc, color, bg, icon, ICON_Y, DESC_Y, icon_w=ICON_W, icon_scale=ICON_SCALE,
         title_dx=46, title_size=25, desc_size=24, desc_lh=DESC_LH)
    text(x + 46, CY0 + 60, tag, 19, fill=color, style="italic")
for k in range(3):
    y = CY0 + ICON_Y + ICON_H / 2
    arrow(CX[k] + CW + 3, y, CX[k + 1] - 3, y, GREY, 2.4, 12)

RY0 = CY0 + CH + 40  # top of the result row
c4 = CX[3] + CW / 2
arrow(c4, CY0 + CH + 4, c4, RY0 - 4, GREY, 2.4, 12)
result_items = [(photo_file("photo_" + e.replace("/", "_")), identity, date) for e, (date, identity) in ENCOUNTERS.items()]
RH = photo_row(X0 + NARROW + GUT, RY0, WIDE, result_items, "RESULT: IDENTITY OF EVERY ENCOUNTER", **TEXT)
panel(X0, RY0, NARROW, RH, "COMPUTED ONCE, THEN REUSED", TEXT["heading_size"])
lines(X0 + 22, RY0 + 84, NOTES, size=22, lh=33, fill="#3a3f46")

H = round(RY0 + RH + 20)
out_file = Path(__file__).parent / "visual_abstract.svg"
save(out_file, W, H)
print("wrote", out_file, "size", W, H)
