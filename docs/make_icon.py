from pathlib import Path

from visual_abstract.svg import circle, path, rect, save

OUT = Path(__file__).resolve().parents[1] / ".claude-plugin" / "icon.svg"
S = 1024
NAVY = "#2f4a7a"
YELLOW = "#ECE18B"
CREAM = "#F4F2E6"

rect(0, 0, S, S, fill=NAVY, rx=220)
path("M330,170 L490,450 L170,450 Z", stroke=CREAM, sw=0, fill=CREAM)
circle(694, 310, 150, fill=YELLOW)
rect(362, 560, 300, 300, fill=CREAM, rx=36)

save(OUT, S, S, bg="none")
