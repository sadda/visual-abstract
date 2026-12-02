# Visual abstracts and posters

Tools for making graphical abstracts (drawn in Python as SVG/PDF) and conference posters (Typst, with optional final edits in Figma). Each abstract or poster lives in its own folder in `projects/`; shared code, templates and fonts live outside it.

## Setup

Install [pixi](https://pixi.sh), then run from the repository root:

```bash
pixi install          # Python 3.12, Pillow, librsvg, Typst, PyMuPDF
pixi task list        # build tasks of the existing projects
```

## Repository layout

| Path | What it is |
|---|---|
| `projects/<name>/` | One abstract or poster: its script or `.typ` file, its figures/photos, and the outputs. |
| `visual_abstract/` | Python drawing tools for abstracts (`svg.py`, `icons.py`, `layout.py`, `thumbnails.py`). |
| `visual_abstract/tools/` | Helper scripts (PDF → SVG for Figma, cut a PDF region, extract images from a Figma export). |
| `resources/templates/` | Poster template: `banner_themed_columns.typ` (Typst). |
| `resources/fonts/` | Shared fonts (Inter). |
| `pixi.toml` | Environment and build tasks. |

## Which route to choose

| You want | Use | Example |
|---|---|---|
| A graphical abstract / schematic figure | Python + `visual_abstract` → SVG → PDF | `projects/turtle_re_id`, `projects/ai_kucharka` |
| A poster | Typst + a template in `resources/templates/` → PDF, optionally → Figma | `projects/ai_match/poster.typ` |

Start by copying the closest example project and editing it.

## 1. Graphical abstract

1. Create `projects/<name>/make_figure.py`:

   ```python
   import sys
   from pathlib import Path

   sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

   from visual_abstract.icons import matrix, photo_img
   from visual_abstract.layout import card, panel
   from visual_abstract.svg import arrow, rect, save, text

   HERE = Path(__file__).parent

   panel(20, 20, 400, 300, heading="Step 1")
   text(40, 80, "Hello", size=20, weight="bold")
   arrow(420, 170, 480, 170)
   save(HERE / "figure.svg", 1000, 400)
   ```

2. Build: `python make_figure.py`, then `rsvg-convert -f pdf -o figure.pdf figure.svg`.
3. Add both steps as tasks to `pixi.toml` with `cwd = "projects/<name>"` (see the `turtle-*` tasks).

What the modules provide:

- `svg.py` – primitives: `text`, `lines`, `rect`, `circle`, `ell`, `path`, `arrow`, `group`/`endgroup` (scaling), `save`.
- `icons.py` – photo cards (`photo_img`), similarity `matrix`, `table`, `gauss`, `camera`, `home_range`, `nn`, `calendar`, `pin`.
- `layout.py` – `panel`, `step_label`, `band_header`, `card`, `link`, `photo_row`.
- `thumbnails.py` – Pillow helpers for photos: `cutout` (masked animal on black background), `crop_box`, `crop_to`.

Text uses Helvetica Neue → Helvetica → Arial; on machines without Helvetica it may be slightly wider or narrower. Keep thumbnail generation in a separate `make_thumbnails.py` and commit the resulting `photos/`.

## 2. Typst poster

Create `projects/<name>/poster.typ` and compile from the repository root, using only the bundled fonts:

```bash
typst compile --root . --font-path resources/fonts --ignore-system-fonts projects/<name>/poster.typ
```

Use `typst watch` with the same arguments for live recompiling. Paths starting with `/` are relative to the repository root, e.g. `#import "/resources/templates/banner_themed_columns.typ"`; other paths are relative to the `.typ` file, e.g. `image("figures/logo.png")`.

**`banner_themed_columns`** – light-blue banner, intro box, columns of sections under yellow theme labels (Inter):

```typst
#import "/resources/templates/banner_themed_columns.typ": highlight, poster, section, theme

#let left-column = [
  #theme[Data]
  #section([Heading], figure: image("figures/a.png"), side: "right")[Text ...]
]

#show: poster.with(
  title: [...],
  authors: (("A. Author", (1,)), "B. Author"),
  affiliations: ([University ...],),
  logo: image("figures/logo.png"),
  intro: [...],
  columns: (left-column, right-column),
  figure-width: 36%,
)
```

`highlight[...]` puts content into a green box. If a column is too long, compilation fails and says by how much.

**Final edits in Figma:** compile with `--input justify=false`, then `python visual_abstract/tools/pdf_to_svg.py poster.pdf poster.svg` and drag the SVG into Figma (text stays editable). See the `poster-svg` task. Changes in Figma do not flow back to Typst.

## Helper scripts (`visual_abstract/tools/`)

| Script | Usage |
|---|---|
| `pdf_to_svg.py` | `python pdf_to_svg.py in.pdf out.svg` – SVG with editable text for Figma. |
| `pdf_region.py` | `python pdf_region.py in.pdf out.pdf x0 y0 x1 y1 [--list-images] [--remove-images XREF,...]` – cut a vector region (pt, from top left). |
| `figma_images.py` | `python figma_images.py export.svg out_dir/` – extract the cropped images from a Figma SVG export. |

## Logos and fonts

Put logos in the project folder next to its figures; prefer SVG/PDF over PNG. Fonts go into `resources/fonts/<family>/` with their licence.

## What to ask authors for

- Title, authors, affiliations, e-mails; the conference name, QR-code link and deadline.
- Section texts in Word/Markdown, in order, marking what may be shortened.
- Figures as SVG/PDF, or PNG/JPG at ≥150 dpi at printed size; tables as CSV/Excel; equations in LaTeX.
- For a new template: the source (Figma SVG export with "Outline text" off), vector logos, fonts, and print requirements (size, bleed, margins).
