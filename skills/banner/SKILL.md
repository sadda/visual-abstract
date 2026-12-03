---
name: banner
description: Create a wide README / GitHub banner for the current repository or project, drawn in Python as SVG/PNG, with a title block and a few step cards. Use when the user asks for a README banner, a GitHub header image or a wide project overview strip. For a graphical abstract use the abstract skill, for a conference poster the poster skill.
---

# README banner

Draw a wide banner (Python → SVG → PNG) for the user's project with the toolkit of this plugin.

`PLUGIN` below is the plugin root: the directory two levels above this skill's base directory. It contains `pixi.toml`, `visual_abstract/`, `resources/`, `skills/` and `projects/`. Never write into `PLUGIN`; it is replaced on every plugin update.

## 1. Setup

1. Find pixi: `pixi` if `command -v pixi` succeeds, otherwise `~/.pixi/bin/pixi` if it exists.
2. If neither exists, do not install it yourself and do not read the project. Reply with exactly this message, with only the command for the user's system (Linux/macOS or Windows), and nothing before or after it:

   > This needs [pixi](https://pixi.sh) (no admin rights). Install it, open a new terminal and run `/visual-abstract:banner` again:
   >
   > `curl -fsSL https://pixi.sh/install.sh | sh` (Linux/macOS)
   > `powershell -ExecutionPolicy ByPass -c "irm -useb https://pixi.sh/install.ps1 | iex"` (Windows)

   Then stop.
3. Run every command through the plugin's environment, from the user's directory:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml <command>
   ```

   The first run creates the environment (about a minute). The environment provides `python` (Pillow) and `rsvg-convert`, puts `PLUGIN` on `PYTHONPATH` (so `import visual_abstract` works) and makes the bundled fonts and a `fonts/` folder of the current directory visible to `rsvg-convert`.

## 2. Understand the subject

Read the README, the docs and the main entry points of the code. Then write the banner content: the project name, a one-line tagline, and 3–4 cards, each a label, a short title and one line, e.g. *Install → Load data → Train → Share*. Prefer the concrete objects of the project over generic boxes.

Do not ask questions before the first draft. Use what the user said and defaults for the rest (1500 × 400 px), state the content and the size in one or two lines, and go on drawing right away. Changes come after the user has seen the banner.

## 3. Draw

1. Read the example and copy its structure: `PLUGIN/projects/ai_kucharka/make_banner.py` – title block on the left and four step cards.
2. Read `PLUGIN/skills/abstract/reference.md` for the API of `visual_abstract` (`svg`, `layout`, `icons`, `thumbnails`).
3. Write `banner/make_banner.py` in the user's repository. Import with `from visual_abstract.svg import ...`; do **not** copy the `sys.path.insert(... parents[2])` line of the example. Write outputs next to the script (`HERE = Path(__file__).parent`). Put project-specific icons into a separate module in the same folder.
4. Build:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml python banner/make_banner.py
   <pixi> run --manifest-path PLUGIN/pixi.toml rsvg-convert -f png -z 2 -o banner/banner.png banner/banner.svg
   ```

## 4. Check and iterate

Always look at the PNG (read the image file) before showing the result. Check and fix:

- text running out of its card or off the canvas, overlapping elements;
- uneven spacing and misaligned cards;
- text too small to read when GitHub shrinks the banner to the page width (below ~16 px at 1500 px width);
- too much text: a banner is read in seconds, so keep each card to a few words.

Repeat build → look → fix until nothing is left, at most about five rounds, then show the PNG to the user and ask for changes.

## 5. Hand over

List the files written (script, SVG, PNG) and the command to rebuild, and give the Markdown line to put the banner at the top of the README, e.g. `![<project>](banner/banner.png)`.

## Fonts

Set `svg.FONT = "Inter, Helvetica Neue, Helvetica, Arial, sans-serif"` (Inter is bundled) for the same rendering on every machine, as the example does. If the user wants another font, put its files into `fonts/` in the user's repository root and refer to it by its family name.
