import unittest
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import resvg_py
from PIL import Image

from visual_abstract import svg


class TestSavePng(unittest.TestCase):
    def test_default_text_renders_without_system_fonts(self):
        render = partial(resvg_py.svg_to_bytes, skip_system_fonts=True)
        with TemporaryDirectory() as tmp, patch.object(svg, "out", []), patch.object(resvg_py, "svg_to_bytes", render):
            file = Path(tmp) / "label.png"
            svg.text(5, 20, "Detection")
            svg.save_png(file, 100, 30)
            with Image.open(file) as image:
                self.assertNotEqual(image.convert("L").getextrema(), (255, 255))
