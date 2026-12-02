"""Reusable icons for visual abstracts: photo cards, similarity matrices, tables, distributions,
cameras, home ranges, neural networks, calendars and map pins."""

import base64
import math
import random
from pathlib import Path

from visual_abstract.svg import DARK, LIGHTGREY, add, circle, path, rect, text

IND = ["#c98f3a", "#4a9c8c", "#8a5ea0", "#c0533a"]  # individuals
RUST = "#c0533a"
NAVYS = ["#f3f5f9", "#d5dcea", "#a9b8d3", "#6f86b1", "#2f4a7a"]
CARD = "#f7f5ef"


def photo_img(x: float, y: float, s: float, color: str, file: Path, rot: float = 0, h: float | None = None) -> None:
    """Photo card holding a real photograph (embedded 4:3 JPEG), s wide and h tall, without clipping (Word drops clipped images)."""
    h = h or s * 0.75
    data = base64.b64encode(Path(file).read_bytes()).decode()
    add(f'<g transform="rotate({rot} {x + s / 2:.1f} {y + h / 2:.1f})">')
    rect(x, y, s, h, fill=CARD, rx=5)
    add(f'<image x="{x:.1f}" y="{y:.1f}" width="{s}" height="{h}" '
        f'preserveAspectRatio="none" xlink:href="data:image/jpeg;base64,{data}"/>')
    rect(x, y, s, h, stroke=color, sw=2.5, rx=5)
    add("</g>")


def photo(x: float, y: float, s: float, color: str, seed: int) -> None:
    """Photo card with a spot pattern standing for an animal's natural markings."""
    rect(x, y, s, s, fill=CARD, stroke=color, sw=2.5, rx=4)
    rng = random.Random(seed)
    for _ in range(7):
        circle(x + rng.uniform(0.2, 0.8) * s, y + rng.uniform(0.2, 0.8) * s, rng.uniform(0.04, 0.09) * s, fill=DARK, opacity=0.85)


def matrix(x: float, y: float, s: float, groups: tuple[int, ...] = (3, 3, 3), seed: int = 1, bars: bool = True,
           conf: tuple[tuple[int, int], ...] = ((1, 4),), colors: list[str] = IND, shades: list[str] = NAVYS) -> None:
    """Similarity matrix with block structure by group; conf lists confusing pairs across groups."""
    n = sum(groups)
    c = s / n
    lab = [g for g, k in enumerate(groups) for _ in range(k)]
    rng = random.Random(seed)
    vals = {}
    for i in range(n):
        for j in range(i, n):
            if i == j:
                v = 4
            elif lab[i] == lab[j]:
                v = rng.choice([3, 3, 4, 2])
            else:
                v = rng.choice([0, 0, 1, 1, 0])
            vals[i, j] = vals[j, i] = v
    for i, j in conf:
        vals[i, j] = vals[j, i] = 3
    for i in range(n):
        for j in range(n):
            rect(x + j * c, y + i * c, c + 0.3, c + 0.3, fill=shades[vals[i, j]])
    rect(x, y, s, s, stroke=LIGHTGREY, sw=1)
    if bars:
        k = 0
        for g, m in enumerate(groups):
            rect(x + k * c, y - 6, m * c, 4, fill=colors[g])
            rect(x - 6, y + k * c, 4, m * c, fill=colors[g])
            k += m


def table(x: float, y: float, w: float, h: float, rows: int = 5, cols: int = 6, seed: int = 3, color: str = DARK,
          bg: str = "white") -> None:
    rng = random.Random(seed)
    rect(x, y, w, h, fill=bg, stroke=color, sw=1.5, rx=2)
    cw, ch = w / cols, h / rows
    for i in range(rows):
        for j in range(cols):
            if rng.random() < 0.38:
                rect(x + j * cw + 1.5, y + i * ch + 1.5, cw - 3, ch - 3, fill=color, opacity=0.85)
    for i in range(1, rows):
        path(f"M{x},{y + i * ch:.1f} H{x + w}", LIGHTGREY, 0.8)


