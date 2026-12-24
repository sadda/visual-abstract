// AI-match poster (Mediterranean Conference on Marine Turtles), rebuilt with the turtle-conference template.
// Build from the repository root:
//   typst compile --root . --font-path visual_abstract/fonts --ignore-system-fonts projects/ai_match/poster.typ

#import "/resources/templates/banner_themed_columns.typ": highlight, poster, section, theme

#let fig(name) = image("figures/" + name)

#let left-column = [
  #theme[AI-based photo-identification tools]

  #section([WildlifeDatasets], figure: fig("wildlife_datasets.png"))[
    - Python library providing an API to download and handle 64 animal photo-ID datasets and 3 metadatasets.
    - Combine with WildlifeTools for predictions.
  ]
  #section([Datasets], figure: fig("datasets.png"))[
    - _SeaTurtleID2022_ and four more datasets for developing photo-ID foundation models.
    - Rich metadata included.
  ]
  #section([Models], figure: fig("turtle_detector.jpg"))[
    - MegaDescriptor is a foundation model for general animal photo-ID.
    - TurtleDetector for detecting and segmenting turtles.
  ]
  #section([WildFusion], figure: fig("wildfusion.png"))[
    - Technique to efficiently combine global and local methods for predictions.
  ]
  #section([AnimalCLEF], figure: fig("animalclef.png"))[
    - Annual photo-ID competition with 200-300 participants.
    - Valuable feedback from the community.
    - Research on comparing CV and demographic metrics.
  ]
  #section([Public awareness], figure: fig("zakynthos_turtles.png"))[
    - ZakynthosTurtles: Citizens learn the stories of the observed turtles.
    - Popularisation articles in QUEST, Tauchen and others.
  ]
]

#let profile-figure = highlight(grid(
  columns: (auto, auto, auto, 1fr),
  rows: (auto, auto),
  column-gutter: 0.15em,
  row-gutter: 0.15em,
  align: horizon,
  rotate(-90deg, reflow: true)[same], image("figures/same_1.jpg", width: 3em), image("figures/same_2.jpg", width: 3em),
  grid.cell(rowspan: 2, align(center, [profile similarity scores #image("figures/profile_scores.png")])),
  rotate(-90deg, reflow: true)[diff], image("figures/diff_1.jpg", width: 3em), image("figures/diff_2.jpg", width: 3em),
))

#let best(x) = table.cell(fill: rgb("#0E99FE").lighten(55%), x)
#let results-table = {
  set text(font: "New Computer Modern", size: 0.56em)
  let thick = 0.12em
  let thin = 0.06em
  table(
    columns: 8,
    align: (left, left, left, right, right, right, right, right),
    stroke: none,
    inset: (x: 0.4em, y: 0.3em),
    table.hline(stroke: thick),
    table.header([dataset], [method], [B], [bodies], [heads], [f. flippers], [h. flippers], [merged]),
    table.hline(stroke: thin),
    [SeaTurtleID2022], [DINOv3], [-], [34.0], [36.3], [16.9], [18.3], best[36.7],
    [], [DINOv3+ALIKED], [10], [53.9], [61.6], [49.1], [32.1], best[67.8],
    [], [DINOv3+ALIKED], [100], [59.1], [74.4], [58.7], [39.1], best[78.4],
    table.hline(stroke: thin),
    [TurtlewatchEgypt], [MiewID], [-], [65.3], best[73.9], [32.8], [19.2], [65.7],
    [], [MiewID+ALIKED], [10], [78.1], [79.7], [61.0], [38.6], best[83.5],
    [], [MiewID+ALIKED], [100], [80.9], [79.8], [72.7], [49.5], best[86.8],
    table.hline(stroke: thick),
  )
}

#let right-column = [
  #theme[Matching of opposite profiles]

  #section([Similarity of opposite head profiles], figure: profile-figure, side: "below")[
    - The similarity of left and right profiles of the same turtle is higher than similarities of profiles of different turtles (3 species).
  ]
  #section([Horizontal flipping for prediction], side: "below", figure: align(center, box(width: 80%, grid(
    columns: 2,
    column-gutter: 0.6em,
    fig("flipping_1.png"),
    fig("flipping_2.png"),
  ))))[
    - Horizontally flipping images to artificially create the same orientation achieves top-1 accuracy 28-56% depending on dataset.
  ]

  #v(2fr)  // a larger gap before the second theme
  #theme[Matching of front and hind flippers]

  #section([Photo-ID for individual body parts merging], side: "below", figure: align(center, box(width: 85%, grid(
    columns: 3,
    column-gutter: 0.1em,
    fig("parts_1.png"),
    fig("parts_2.png"),
    fig("parts_3.png"),
  ))))[
    - Photo-ID is possible based on all parts extracted by TurtleDetector
  ]
  #section([Multi-body parts merging], figure: results-table, side: "below")[
    - Using all body parts for photo-ID improves performance.
  ]
]

#show: poster.with(
  title: [Beyond facial scales: an integrative multi-body part approach for robust sea turtle photo-identification],
  authors: (
    ("L. Adam", (1,)),
    ("K. Papafitsoros", (2, 6)),
    ("M. Montagna", (3,)),
    ("V. Roma", (3,)),
    ("A. Mancini", (4,)),
    ("C. Jean", (5,)),
    ("A. Rees", (6,)),
  ),
  affiliations: (
    [University of West Bohemia in Pilsen, Pilsen, Czechia],
    [School of Mathematical Science, Queen Mary University of London, UK],
    [TurtleWatch Egypt 2.0, Marsa Alam, Egypt],
    [Grupo Tortuguero de las Californias AC, La Paz, Mexico],
    [Kélonia, l’Observatoire des tortues marines, La Réunion, France],
    [ARCHELON, the Sea Turtle Protection Society of Greece, Athens, Greece],
  ),
  affiliations-inline: true,
  affiliation-size: 0.52em,
  header-bottom: 0.6em,
  logo: image("figures/8th_mediterranean_conference_on_marine_turtles_2026.png"),
  intro: [
    We propose both foundational and applied results on sea turtle photo-identification.
    - *AI-based photo-ID tools*: We develop open-source tools for the photo-ID pipeline, including _Python packages_ (WildlifeDatasets), _novel datasets_ (SeaTurtleID2022), _foundation models_ (MegaDescriptor, TurtleDetector), _methods_ (WildFusion) and _competitions_ (AnimalCLEF). All tools are freely available, so any photo-ID project can apply them to its own species and data.
    - *Beyond facial scales*: We show that AI can _match a turtle's opposite profiles_. It can merge _heads, front and hind flippers and carapace_ from a whole encounter. We also show that _hind flippers are suitable_ for photo-ID.
  ],
  columns: (left-column, right-column),
)
