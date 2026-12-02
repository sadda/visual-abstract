# Visual abstract of the turtle re-identification pipeline

This folder builds the visual abstract (`visual_abstract.svg`, `.pdf` and `.png`): the workflow of the [`turtle_re_id`](https://github.com/sadda/turtle_re_id) package (multi-body-part re-identification of sea turtles), following its `examples/introduction.ipynb`. It uses the general tools in [`visual_abstract/`](../../visual_abstract).

The figure uses the example data of the notebook: six query encounters and four known turtles from SeaTurtleID2022. The detections come from the `segmentation.csv` files written by the notebook. The identities in the result row are the ones the notebook assigns at the end: four known turtles and two new ones.

## Build

```bash
pixi run turtle-thumbnails   # optional: photos/ is already included
pixi run turtle-figure       # visual_abstract.svg and visual_abstract.pdf
pixi run rsvg-convert -f png -o visual_abstract.png visual_abstract.svg
```

Without pixi, run from this folder:

```bash
python make_thumbnails.py
python make_visual_abstract.py
rsvg-convert -f pdf -o visual_abstract.pdf visual_abstract.svg
rsvg-convert -f png -o visual_abstract.png visual_abstract.svg
```

## Contents

| Path | What it is |
|---|---|
| `make_visual_abstract.py` | Lays out the figure and writes it as SVG. All the figure text is in `ENCOUNTERS`, `STEPS` and `NOTES`. |
| `turtle_icons.py` | The icons of the four pipeline steps. |
| `make_thumbnails.py` | Makes the thumbnails in `photos/` from the example data of `turtle_re_id`. It reads them from `TURTLE_DATA`, else from `../../../turtle_re_id/examples/data_identification`. |
| `make_matches.py` | Matches the two heads of step 3 and writes the shown matches to `photos/matches.json`. It needs the `animal_re_id` package of `turtle_re_id`, which is not in the pixi environment. |
| `photos/` | Thumbnails of the encounters and known turtles, the detection photo with its body-part boxes (`boxes.json`), the body-part crops, and the keypoint matches of step 3 (`matches.json`). |
| `visual_abstract.png` | Preview of the figure. The SVG and PDF are not committed; build them as above. |

## Notes

- **Illustrative and computed parts.** The bar lengths in step 2 are drawn for illustration, not computed scores. The keypoint lines in step 3 are real: `make_matches.py` matches the two heads with ALIKED and LightGlue, as `visualise_matches` does in the introduction notebook, and keeps 12 of the 50 matches (score at least 0.8, spread over the head).
- **Photo rights.** The photos come from SeaTurtleID2022. Check its licence before publishing the figure.
