# visual_abstract reference

Coordinates are SVG pixels from the top left; `y` of text is its baseline. All modules draw into one module-level buffer; `svg.save(file, w, h)` writes it (`svg.reset()` clears it).

## `visual_abstract.svg` – primitives

| Function | Draws |
|---|---|
| `text(x, y, s, size=15, weight="normal", fill=DARK, anchor="start", style="normal", rotate=None)` | One line of text; `anchor` is `start`, `middle` or `end`. |
| `lines(x, y, rows, size=15, lh=20, **kw)` | Several lines, `lh` apart; `kw` as for `text`. |
| `rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, dash=None, opacity=1)` | Rectangle, `rx` rounds the corners. |
| `circle(cx, cy, r, fill, stroke, sw, dash, opacity)` | Circle. |
| `ell(ex, ey, rx, ry, color=GREY, sw=1.4)` | Ellipse outline. |
| `path(d, stroke=DARK, sw=2, fill="none", dash=None, opacity=1, cap="round")` | Any SVG path. |
| `arrow(x1, y1, x2, y2, color=GREY, sw=2.5, size=11, dash=None)` | Straight arrow, head at `(x2, y2)`. |
| `head(x, y, ang, color, size=10)` | Arrowhead only (for curved paths), `ang` in radians. |
| `group(tx, ty, s, cx=0, cy=0)` … `endgroup()` | Everything between is scaled by `s` about `(cx, cy)` and moved by `(tx, ty)`. |
| `add(svg_string)` | Raw SVG element. |

Colours: `DARK` (text), `GREY` (secondary text, arrows), `LIGHTGREY` (rules). Font family: `svg.FONT` (assign before drawing).

Text is not wrapped and not measured: break lines yourself with `lines()`. A rough width is `0.55 × size` per character for regular text and `0.6 × size` for bold; check in the rendered PNG.

## `visual_abstract.layout` – blocks

| Function | Draws |
|---|---|
| `panel(x, y, w, h, heading=None, heading_size=19)` | Light grey rounded panel with an optional grey heading. |
| `step_label(cx, y, title, sub, fill=GREY)` | Bold title lines centred at `cx`, then grey sub-lines. |
| `band_header(x, y, w, h, label, title, color)` | Coloured band with a white label and title (section header). |
| `card(x, y, w, h, label, title, desc, color, bg, draw_icon, icon_y, desc_y, ...)` | Card: coloured label, bold title lines, an icon drawn by `draw_icon(color)` at the origin (scaled by `icon_scale`, centred in `icon_w`), description lines. |
| `link(x, y0, y1, label, color)` | Vertical arrow with a bold label to its right. |
| `photo_row(x, y, w, items, heading=None, ...)` | Panel with a row of 4:3 photos; `items` are `(file, name, caption)`. Returns the panel height. |

## `visual_abstract.icons` – icons

| Function | Draws |
|---|---|
| `photo_img(x, y, s, color, file, rot=0, h=None)` | Photo card with an embedded JPEG, `s` wide, `h` tall (default 4:3), coloured frame. |
| `photo(x, y, s, color, seed)` | Placeholder photo card with a spot pattern. |
| `matrix(x, y, s, groups=(3, 3, 3), seed=1, bars=True, conf=((1, 4),), colors=IND, shades=NAVYS)` | Similarity matrix with block structure. |
| `table(x, y, w, h, rows=5, cols=6, seed=3, color=DARK, bg="white")` | Schematic data table. |
| `gauss(x0, x1, ybase, height, mu, sd, color, fill_op=0.25, sw=2)` | Normal distribution curve. |
| `nn(x, y, w, h, color, layers=(3, 4, 2))` | Neural network diagram. |
| `camera(cx, cy, s=24)`, `calendar(x, y, s)`, `pin(cx, cy, s)` | Small symbols. |
| `home_range(cx, cy, r, color, seed)` | Irregular area with a fill. |

Palettes: `IND` (four distinct accent colours), `NAVYS` (five shades from light to dark navy), `RUST`, `CARD` (photo-card fill).

## `visual_abstract.thumbnails` – photos (Pillow)

| Function | Does |
|---|---|
| `cutout(file, size=(400, 300), bg=CARD, pad=1.06)` | Masked object on a black background → object on `bg`, cropped and padded to the aspect of `size`. |
| `crop_box(im, box, size, pad=1.1)` | Crop around a bounding box `(x0, y0, x1, y1)` to the aspect of `size` and resize. |
| `crop_to(im, size, anchor=(0.5, 0.5))` | Centre-crop (or crop at `anchor`) to the aspect of `size` and resize. |

Save thumbnails as JPEG (quality ~88) at about twice their displayed size.

## Poster template `banner_themed_columns.typ`

Light-blue banner with title, authors and an optional logo; an introduction box; columns of sections grouped under yellow theme labels. Inter, sized relative to the page width, so any page size keeps the look.

```typst
#import "banner_themed_columns.typ": highlight, poster, section, theme

#let left-column = [
  #theme[Data]
  #section([Heading], figure: image("figures/a.png"), side: "right")[Text ...]
  #highlight[Key result in a green box.]
]

#show: poster.with(
  title: [...],
  authors: (("A. Author", (1,)), "B. Author"),
  affiliations: ([University ...],),
  logo: image("figures/logo.png"),
  intro: [...],
  columns: (left-column, right-column),
  figure-width: 36%,
  // width: 2384pt, height: 3371pt  (A0 portrait, the default)
)
```

Gaps in a column are stretched so that every column ends at the bottom of the page; a column that is too long fails the compilation and reports the overflow.

## Tools (`PLUGIN/visual_abstract/tools/`)

| Script | Use |
|---|---|
| `pdf_to_svg.py in.pdf out.svg [--keep-glyph-positions]` | SVG with editable text, for final edits in Figma. |
| `pdf_region.py in.pdf out.pdf x0 y0 x1 y1 [--list-images] [--remove-images XREF,...]` | Cut a vector region (pt, from the top left) out of a PDF page. |
| `figma_images.py export.svg out_dir/` | Extract the cropped images from a Figma SVG export. |

## What to ask the user for (posters)

Title, authors, affiliations, e-mails, logos; the conference, page size and deadline; section texts in order; figures as SVG/PDF or PNG/JPG at ≥150 dpi at printed size.
