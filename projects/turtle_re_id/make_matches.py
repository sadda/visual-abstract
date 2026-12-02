"""Keypoint matches for step 3 of the turtle re-identification visual abstract. Writes photos/matches.json.

Matches the two heads of the verification step (query encounter 2021-06-27/1 and database turtle t441) as
`visualise_matches` does in examples/introduction.ipynb of turtle_re_id: ALIKED keypoints on 512 x 512 head
crops, matched by LightGlue with threshold 0.5. Keeps the strongest N_SHOW matches, in fractions of the
verify_*.jpg thumbnails written by make_thumbnails.py. Among the matches with score at least
MIN_SCORE, the strongest ones are kept that lie at least MIN_DIST apart in the query, so the shown matches spread over the head.

Needs the `animal_re_id` package of turtle_re_id with its models (not in the pixi environment). The example data
are read from TURTLE_DATA, else from ../../../turtle_re_id/examples/data_identification. Nothing is cached.
"""

import json
import os
import sys
import warnings
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from animal_re_id.datasets import TurtlesFromMetadata
from animal_re_id.models import get_pipeline_aliked
from animal_re_id.models.utils import extract_features
from make_thumbnails import PART_SIZE, PARTS
from visual_abstract.thumbnails import box_frame
from wildlife_tools.similarity import CollectAll, MatchLightGlue

HERE = Path(__file__).parent
D = Path(os.environ.get("TURTLE_DATA") or HERE / "../../../turtle_re_id/examples/data_identification")
N_SHOW = 12
MIN_SCORE = 0.8
MIN_DIST = 0.07  # in fractions of the thumbnail
IMG_SIZE = 512  # crop size of the ALIKED pipeline

warnings.filterwarnings("ignore")


def head_dataset(part: str):
    dataset = TurtlesFromMetadata(str(D / part), dataset_kwargs={"img_load": "bbox"})
    return dataset.for_matching_part("heads").wildlife_dataset


def head_row(dataset, photo: str):
    metadata = dataset.metadata
    rows = metadata[metadata["path"] == photo.split("/", 1)[1]]
    assert len(rows) == 1, photo
    return rows.iloc[0]


def to_thumbnail(kpt: list[float], bbox: list[float], photo: str) -> list[float]:
    """Keypoint in the 512 x 512 bbox crop -> fractions of the thumbnail made by make_thumbnails.py."""
    x = bbox[0] + kpt[0] / IMG_SIZE * bbox[2]
    y = bbox[1] + kpt[1] / IMG_SIZE * bbox[3]
    with Image.open(D / photo) as im:
        im_size = im.size
    fx, fy, fw, fh = box_frame(im_size, tuple(bbox), PART_SIZE[0] / PART_SIZE[1], pad=1.1)
    return [(x - fx) / fw, (y - fy) / fh]


if __name__ == "__main__":
    photo_q = PARTS["verify_query"][0]
    photo_d = PARTS["verify_database"][0]
    query = head_dataset("query")
    database = head_dataset("database")
    row_q = head_row(query, photo_q)
    row_d = head_row(database, photo_d)

    aliked = get_pipeline_aliked(device="cpu", cache_prefix=None)
    _, features_q = extract_features(query, aliked, row_q["image_id"])
    _, features_d = extract_features(database, aliked, row_d["image_id"])
    matcher = MatchLightGlue(features="aliked", collector=CollectAll(), init_threshold=0.5)
    result = matcher(features_q, features_d)[0]

    order = sorted(range(len(result["scores"])), key=lambda k: -float(result["scores"][k]))
    matches = []
    for k in order:
        score = float(result["scores"][k])
        if score < MIN_SCORE or len(matches) == N_SHOW:
            break
        query_point = to_thumbnail([float(v) for v in result["kpts0"][k]], list(row_q["bbox"]), photo_q)
        database_point = to_thumbnail([float(v) for v in result["kpts1"][k]], list(row_d["bbox"]), photo_d)
        dists = [((query_point[0] - m["query"][0]) ** 2 + (query_point[1] - m["query"][1]) ** 2) ** 0.5 for m in matches]
        if min(dists, default=1) >= MIN_DIST:
            matches.append({"query": query_point, "database": database_point, "score": score})
    out = {"n_matches": len(order), "matches": matches}
    (HERE / "photos" / "matches.json").write_text(json.dumps(out, indent=1))
    print("wrote", HERE / "photos" / "matches.json", f"({len(matches)} of {len(order)} matches)")
