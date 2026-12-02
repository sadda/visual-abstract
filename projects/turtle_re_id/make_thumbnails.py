"""Thumbnails for the turtle re-identification visual abstract, from the example data of the
`turtle_re_id` repository (a subset of SeaTurtleID2022). Writes photos/*.jpg and photos/boxes.json next to this script.

The example data are read from the folder in the TURTLE_DATA environment variable, else from
`../../../turtle_re_id/examples/data_identification` (the repositories side by side). The detections are the
`segmentation.csv` files written by the introduction notebook of `turtle_re_id`.
"""

import csv
import json
import os
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from visual_abstract.thumbnails import box_frame, crop_box

HERE = Path(__file__).parent
D = Path(os.environ.get("TURTLE_DATA") or HERE / "../../../turtle_re_id/examples/data_identification")
OUT = HERE / "photos"

ENCOUNTERS = {  # query encounter: photo
    "2016-09-11/1": "query/2016-09-11/1/BKSZniWdEy.JPG",
    "2018-06-22/1": "query/2018-06-22/1/FDtYdNhYIi.JPG",
    "2019-09-01/1": "query/2019-09-01/1/gSrnbelCRg.JPG",
    "2019-09-02/1": "query/2019-09-02/1/nRYVdYfqBM.JPG",
    "2021-06-22/1": "query/2021-06-22/1/kURonwyWUl.jpeg",
    "2021-06-27/1": "query/2021-06-27/1/eyoBZoWteN.jpeg",
}
KNOWN = {  # database identity: photo
    "t023": "database/t023/bFDAvrYiWl.JPG",
    "t217": "database/t217/MdsiRbEZQc.JPG",
    "t243": "database/t243/rVXIYAxMmu.jpeg",
    "t441": "database/t441/AWmdGjCEnN.JPG",
}
DETECTION = "query/2021-06-27/1/eyoBZoWteN.jpeg"
PARTS = {  # thumbnail: (photo, detector label); query encounter 2021-06-27/1 and database turtle t441
    "part_head": ("query/2021-06-27/1/eyoBZoWteN.jpeg", "head"),
    "part_front": ("query/2021-06-27/1/eyoBZoWteN.jpeg", "flipper_fl"),
    "part_hind": ("query/2021-06-27/1/eyoBZoWteN.jpeg", "flipper_hl"),
    "verify_query": ("query/2021-06-27/1/eyoBZoWteN.jpeg", "head"),
    "verify_database": ("database/t441/AWmdGjCEnN.JPG", "head"),
}
PHOTO_SIZE = (400, 300)
DETECTION_SIZE = (480, 320)
PART_SIZE = (240, 240)
GROUPS = {"head": "head", "flipper_fl": "front", "flipper_fr": "front", "flipper_hl": "hind", "flipper_hr": "hind"}


def detections() -> dict[str, list[tuple[str, tuple[float, float, float, float]]]]:
    """Detector boxes per photo path (relative to D), as (label, (x, y, w, h))."""
    boxes = {}
    for part in ["query", "database"]:
        with open(D / part / "metadata.csv") as f:
            paths = {r["image_id"]: f"{part}/{r['path']}" for r in csv.DictReader(f)}
        csv.field_size_limit(sys.maxsize)
        with open(D / part / "segmentation.csv") as f:
            for r in csv.DictReader(f):
                box = (float(r["bbox_x"]), float(r["bbox_y"]), float(r["bbox_w"]), float(r["bbox_h"]))
                boxes.setdefault(paths[r["image_id"]], []).append((r["label"], box))
    return boxes


def find_box(boxes: dict, photo: str, label: str) -> tuple[float, float, float, float]:
    return next(box for lab, box in boxes[photo] if lab == label)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    boxes = detections()
    for name, photo in list(ENCOUNTERS.items()) + list(KNOWN.items()):
        im = Image.open(D / photo).convert("RGB")
        file_name = "photo_" + name.replace("/", "_") + ".jpg"
        crop_box(im, find_box(boxes, photo, "turtle"), PHOTO_SIZE, pad=1.05).save(OUT / file_name, quality=88)
        print("wrote", OUT / file_name)
    for name, (photo, label) in PARTS.items():
        im = Image.open(D / photo).convert("RGB")
        crop_box(im, find_box(boxes, photo, label), PART_SIZE, pad=1.1).save(OUT / f"{name}.jpg", quality=88)
        print("wrote", OUT / f"{name}.jpg")

    # detection photo and its body-part boxes in fractions of the thumbnail
    im = Image.open(D / DETECTION).convert("RGB")
    aspect = DETECTION_SIZE[0] / DETECTION_SIZE[1]
    fx, fy, fw, fh = box_frame(im.size, find_box(boxes, DETECTION, "turtle"), aspect, pad=1.02)
    crop_box(im, find_box(boxes, DETECTION, "turtle"), DETECTION_SIZE, pad=1.02).save(OUT / "detection.jpg", quality=88)
    parts = []
    for label, (x, y, w, h) in boxes[DETECTION]:
        if label in GROUPS:
            parts.append({"part": GROUPS[label], "x": (x - fx) / fw, "y": (y - fy) / fh, "w": w / fw, "h": h / fh})
    (OUT / "boxes.json").write_text(json.dumps(parts, indent=1))
    print("wrote", OUT / "detection.jpg", OUT / "boxes.json")
