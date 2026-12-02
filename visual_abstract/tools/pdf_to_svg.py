"""Convert a poster PDF to an SVG for final edits in Figma, with text kept as editable text.

Usage: python pdf_to_svg.py <poster.pdf> <poster.svg> [--keep-glyph-positions]

PyMuPDF writes every line as a <text> element. For Figma, "Inter Medium" is rewritten as Inter with weight 500, and
the per-letter x positions of each line are reduced to the start of the line, so that Figma treats the line as
normal text. Justified lines then lose their extra word spacing. --keep-glyph-positions keeps the exact positions.
Needs PyMuPDF.
"""

import re
import sys
from pathlib import Path

import pymupdf


def first_x(match: re.Match) -> str:
    xs = match.group(1).split()
    return f'x="{xs[0]}"'


def main(pdf_file: Path, svg_file: Path, keep_glyph_positions: bool) -> None:
    doc = pymupdf.open(pdf_file)
    if len(doc) != 1:
        print(f"{pdf_file} has {len(doc)} pages; writing one SVG per page")
    for k, page in enumerate(doc):
        svg = page.get_svg_image(text_as_path=False)
        svg = svg.replace('font-family="Inter Medium"', 'font-family="Inter" font-weight="500"')
        if not keep_glyph_positions:
            svg = re.sub(r'x="([-\d. ]+)"', first_x, svg)
        out_file = svg_file if len(doc) == 1 else svg_file.with_stem(f"{svg_file.stem}_{k + 1}")
        out_file.write_text(svg, encoding="utf-8")
        print("wrote", out_file, f"({svg.count('<text')} text elements, {svg.count('<image')} images)")


if __name__ == "__main__":
    keep = "--keep-glyph-positions" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(Path(args[0]), Path(args[1]), keep)
