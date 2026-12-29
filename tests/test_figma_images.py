import base64
import io
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from visual_abstract.tools.figma_images import main


class TestFigmaImages(unittest.TestCase):
    def test_crops_at_the_origin_and_repeated_placements(self):
        image = Image.new("RGB", (4, 2))
        image.putpixel((1, 0), (255, 0, 0))
        buf = io.BytesIO()
        image.save(buf, format="PNG")
        data = base64.b64encode(buf.getvalue()).decode()
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
          <rect width="2" height="2" id="A &amp; B" fill="url(#pattern1)"/>
          <rect id="A B" x="2" y="0" width="2" height="2" fill="url(#pattern2)"/>
          <rect width="4" height="2" fill="url(#gradient)"/>
          <defs>
            <linearGradient id="gradient"><stop stop-color="blue"/></linearGradient>
            <pattern patternContentUnits="objectBoundingBox" width="1" height="1" id="pattern1"><use transform="matrix(5E-1 0 0 .5 -.5 0)" href="#photo"/></pattern>
            <pattern patternContentUnits="objectBoundingBox" width="1" height="1" id="pattern2"><use xlink:href="#photo" transform="scale(.5)"/></pattern>
            <image width="4" height="2" id="photo" xlink:href="data:image/png;base64,{data}"/>
          </defs>
        </svg>"""
        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "export.svg"
            out = Path(tmp) / "images"
            file.write_text(svg, encoding="utf-8")
            main(file, out)
            placements = json.loads((out / "placements.json").read_text())
            self.assertEqual([p["file"] for p in placements], ["a_b.png", "a_b_.png"])
            self.assertEqual(
                placements[0],
                {"file": "a_b.png", "layer": "A & B", "x": 0, "y": 0, "width": 2, "height": 2, "pixels": [2, 2]},
            )
            for name, x in [("a_b.png", 0), ("a_b_.png", 1)]:
                with Image.open(out / name) as crop:
                    self.assertEqual(crop.size, (2, 2))
                    self.assertEqual(crop.getpixel((x, 0)), (255, 0, 0))
