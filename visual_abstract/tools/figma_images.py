"""Extract the images placed in a Figma SVG export, with the crop of each placement applied.

Usage: python figma_images.py <export.svg> <output folder>

Figma places an image as a rectangle filled with a pattern that shows the image under a transform. Every such
rectangle is saved as <layer name>.<png|jpg>, cropped to what the rectangle shows, and placements.json lists the
position and size of every rectangle in the SVG.
"""

import base64
import io
import json
import re
import sys
from pathlib import Path

from PIL import Image


def slug(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").lower()
    return cleaned or "image"


def parse_transform(transform: str) -> tuple[float, float, float, float]:
    """Scale and offset (a, d, e, f) of a scale(...) or diagonal matrix(...) transform."""
    numbers = [float(v) for v in re.findall(r"-?[\d.]+(?:e-?\d+)?", transform)]
    if transform.startswith("scale"):
        sx = numbers[0]
        sy = numbers[1] if len(numbers) > 1 else sx
        return sx, sy, 0.0, 0.0
    a, _, _, d, e, f = numbers
    return a, d, e, f


def main(svg_file: Path, out_dir: Path) -> None:
    svg = svg_file.read_text(encoding="utf-8")
    images = {}
    for m in re.finditer(r'<image id="([^"]*)"[^>]*?xlink:href="data:image/(\w+);base64,([^"]*)"', svg):
        images[m.group(1)] = (m.group(2), m.group(3))
    patterns = {}
    for m in re.finditer(r'<pattern id="([^"]*)"[^>]*>\s*<use xlink:href="#([^"]*)" transform="([^"]*)"', svg):
        patterns[m.group(1)] = (m.group(2), m.group(3))

    out_dir.mkdir(parents=True, exist_ok=True)
    placements = []
    names = set()
    for m in re.finditer(r"<rect ([^>]*fill=\"url\(#(pattern[^)]*)\)\"[^>]*)>", svg):
        attrs = m.group(1)
        layer = re.search(r'id="([^"]*)"', attrs).group(1)
        box = {k: float(re.search(rf' {k}="([^"]*)"', attrs).group(1)) for k in ["x", "y", "width", "height"]}
        image_id, transform = patterns[m.group(2)]
        fmt, data = images[image_id]
        im = Image.open(io.BytesIO(base64.b64decode(data)))
        a, d, e, f = parse_transform(transform)
        crop = (round(-e / a), round(-f / d), round((1 - e) / a), round((1 - f) / d))
        im = im.crop(crop)

        name = slug(layer)
        while name in names:
            name += "_"
        names.add(name)
        ext = "jpg" if fmt == "jpeg" else "png"
        file_name = f"{name}.{ext}"
        im.save(out_dir / file_name)
        placements.append({"file": file_name, "layer": layer, **box, "pixels": list(im.size)})
        print(f"{file_name:60s} {im.size[0]:5d} x {im.size[1]:5d} px, placed {box['width']:.0f} x {box['height']:.0f}")
    (out_dir / "placements.json").write_text(json.dumps(placements, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
