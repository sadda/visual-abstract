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
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image


def slug(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_").lower()
    return cleaned or "image"


def parse_transform(transform: str) -> tuple[float, float, float, float]:
    """Scale and offset (a, d, e, f) of a scale(...) or diagonal matrix(...) transform."""
    transform = transform.strip()
    numbers = [float(v) for v in re.findall(r"-?[\d.]+(?:[eE][+-]?\d+)?", transform)]
    if transform.startswith("scale"):
        sx = numbers[0]
        sy = numbers[1] if len(numbers) > 1 else sx
        return sx, sy, 0.0, 0.0
    a, _, _, d, e, f = numbers
    return a, d, e, f


def href(element: ET.Element) -> str:
    return element.get("href", element.get("{http://www.w3.org/1999/xlink}href", ""))


def main(svg_file: Path, out_dir: Path) -> None:
    svg = ET.parse(svg_file)
    images = {}
    for image in svg.findall(".//{*}image[@id]"):
        match = re.fullmatch(r"data:image/(\w+);base64,(.*)", href(image), re.DOTALL)
        if match:
            images[image.attrib["id"]] = match.groups()
    patterns = {}
    for pattern in svg.findall(".//{*}pattern[@id]"):
        use = pattern.find("{*}use[@transform]")
        if use is None or not href(use).startswith("#"):
            continue
        image_id = href(use)[1:]
        if image_id in images:
            patterns[f"url(#{pattern.attrib['id']})"] = (image_id, use.attrib["transform"])

    out_dir.mkdir(parents=True, exist_ok=True)
    placements = []
    names = set()
    for rect in svg.findall(".//{*}rect"):
        fill = rect.get("fill", "")
        if fill not in patterns:
            continue
        layer = rect.get("id", "")
        box = {k: float(rect.get(k, "0")) for k in ["x", "y", "width", "height"]}
        image_id, transform = patterns[fill]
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
