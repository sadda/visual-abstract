---
name: visual-abstract
description: Create a graphical abstract, visual abstract, schematic overview figure, README banner or conference poster for the current repository, paper or project. Use when the user asks for a graphical/visual abstract, an overview figure of a method or pipeline, a project banner, or a scientific poster.
---

# Visual abstract

Draw a graphical abstract (Python → SVG → PDF/PNG) or a poster (Typst → PDF, optionally → SVG for Figma) for the user's project, with the toolkit of this plugin.

`PLUGIN` below is the plugin root: the directory two levels above this skill's base directory. It contains `pixi.toml`, `visual_abstract/`, `resources/` and `projects/`. Never write into `PLUGIN`; it is replaced on every plugin update.

## 1. Setup

1. Find pixi: `pixi` if `command -v pixi` succeeds, otherwise `~/.pixi/bin/pixi` if it exists.
2. If neither exists, tell the user that pixi is needed (one binary in `~/.pixi`, no admin rights) and install it:
   - Linux/macOS: `curl -fsSL https://pixi.sh/install.sh | bash`
   - Windows: `powershell -ExecutionPolicy ByPass -c "irm -useb https://pixi.sh/install.ps1 | iex"`

   Then use `~/.pixi/bin/pixi` for the rest of the session. If the user declines, explain how to install it and stop.
3. Run every command through the plugin's environment, from the user's directory:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml <command>
   ```

   The first run creates the environment (about a minute). The environment provides `python` (Pillow, PyMuPDF), `typst` and `rsvg-convert`, puts `PLUGIN` on `PYTHONPATH` (so `import visual_abstract` works) and makes the bundled fonts and a `fonts/` folder of the current directory visible to `rsvg-convert`.

## 2. Understand the subject

Read what the figure is about: the README, the paper or docs, the main entry points of the code, existing figures. Then write the story in 3–5 steps, each a short title and one line, e.g. *Data → Model → Matching → Result*. Prefer the concrete objects of the project (its data, its outputs, real numbers) over generic boxes.

Show the story to the user with the planned format and size, and wait for confirmation or changes before drawing. Ask only what you cannot infer: the purpose (journal graphical abstract, README banner, slide, poster) decides the size.

| Purpose | Route | Default size |
|---|---|---|
| Graphical abstract, overview figure | Python | 1400 × 900 px, landscape |
| README / GitHub banner | Python | 1500 × 400 px |
| Poster | Typst | A0 portrait |

## 3a. Graphical abstract (Python)

1. Read the closest example and copy its structure:
   - `PLUGIN/projects/turtle_re_id/make_visual_abstract.py` (+ `turtle_icons.py`) – pipeline with photos, steps and a result row.
   - `PLUGIN/projects/ai_kucharka/make_banner.py` – wide banner with a title block and four step cards.
2. Read `reference.md` next to this file for the API of `visual_abstract` (`svg`, `layout`, `icons`, `thumbnails`).
3. Write `graphical_abstract/make_figure.py` in the user's repository. Import with `from visual_abstract.svg import ...`; do **not** copy the `sys.path.insert(... parents[2])` line of the examples. Write outputs next to the script (`HERE = Path(__file__).parent`). Put project-specific icons into a separate module in the same folder.
4. Photos and screenshots of the project: prepare them in `graphical_abstract/make_thumbnails.py` with `visual_abstract.thumbnails`, write them to `graphical_abstract/photos/` and embed them with `icons.photo_img`.
5. Build:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml python graphical_abstract/make_figure.py
   <pixi> run --manifest-path PLUGIN/pixi.toml rsvg-convert -f pdf -o graphical_abstract/figure.pdf graphical_abstract/figure.svg
   <pixi> run --manifest-path PLUGIN/pixi.toml rsvg-convert -f png -z 2 -o graphical_abstract/figure.png graphical_abstract/figure.svg
   ```

## 3b. Poster (Typst)

1. Copy `PLUGIN/resources/templates/banner_themed_columns.typ` into `poster/` of the user's repository (Typst cannot read files outside its `--root`) and import it as `#import "banner_themed_columns.typ": highlight, poster, section, theme`.
2. Read `PLUGIN/projects/ai_match/poster.typ` as the example and the poster section of `reference.md`.
3. Write `poster/poster.typ`; figures go into `poster/figures/`. Ask for logos, authors and affiliations rather than inventing them.
4. Build from the user's repository root:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml typst compile --root . --font-path PLUGIN/resources/fonts --font-path fonts --ignore-system-fonts poster/poster.typ poster/poster.pdf
   ```

   A column that is too long fails the compilation with the overflow; shorten text or reduce `figure-width`.
5. Preview: `<pixi> run --manifest-path PLUGIN/pixi.toml typst compile ... --format png --ppi 40 poster/poster.typ poster/preview.png` (same arguments).
6. Only if the user wants to finish by hand in Figma: compile with `--input justify=false` into a temporary PDF, then `python PLUGIN/visual_abstract/tools/pdf_to_svg.py poster/poster_figma.pdf poster/poster.svg` and delete the temporary PDF.

## 4. Check and iterate

Always look at the PNG (read the image file) before showing the result. Check and fix:

- text running out of its box or off the canvas, overlapping elements, arrows that do not touch what they connect;
- uneven spacing and misaligned rows or columns;
- text too small to read at the intended size (below ~14 px at 1400 px width, below ~28 pt on an A0 poster);
- too much text: a graphical abstract is read in seconds, so keep labels to a few words.

Repeat build → look → fix until nothing is left, at most about five rounds, then show the PNG to the user and ask for changes.

## 5. Hand over

List the files written (script, SVG, PDF, PNG; or `.typ` and PDF) and the command to rebuild. Mention that text and layout are changed in the script, and that a poster can be exported to Figma for final edits.

## Fonts

Abstracts use Helvetica Neue → Helvetica → Arial by default (`svg.FONT`); for exact rendering on every machine set `svg.FONT = "Inter, Helvetica Neue, Helvetica, Arial, sans-serif"` (Inter is bundled), as the banner example does. Posters use Inter. If the user wants another font, put its files into `fonts/` in the user's repository root and refer to it by its family name.
