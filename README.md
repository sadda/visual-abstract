# Visual Abstract

A [Claude Code](https://claude.com/claude-code) plugin that turns a repository, a paper or a project description into a **graphical abstract** or a **conference poster**.

Type `/visual-abstract` in any repository. Claude reads the project, proposes the story of the figure, draws it, looks at the result and fixes what is off. You get an SVG and a PDF, together with the Python script that drew them, so the figure can be changed later by editing a line rather than redrawing it. It supports graphical abstracts, banners and posters.

![Turtle re-identification](projects/turtle_re_id/visual_abstract.png)

## Install

In Claude Code:

```
/plugin install visual-abstract --marketplace sadda/visual-abstract
```

On Claude Code older than v2.1.275, add the marketplace first:

```
/plugin marketplace add sadda/visual-abstract
/plugin install visual-abstract@visual-abstract
```

Type these commands in Claude Code started with `claude` in a terminal (VS Code's built-in terminal works too). The Claude chat panel of the VS Code extension does not support `/plugin`; there, run the same steps from a shell instead:

```
claude plugin marketplace add sadda/visual-abstract
claude plugin install visual-abstract@visual-abstract
```

This installs the plugin once for your account; `/visual-abstract` then works in every repository, in the terminal and in the VS Code extension (after reloading the window).

The drawing tools (Python, Typst, librsvg) run in their own environment managed by [pixi](https://pixi.sh). If pixi is missing, Claude tells you how to install it; no admin rights are needed. The first run then takes about a minute to download the pinned packages from conda-forge, later runs start immediately. Nothing else is downloaded and no data leaves your machine.

## Use

```
/visual-abstract
/visual-abstract a poster for the ISMB conference, A0 portrait
/visual-abstract a wide banner for the README
```

The figure, its script and the sources are written into a `graphical_abstract/` folder of the current repository (or `poster/` for a poster).

- **Graphical abstract** – a landscape figure of three to five steps: the problem, the method, the result. Drawn in Python as SVG, converted to PDF and PNG.
- **Poster** – Typst on a poster template, A0 by default. For final touches by hand, Claude can also export an SVG with editable text for Figma.

To use your own font, put its files into a `fonts/` folder of the repository and ask for it by name.

You may want to check the examples in `projects/`.

## What makes the result good

- **A tested toolkit instead of improvised drawing:** panels, cards, arrows, photo cards and icons with consistent spacing and typography.
- **Claude checks its own output:** it renders the figure to an image, looks at it and fixes overflowing text, overlaps and alignment before showing it to you.
- **Reproducible:** pinned tool versions and bundled fonts, so the same script gives the same figure on every machine.

## Privacy

The plugin collects no data and sends nothing about you or your project anywhere. Its only network access is pixi downloading the pinned open-source packages from conda-forge (`conda.anaconda.org`, `repo.prefix.dev`) when it sets up its environment. All files are created locally in your repository.

## Credits

Lukáš Adam and Yoav Ram. MIT licence, see [LICENSE](LICENSE).
