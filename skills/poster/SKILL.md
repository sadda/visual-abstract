---
name: poster
description: Create a scientific conference poster (A0 by default) for the current repository, paper or project in Typst, as PDF, optionally exported to SVG for final edits in Figma. Use when the user asks for a poster, a conference poster or a scientific poster. For a graphical abstract use the abstract skill, for a README banner the banner skill.
---

# Conference poster

Lay out a poster (Typst → PDF, optionally → SVG for Figma) for the user's project with the template of this plugin.

`PLUGIN` below is the plugin root: the directory two levels above this skill's base directory. It contains `pixi.toml`, `visual_abstract/`, `resources/` and `projects/`. Never write into `PLUGIN`; it is replaced on every plugin update.

## 1. Setup

1. Find pixi: `pixi` if `command -v pixi` succeeds, otherwise `~/.pixi/bin/pixi` if it exists.
2. If neither exists, do not install it yourself and do not read the project. Reply with exactly this message, with only the command for the user's system (Linux/macOS or Windows), and nothing before or after it:

   > This needs [pixi](https://pixi.sh) (no admin rights). Install it, open a new terminal and run `/visual-abstract:poster` again:
   >
   > `curl -fsSL https://pixi.sh/install.sh | sh` (Linux/macOS)
   > `powershell -ExecutionPolicy ByPass -c "irm -useb https://pixi.sh/install.ps1 | iex"` (Windows)

   Then stop.
3. Run every command through the plugin's environment, from the user's directory:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml <command>
   ```

   The first run creates the environment (about a minute). The environment provides `typst` and `python` (PyMuPDF, for the Figma export).

## 2. Understand the subject

Read the paper, the README and existing figures. Then write the poster outline: title, a two- or three-sentence introduction, and the sections per column grouped under theme labels, each with its figure and a key result.

Do not ask questions before the first draft. Use what the user said and defaults for the rest (A0 portrait), state the outline in a few lines, and go on writing right away. Take authors, affiliations and logos from the paper or the repository; where they are missing, put visible placeholders such as `[Author]` and `[Affiliation]` rather than inventing them. After the first draft, list the placeholders and what else from `reference.md` (next to this file) would improve the poster.

## 3. Write

1. Copy `PLUGIN/resources/templates/banner_themed_columns.typ` into `poster/` of the user's repository (Typst cannot read files outside its `--root`) and import it as `#import "banner_themed_columns.typ": highlight, poster, section, theme`.
2. Read `PLUGIN/projects/ai_match/poster.typ` as the example and `reference.md` next to this file for the template's parameters.
3. Write `poster/poster.typ`; figures go into `poster/figures/`.
4. Build from the user's repository root:

   ```bash
   <pixi> run --manifest-path PLUGIN/pixi.toml typst compile --root . --font-path PLUGIN/visual_abstract/fonts --font-path fonts --ignore-system-fonts poster/poster.typ poster/poster.pdf
   ```

   A column that is too long fails the compilation with the overflow; shorten text or reduce `figure-width`.
5. Preview: `<pixi> run --manifest-path PLUGIN/pixi.toml typst compile ... --format png --ppi 40 poster/poster.typ poster/preview.png` (same arguments).
6. Only if the user wants to finish by hand in Figma: compile with `--input justify=false` into a temporary PDF, then `python PLUGIN/visual_abstract/tools/pdf_to_svg.py poster/poster_figma.pdf poster/poster.svg` and delete the temporary PDF.

## 4. Check and iterate

Always look at the preview PNG (read the image file) before showing the result. Check and fix:

- overlapping elements, figures cut off or too small to read;
- columns of very different fill, large empty gaps;
- text too small to read from a distance (below ~28 pt on an A0 poster);
- too much text: a poster is read in a minute, so prefer figures and short highlighted results over paragraphs.

Repeat build → look → fix until nothing is left, at most about five rounds, then show the preview to the user and ask for changes.

## 5. Hand over

List the files written (`.typ`, figures, PDF) and the command to rebuild. Mention that the poster can be exported to Figma for final edits.

## Fonts

Posters use Inter (bundled). If the user wants another font, put its files into `fonts/` in the user's repository root and refer to it by its family name.
