"""SVG drawing primitives for visual abstracts. Standard library only, except save_png (resvg-py).

Every drawing call appends an element to a module-level buffer; save() wraps it in an
<svg> element of the given size and writes it; save_png() renders it to PNG with the bundled fonts.
"""

import math
from pathlib import Path

FONTS = Path(__file__).parent / "fonts"

FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"

DARK = "#22262b"
GREY = "#5f6670"
LIGHTGREY = "#c9cdd2"

out = []


def add(s: str) -> None:
    out.append(s)


def reset() -> None:
    out.clear()


def document(w: float, h: float, bg: str = "white") -> str:
    header = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
              f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">')
    background = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>'
    body = [header, background] + out + ["</svg>"]
    return "\n".join(body)


def save(file: Path, w: float, h: float, bg: str = "white") -> None:
    Path(file).write_text(document(w, h, bg), encoding="utf-8")


def save_png(file: Path, w: float, h: float, zoom: float = 2, bg: str = "white") -> None:
    import resvg_py

    svg = document(w, h, bg)
    # The default font stack can reach sans-serif on machines without Helvetica or Arial.
    png = resvg_py.svg_to_bytes(svg_string=svg, zoom=zoom, font_dirs=[str(FONTS)], sans_serif_family="Inter")
    Path(file).write_bytes(bytes(png))


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x: float, y: float, s: str, size: float = 15, weight: str = "normal", fill: str = DARK,
         anchor: str = "start", style: str = "normal", rotate: float | None = None) -> None:
    tr = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
    add(
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" font-style="{style}" fill="{fill}" text-anchor="{anchor}"{tr}>{esc(s)}</text>'
    )


def lines(x: float, y: float, rows: list[str], size: float = 15, lh: float = 20, **kw) -> None:
    for i, r in enumerate(rows):
        text(x, y + i * lh, r, size=size, **kw)


def rect(x: float, y: float, w: float, h: float, fill: str = "none", stroke: str = "none", sw: float = 1,
         rx: float = 0, dash: str | None = None, opacity: float = 1) -> None:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
        f'stroke="{stroke}" stroke-width="{sw}"{d} opacity="{opacity}"/>'
    )


def circle(cx: float, cy: float, r: float, fill: str = "none", stroke: str = "none", sw: float = 1,
           dash: str | None = None, opacity: float = 1) -> None:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}"{d} opacity="{opacity}"/>'
    )


def ell(ex: float, ey: float, rx: float, ry: float, color: str = GREY, sw: float = 1.4) -> None:
    add(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-width="{sw}"/>')


def path(d: str, stroke: str = DARK, sw: float = 2, fill: str = "none", dash: str | None = None,
         opacity: float = 1, cap: str = "round") -> None:
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    add(
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" '
        f'stroke-linejoin="round"{ds} opacity="{opacity}"/>'
    )


def head(x: float, y: float, ang: float, color: str, size: float = 10) -> None:
    """Arrowhead with its tip at (x, y), pointing along angle ang (radians)."""
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    p = [(x, y), (x + size * math.cos(a1), y + size * math.sin(a1)), (x + size * math.cos(a2), y + size * math.sin(a2))]
    add(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in p)}" fill="{color}"/>')


def arrow(x1: float, y1: float, x2: float, y2: float, color: str = GREY, sw: float = 2.5, size: float = 11,
          dash: str | None = None) -> None:
    ang = math.atan2(y2 - y1, x2 - x1)
    path(f"M{x1},{y1} L{x2 - 0.8 * size * math.cos(ang):.1f},{y2 - 0.8 * size * math.sin(ang):.1f}", color, sw, dash=dash)
    head(x2, y2, ang, color, size)


def group(tx: float, ty: float, s: float, cx: float = 0, cy: float = 0) -> None:
    """Open a group scaled by s about (cx, cy) and then translated by (tx, ty)."""
    add(f'<g transform="translate({tx:.1f} {ty:.1f}) scale({s}) translate({-cx:.1f} {-cy:.1f})">')


def endgroup() -> None:
    add("</g>")
