"""Icons of the turtle re-identification visual abstract: one per pipeline step, drawn at the origin in colour c."""

import json
from pathlib import Path

from visual_abstract.icons import photo_img
from visual_abstract.svg import DARK, GREY, arrow, circle, path, rect, text

PHOTO_DIR = Path(__file__).parent / "photos"  # thumbnails from make_thumbnails.py
PART_COLORS = {"head": "#c0533a", "front": "#3f9585", "hind": "#8a5ea0"}
MATCH = "#9be15d"
LAB = 16  # icon label size before the 1.25 card-icon scale (= 20 px)


def photo_file(name: str) -> Path:
    return PHOTO_DIR / f"{name}.jpg"


def icon_detection(c: str) -> None:
    """Photo with the detected body parts, and a legend."""
    x, y, w, h = 13, 0, 150, 100
    photo_img(x, y, w, "#d5d7da", photo_file("detection"), h=h)
    for b in json.loads((PHOTO_DIR / "boxes.json").read_text()):
        rect(x + b["x"] * w, y + b["y"] * h, b["w"] * w, b["h"] * h, stroke=PART_COLORS[b["part"]], sw=2.4, rx=2)
    for k, (part, color) in enumerate(PART_COLORS.items()):
        lx = 6 + k * 58
        rect(lx, 107, 11, 11, fill=color, rx=2)
        text(lx + 15, 118, part, LAB, fill=GREY)


def icon_reid(c: str) -> None:
    """Every body part is compared separately; the best part ranks the candidate identities."""
    scores = [[40, 16, 10], [30, 20, 8], [22, 12, 14]]  # per part: bars for the three candidates
    for k, part in enumerate(PART_COLORS):
        y0 = k * 42
        photo_img(0, y0, 34, PART_COLORS[part], photo_file(f"part_{part}"), h=34)
        for j, length in enumerate(scores[k]):
            rect(42, y0 + 3 + j * 11, length, 7, fill=c, opacity=0.85 - 0.25 * j, rx=1.5)
        path(f"M88,{y0 + 17} C100,{y0 + 17} 100,59 112,59", GREY, 1.2)
    arrow(112, 59, 124, 59, GREY, 1.6, 7)
    for j, identity in enumerate(["t441", "t243", "t217"]):
        weight = "bold" if j == 0 else "normal"
        text(128, 37 + j * 22, f"{j + 1}. {identity}", 15, weight, fill=DARK)


def icon_verification(c: str) -> None:
    """Query and database crops with their strongest ALIKED + LightGlue matches (make_matches.py), and the expert's answer."""
    s = 74
    xd = 102  # left edge of the database crop
    photo_img(0, 0, s, "#d5d7da", photo_file("verify_query"), h=s)
    photo_img(xd, 0, s, "#d5d7da", photo_file("verify_database"), h=s)
    matches = json.loads((PHOTO_DIR / "matches.json").read_text())["matches"]
    for m in matches:
        x1, y1 = m["query"][0] * s, m["query"][1] * s
        x2, y2 = xd + m["database"][0] * s, m["database"][1] * s
        path(f"M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", MATCH, 1, opacity=0.9)
        circle(x1, y1, 1.8, fill=MATCH)
        circle(x2, y2, 1.8, fill=MATCH)
    rect(6, 86, 74, 28, fill=c, rx=14)
    text(43, 105, "same", LAB, "bold", fill="white", anchor="middle")
    rect(96, 86, 74, 28, fill="white", stroke=c, sw=1.6, rx=14)
    text(133, 105, "different", LAB - 2, fill=c, anchor="middle")


def icon_propagation(c: str) -> None:
    """Answers -> identity of the encounter."""
    rules = [("same", "t441"), ("all different", "new"), ("two same", "conflict")]
    for k, (answer, result) in enumerate(rules):
        cy = 18 + k * 42
        rect(0, cy - 14, 104, 28, fill="white", stroke=GREY, sw=1.2, rx=14)
        text(52, cy + 5, answer, 15, fill=DARK, anchor="middle")
        arrow(108, cy, 124, cy, GREY, 1.6, 7)
        text(128, cy + 6, result, LAB, "bold", fill=c)