def gauss(x0: float, x1: float, ybase: float, height: float, mu: float, sd: float, color: str,
          fill_op: float = 0.25, sw: float = 2) -> None:
    pts = []
    for k in range(61):
        xx = x0 + (x1 - x0) * k / 60
        pts.append((xx, ybase - height * math.exp(-0.5 * ((xx - mu) / sd) ** 2)))
    d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    path(d + f" L{x1},{ybase} L{x0},{ybase} Z", "none", 0, fill=color, opacity=fill_op)
    path(d, color, sw)


def camera(cx: float, cy: float, s: float = 24, fill: str = "#3d4450", ring: str = "white") -> None:
    rect(cx - s / 2, cy - s / 2, s, s, fill=fill, rx=s * 0.22)
    circle(cx, cy, s * 0.22, fill="none", stroke=ring, sw=s * 0.1)


def home_range(cx: float, cy: float, r: float, color: str, seed: int) -> None:
    circle(cx, cy, r, fill=color, stroke=color, sw=1.5, opacity=0.18)
    circle(cx, cy, r, fill="none", stroke=color, sw=1.5)
    rng = random.Random(seed)
    x, y, ang = cx, cy, rng.uniform(0, 2 * math.pi)
    pts = [(x, y)]
    for _ in range(70):  # correlated random walk kept inside the home range
        ang += rng.gauss(0, 0.9)
        nx, ny = x + 0.16 * r * math.cos(ang), y + 0.16 * r * math.sin(ang)
        if math.hypot(nx - cx, ny - cy) > 0.72 * r:
            ang += math.pi
            continue
        x, y = nx, ny
        pts.append((x, y))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for (ax, ay), (bx, by) in zip(pts[1:], pts[2:]):
        d += f" Q{ax:.1f},{ay:.1f} {(ax + bx) / 2:.1f},{(ay + by) / 2:.1f}"
    path(d, color, 1.1)


def nn(x: float, y: float, w: float, h: float, color: str, layers: tuple[int, ...] = (3, 4, 2)) -> None:
    pos = []
    for li, m in enumerate(layers):
        xx = x + w * li / (len(layers) - 1)
        pos.append([(xx, y + h * (k + 0.5) / m) for k in range(m)])
    for a, b in zip(pos, pos[1:]):
        for p in a:
            for q in b:
                path(f"M{p[0]:.1f},{p[1]:.1f} L{q[0]:.1f},{q[1]:.1f}", color, 0.8, opacity=0.5)
    for layer in pos:
        for p in layer:
            circle(p[0], p[1], 5.5, fill="white", stroke=color, sw=1.8)


def calendar(x: float, y: float, s: float, color: str = DARK) -> None:
    rect(x, y, s, s, fill="white", stroke=color, sw=1.6, rx=3)
    rect(x, y, s, s * 0.28, fill=color, rx=2)
    for i in range(2):
        for j in range(3):
            rect(x + s * (0.15 + 0.25 * j), y + s * (0.42 + 0.27 * i), s * 0.16, s * 0.15, fill=color, opacity=0.7)


def pin(cx: float, cy: float, s: float, color: str = DARK) -> None:
    path(
        f"M{cx},{cy + s * 0.55} C{cx - s * 0.5},{cy} {cx - s * 0.45},{cy - s * 0.5} {cx},{cy - s * 0.5} "
        f"C{cx + s * 0.45},{cy - s * 0.5} {cx + s * 0.5},{cy} {cx},{cy + s * 0.55} Z",
        "none", 0, fill=color,
    )
    circle(cx, cy - s * 0.12, s * 0.15, fill="white")


def nhat(x: float, y: float, arrow_char: str, color: str = RUST) -> None:
    """Estimated abundance N-hat (hat drawn, since combining accents do not render) and a direction."""
    text(x, y, "N", 20, "bold", fill=color, style="italic")
    path(f"M{x + 3},{y - 18} L{x + 9},{y - 23} L{x + 15},{y - 18}", color, 1.8)
    text(x + 19, y, arrow_char, 20, "bold", fill=color)
