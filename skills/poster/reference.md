# Poster reference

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
| `pdf_region.py in.pdf out.pdf x0 y0 x1 y1 [--list-images] [--remove-images XREF,...]` | Cut a vector region (pt, from the top left) out of a PDF page, e.g. a figure from a paper. |
| `figma_images.py export.svg out_dir/` | Extract the cropped images from a Figma SVG export. |

## What to ask the user for

Title, authors, affiliations, e-mails, logos; the conference, page size and deadline; section texts in order; figures as SVG/PDF or PNG/JPG at ≥150 dpi at printed size.
