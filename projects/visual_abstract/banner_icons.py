from visual_abstract.svg import DARK, GREY, LIGHTGREY, add, arrow, circle, esc, path, rect, text

MONO = "DejaVu Sans Mono, Menlo, Consolas, monospace"
RED = "#c0533a"
LAB = 14


def mono(x: float, y: float, s: str, size: float, fill: str) -> None:
    add(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}">{esc(s)}</text>')


def doc(x: float, y: float, w: float, h: float, label: str, c: str) -> None:
    fold = 10
    path(f"M{x},{y} H{x + w - fold} L{x + w},{y + fold} V{y + h} H{x} Z", c, 1.4, fill="white")
    path(f"M{x + w - fold},{y} V{y + fold} H{x + w}", c, 1.2)
    for k in range(3):
        rect(x + 6, y + 14 + k * 7, w - 14 - 6 * (k % 2), 2.5, fill=LIGHTGREY, rx=1)
    if label:
        text(x + w / 2, y + h + 15, label, 12, fill=GREY, anchor="middle")


def icon_read(c: str) -> None:
    for k in range(3):
        doc(0, 4 + k * 40, 40, 30, "", c)
    path("M48,19 C62,19 62,58 72,58 M48,59 H72 M48,99 C62,99 62,58 72,58", GREY, 1.4)
    arrow(72, 58, 84, 58, GREY, 1.6, 7)
    for k, step in enumerate(["Data", "Model", "Result"]):
        cy = 22 + k * 36
        rect(90, cy - 13, 86, 26, fill=c if k == 0 else "white", stroke=c, sw=1.4, rx=13)
        text(133, cy + 5, step, LAB, "bold", fill="white" if k == 0 else c, anchor="middle")
        if k < 2:
            arrow(133, cy + 14, 133, cy + 22, GREY, 1.4, 5)


def icon_draw(c: str) -> None:
    rect(0, 0, 176, 120, fill="#24292f", rx=8)
    for k, col in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        circle(12 + k * 11, 11, 3.5, fill=col)
    code = [("panel", "(x, y, w, h)"), ("card", "(x, y, …)"), ("arrow", "(x1, y1, …)"),
            ("photo_row", "(…)"), ("save", "(\"figure.svg\")")]
    for k, (fn, args) in enumerate(code):
        y = 36 + k * 18
        mono(10, y, fn, 13.5, "#79c0ff")
        mono(10 + len(fn) * 8.2, y, args, 13.5, "#d1d5da")


def icon_check(c: str) -> None:
    rect(0, 6, 116, 84, fill="white", stroke=GREY, sw=1.2, rx=4)
    rect(8, 14, 100, 8, fill=LIGHTGREY, rx=2)
    for k in range(3):
        rect(8 + k * 34, 30, 30, 34, fill=c, opacity=0.18, stroke=c, sw=1, rx=3)
    rect(80, 70, 48, 8, fill=c, opacity=0.6, rx=2)
    rect(8, 70, 50, 8, fill=LIGHTGREY, rx=2)
    rect(74, 64, 60, 20, stroke=RED, sw=2, dash="4,3", rx=4)
    circle(144, 38, 20, fill="white", stroke=DARK, sw=3)
    path("M158,52 L172,66", DARK, 5)
    text(144, 44, "✓", 18, "bold", fill="#3f9585", anchor="middle")
    path("M20,104 C40,122 90,122 112,104", GREY, 1.6)
    arrow(112, 104, 116, 100, GREY, 1.6, 7)
    text(66, 106, "repeat", 14, fill=GREY, style="italic", anchor="middle")


def icon_files(c: str) -> None:
    files = [("SVG", "#4a9c8c"), ("PDF", RED), ("PNG", "#8a5ea0"), (".py", c)]
    for k, (ext, col) in enumerate(files):
        x = (k % 2) * 92
        y = (k // 2) * 62
        fold = 10
        path(f"M{x},{y} H{x + 74 - fold} L{x + 74},{y + fold} V{y + 52} H{x} Z", col, 1.6, fill="white")
        path(f"M{x + 74 - fold},{y} V{y + fold} H{x + 74}", col, 1.2)
        rect(x + 8, y + 18, 58, 22, fill=col, rx=4)
        text(x + 37, y + 34, ext, 15, "bold", fill="white", anchor="middle")
