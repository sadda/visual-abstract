---
name: abstract
description: Create a graphical abstract, visual abstract or schematic overview figure for the current repository, paper or project, drawn in Python as SVG/PDF/PNG. Use when the user asks for a graphical/visual abstract, an overview figure of a method or pipeline, or a figure for a paper or slide. For a wide README banner use the banner skill, for a conference poster the poster skill.
---

# Graphical abstract

Draw a graphical abstract (Python → SVG → PDF/PNG) for the user's project with the toolkit of this plugin.

`PLUGIN` below is the plugin root: the directory two levels above this skill's base directory. It contains `pixi.toml`, `visual_abstract/`, `resources/` and `projects/`. Never write into `PLUGIN`; it is replaced on every plugin update.

## 1. Setup

1. Find pixi: `pixi` if `command -v pixi` succeeds, otherwise `~/.pixi/bin/pixi` if it exists.
2. If neither exists, do not install it yourself and do not read the project. Reply with exactly this message, with only the command for the user's system (Linux/macOS or Windows), and nothing before or after it:

   > This needs [pixi](https://pixi.sh) (no admin rights). Install it, open a new terminal and run `/visual-abstract:abstract` again:
   >
   > `curl -fsSL https://pixi.sh/install.sh | sh` (Linux/macOS)
   > `powershell -ExecutionPolicy ByPass -c "irm -useb https://pixi.sh/install.ps1 | iex"` (Windows)

   Then stop.
3. Run every command through the plugin's environment, from the user's directory:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml <command>
   ```

   The first run creates the environment (about a minute). The environment provides `python` (Pillow, PyMuPDF) and `rsvg-convert`, puts `PLUGIN` on `PYTHONPATH` (so `import visual_abstract` works) and makes the bundled fonts and a `fonts/` folder of the current directory visible to `rsvg-convert`.

## 2. Understand the subject

Read what the figure is about: the README, the paper or docs, the main entry points of the code, existing figures. Then write the story in 3–5 steps, each a short title and one line, e.g. *Data → Model → Matching → Result*. Prefer the concrete objects of the project (its data, its outputs, real numbers) over generic boxes.

Do not ask questions before the first draft. Use what the user said (size, focus, style) and defaults for the rest (1400 × 900 px, landscape), state the story and the size in one or two lines, and go on drawing right away. Changes come after the user has seen the figure.

## 3. Draw

1. Read the example and copy its structure: `PLUGIN/projects/turtle_re_id/make_visual_abstract.py` (+ `turtle_icons.py`) – pipeline with photos, steps and a result row.
2. Read `reference.md` next to this file for the API of `visual_abstract` (`svg`, `layout`, `icons`, `thumbnails`).
3. Write `graphical_abstract/make_figure.py` in the user's repository. Import with `from visual_abstract.svg import ...`; do **not** copy the `sys.path.insert(... parents[2])` line of the example. Write outputs next to the script (`HERE = Path(__file__).parent`). Put project-specific icons into a separate module in the same folder.
4. Photos and screenshots of the project: prepare them in `graphical_abstract/make_thumbnails.py` with `visual_abstract.thumbnails`, write them to `graphical_abstract/photos/` and embed them with `icons.photo_img`.
5. Build:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml python graphical_abstract/make_figure.py
   <pixi> run --manifest-path PLUGIN/pixi.toml rsvg-convert -f pdf -o graphical_abstract/figure.pdf graphical_abstract/figure.svg
   <pixi> run --manifest-path PLUGIN/pixi.toml rsvg-convert -f png -z 2 -o graphical_abstract/figure.png graphical_abstract/figure.svg
   ```

## 4. Check and iterate

Always look at the PNG (read the image file) before showing the result. Check and fix:

- text running out of its box or off the canvas, overlapping elements, arrows that do not touch what they connect;
- uneven spacing and misaligned rows or columns;
- text too small to read at the intended size (below ~14 px at 1400 px width);
- too much text: a graphical abstract is read in seconds, so keep labels to a few words.

Repeat build → look → fix until nothing is left, at most about five rounds, then show the PNG to the user and ask for changes.

## 5. Hand over

List the files written (script, SVG, PDF, PNG) and the command to rebuild. Mention that text and layout are changed in the script.

## Fonts

Abstracts use Helvetica Neue → Helvetica → Arial by default (`svg.FONT`); for exact rendering on every machine set `svg.FONT = "Inter, Helvetica Neue, Helvetica, Arial, sans-serif"` (Inter is bundled). If the user wants another font, put its files into `fonts/` in the user's repository root and refer to it by its family name.
