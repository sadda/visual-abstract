// Poster template "banner with themed columns": a light-blue banner with the title, authors and an optional logo,
// an introduction box, and columns of sections grouped under yellow theme labels, separated by black rules.
// Rebuilt from the Figma poster AI-match (8th Mediterranean Conference on Marine Turtles; projects/ai_match).
//
// The reference is A0 portrait (2384 x 3371 pt) with body text Inter 45.9 pt. All sizes below are relative to
// the body text (em), and the body text scales with the page width, so any page size keeps the look.
// Fonts: Inter, in visual_abstract/fonts/inter (compile from the repository root with --font-path visual_abstract/fonts).

#let colors = (
  page: rgb("#F4F2E6"),
  header: rgb("#009DFF").transparentize(86%),
  label: rgb("#ECE18B"),
  highlight: rgb("#B4D796"),
  frame: black,
)

#let reference-width = 2384pt
#let reference-body = 45.9pt

// Spacing rules. Inside a column, every gap between two sections (and before a theme label) is at least
// gap-min; the space left over in the column is shared equally between these gaps, so all gaps in a column are
// equal and the column ends at the bottom of the page.
#let gap-min = 0.4em
#let label-gap = 0.9em  // from a theme label to its first section
#let figure-gap = 0.4em  // between the text of a section and its figure
// Width of a figure beside the text: the same for all sections, set by poster(figure-width: ...), unless a
// section sets its own.
#let _figure-width = state("figure-width", 36%)
#let _gap = {
  v(gap-min)
  v(1fr)
}

// Yellow label that opens a theme (a group of sections).
#let theme(label, width: 77%) = {
  align(center, box(width: width, {
    place(dx: 0.25em, dy: 0.25em, rect(width: 100%, height: 2.48em, radius: 0.37em, fill: black.transparentize(75%)))
    rect(width: 100%, height: 2.48em, radius: 0.37em, fill: colors.label, align(center + horizon, text(weight: "medium", label)))
  }))
  v(label-gap)
}

// Section: bold heading, body (usually a bullet list) and an optional figure. With side: "right", the figure
// starts at the top of the section, level with the heading, and has the poster's figure width unless
// figure-width is given; with side: "below", it is centred under the text.
#let section(heading, body, figure: none, side: "right", figure-width: auto) = {
  let text-part = {
    text(weight: "bold", heading)
    parbreak()
    body
  }
  block(breakable: false, width: 100%, {
    if figure == none {
      text-part
    } else if side == "right" {
      context {
        let width = if figure-width == auto { _figure-width.get() } else { figure-width }
        grid(
          columns: (1fr, width),
          column-gutter: figure-gap,
          text-part,
          align(top + right, figure),
        )
      }
    } else {
      text-part
      v(figure-gap)
      align(center, figure)
    }
  })
  _gap
}

// Green box for a highlighted figure.
#let highlight(body) = {
  rect(width: 100%, fill: colors.highlight, stroke: 2pt / reference-body * 1em, inset: 0.35em, body)
}

// Authors with affiliation numbers: (("L. Adam", (1,)), ("K. Papafitsoros", (2, 3)), ...).
#let _authors(authors) = {
  let names = authors.map(a => {
    if type(a) == str {
      a
    } else {
      let (name, marks) = a
      name + super(marks.map(str).join(","))
    }
  })
  names.join(", ")
}

#let poster(
  title: [],
  authors: (),
  affiliations: (),
  affiliations-inline: false,  // all affiliations in one paragraph, separated by semicolons
  affiliation-size: 0.72em,
  logo: none,
  intro: none,
  columns: (),
  width: 2384pt,
  height: 3371pt,
  scale: auto,
  logo-width: 7.2em,
  header-bottom: 1.9em,  // space below the authors/affiliations; the logo moves with it
  figure-width: 36%,
  doc,
) = {
  _figure-width.update(figure-width)
  let s = if scale == auto { width / reference-width } else { scale }
  let body-size = reference-body * s
  let frame = 5.7pt * s

  set document(title: title)
  set page(width: width, height: height, margin: 0pt, fill: colors.page)
  set text(font: "Inter", size: body-size, lang: "en")
  set par(leading: 0.49em, spacing: 0.49em)
  set list(indent: 0.25em, body-indent: 0.55em, spacing: 0.49em, marker: [•])
  set image(width: 100%)
  set block(spacing: 0.49em)

  // header: title over the full width; authors and affiliations below it; an optional logo pinned to the
  // bottom right corner (as in the reference, it may overlap the authors' line vertically, not horizontally)
  block(width: 100%, fill: colors.header, stroke: frame + colors.frame, inset: (x: 2.8em, top: 1.3em, bottom: header-bottom), {
    text(size: 1.47em, weight: "bold", upper(title))
    v(0.9em)
    let narrow = if logo == none { 100% } else { 100% - logo-width - 1em }
    if affiliations.len() == 0 {
      box(width: narrow, _authors(authors))
    } else {
      // with affiliations, the authors take the full width and the affiliations stay clear of the logo
      _authors(authors)
      v(0.1em)
      box(width: narrow, {
        set text(size: affiliation-size)
        if affiliations-inline {
          affiliations.enumerate().map(((i, affiliation)) => [#super(str(i + 1))#affiliation]).join([; ])
        } else {
          for (i, affiliation) in affiliations.enumerate() {
            [#super(str(i + 1))#affiliation]
            linebreak()
          }
        }
      })
    }
    if logo != none {
      place(bottom + right, dx: 1.8em, dy: header-bottom - 0.15em, box(width: logo-width, logo))
    }
  })

  // introduction
  // `typst compile --input justify=false` turns justification off, for SVG exports to Figma (see visual_abstract/tools/pdf_to_svg.py)
  let justify = sys.inputs.at("justify", default: "true") == "true"
  if intro != none {
    block(width: 100%, inset: (x: 2.64em, top: 1.3em, bottom: 1.1em), {
      set par(justify: justify)
      intro
    })
  }

  // columns separated by vertical lines, below a horizontal line; stops with an error if a column overflows
  let n = columns.len()
  if n > 0 {
    let rule = frame + colors.frame
    let inset = (left: 1.55em, right: 0.45em, top: 1.15em)
    block(width: 100%, height: 1fr, stroke: (top: rule), layout(size => {
      for (i, c) in columns.enumerate() {
        let needed = measure(block(width: size.width / n, inset: inset, c)).height
        if needed > size.height {
          panic("column " + str(i + 1) + " is too long by " + repr(needed - size.height))
        }
      }
      grid(
        columns: (1fr,) * n,
        rows: (size.height,),
        stroke: (x, y) => if x > 0 { (left: rule) },
        ..columns.map(c => block(width: 100%, height: 100%, inset: inset, c)),
      )
    }))
  }
  doc
}
