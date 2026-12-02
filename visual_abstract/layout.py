"""Layout blocks for visual abstracts: panels, labelled steps, band headers, cards, labelled links and photo rows."""

from collections.abc import Callable
from pathlib import Path

from visual_abstract.icons import photo_img
from visual_abstract.svg import GREY, arrow, endgroup, group, lines, rect, text

PANEL_BG = "#f4f4f2"
PANEL_EDGE = "#e1e2df"
CARD_TEXT = "#3a3f46"


def panel(x: float, y: float, w: float, h: float, heading: str | None = None, heading_size: float = 19) -> None:
    rect(x, y, w, h, fill=PANEL_BG, stroke=PANEL_EDGE, sw=1.2, rx=16)
    if heading:
        text(x + 22, y + 15 + heading_size, heading, heading_size, "bold", fill=GREY)


def step_label(cx: float, y: float, title: list[str], sub: list[str], fill: str = GREY) -> None:
    """Bold title lines centred at cx, followed by grey sub-label lines."""
    lines(cx, y, title, size=24, lh=26, weight="bold", anchor="middle")
    lines(cx, y + 26 * (len(title) - 1) + 24, sub, size=20, lh=22, fill=fill, anchor="middle")


def band_header(x: float, y: float, w: float, h: float, label: str, title: str, color: str) -> None:
    rect(x, y, w, h, fill=color, rx=12)
    text(x + 20, y + 34, label, 26, "bold", fill="white")
    text(x + 116, y + 34, title, 23, fill="white")


def card(x: float, y: float, w: float, h: float, label: str, title: list[str], desc: list[str], color: str,
         bg: str, draw_icon: Callable[[str], None], icon_y: float, desc_y: float, icon_w: float = 220,
         icon_scale: float = 1.25, title_dx: float = 88, title_size: float = 22, desc_size: float = 22,
         desc_lh: float = 28) -> None:
    """Card with a coloured label and bold title, an icon centred below it and a description at the bottom.

    draw_icon(color) draws the icon at the origin; it is scaled by icon_scale and centred for width icon_w.
    """
    rect(x, y, w, h, fill=bg, stroke=color, sw=1.4, rx=14)
    text(x + 20, y + 34, label, 20, "bold", fill=color)
    text(x + title_dx, y + 34, title[0], title_size, "bold")
    lines(x + 20, y + 61, title[1:], size=title_size, lh=27, weight="bold")
    lines(x + 20, y + desc_y, desc, size=desc_size, lh=desc_lh, fill=CARD_TEXT)
    group(x + (w - icon_w) / 2, y + icon_y, icon_scale)
    draw_icon(color)
    endgroup()


def link(x: float, y0: float, y1: float, label: str, color: str) -> None:
    """Vertical arrow from y0 down to y1 with a bold label to its right."""
    arrow(x, y0 + 4, x, y1 - 4, color, 3, 13)
    text(x + 16, (y0 + y1) / 2 + 8, label, 21, "bold", fill=color)


def photo_row(x: float, y: float, w: float, items: list[tuple[Path, str, str]], heading: str | None = None,
              heading_size: float = 19, name_size: float = 18, caption_size: float = 17) -> float:
    """Panel with a row of 4:3 photos, each with a bold name and an italic caption. Returns the panel height."""
    slot = w / len(items)
    pw = slot - 16
    ph = pw * 0.75
    name_dy = 8 + name_size
    caption_dy = name_dy + caption_size + 5
    h = 48 + ph + caption_dy + 16
    panel(x, y, w, h, heading, heading_size)
    for k, (file, name, caption) in enumerate(items):
        px = x + k * slot + 8
        py = y + 48
        photo_img(px, py, pw, "#d5d7da", file, h=ph)
        text(px + pw / 2, py + ph + name_dy, name, name_size, "bold", anchor="middle")
        text(px + pw / 2, py + ph + caption_dy, caption, caption_size, fill=GREY, anchor="middle", style="italic")
    return h
