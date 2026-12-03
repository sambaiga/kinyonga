$-- kinyonga one-pager. Like the letter, this does not call Quarto's `article()`: the page, the title block and the
$-- three blocks of the filter (filters/onepager.lua) are drawn here, from `brand-color` (the brand palette, emitted by
$-- Quarto before this partial) and the brand fonts, so no colour or font is written twice.
#let kn-color(name, fallback) = brand-color.at(name, default: fallback)
#let kn-heading-font = $if(brand.typography.headings.family)$$brand.typography.headings.family$$else$"Jost"$endif$
#let kn-body-font = $if(brand.typography.base.family)$$brand.typography.base.family$$else$"Libre Franklin"$endif$
#let kn-mono-font = $if(brand.typography.monospace.family)$$brand.typography.monospace.family$$else$"JetBrains Mono"$endif$

// The key box: the one-sentence summary, or what follows from the page.
#let kn-key(body) = block(
  fill: kn-color("tint-blue", luma(245)),
  stroke: (left: 2pt + kn-color("blue", luma(0))),
  inset: (x: 7pt, y: 5pt),
  radius: (right: 3pt),
  width: 100%,
  above: 0.7em,
  below: 0.7em,
  body,
)

// The sources line: small and slate, under a bold label.
#let kn-sources(body) = block(above: 0.9em, text(size: 0.86em, fill: kn-color("slate", luma(110)))[*Sources.* #body])

// A grid of figures or text: equal or given column widths, cells aligned at the top.
#let kn-grid(columns: (1fr, 1fr), gutter: 12pt, ..cells) = grid(
  columns: columns,
  column-gutter: gutter,
  row-gutter: 8pt,
  align: top,
  ..cells,
)

#let kn-onepager(
  title: none,
  subtitle: none,
  authors: (),
  contact: (),
  date: none,
  fontsize: 8.5pt,
  doc,
) = {
  let ink = kn-color("ink", luma(30))
  let slate = kn-color("slate", luma(110))
  let deep = kn-color("blue-deep", luma(0))
  let rule = kn-color("rule", luma(226))
  set page(
    paper: "a4",
    margin: (x: 14mm, top: 12mm, bottom: 14mm),
    numbering: "1 / 1",
    // No header or background: Quarto would otherwise place the brand logo over the first section.
    header: none,
    background: none,
    footer: context {
      set text(size: 7pt, fill: slate)
      grid(
        columns: (1fr, auto),
        (authors + contact).join([  ·  ]),
        counter(page).display("1 / 1", both: true),
      )
    },
  )
  set text(font: kn-body-font, size: fontsize, fill: ink)
  set par(justify: false, leading: 0.55em, spacing: 0.75em)
  show link: set text(fill: kn-color("blue", luma(0)))
  show raw: set text(font: kn-mono-font, size: 0.95em)
  show math.equation.where(block: true): set block(above: 0.55em, below: 0.55em)
  // Sections are numbered "1  Title"; a level-2 heading inside a section is a plain run-in title.
  set heading(numbering: (..levels) => if levels.pos().len() == 1 { numbering("1", ..levels) })
  show heading: set text(font: kn-heading-font, weight: 600, fill: deep)
  show heading.where(level: 1): it => block(above: 1em, below: 0.45em, text(size: 1.2em)[
    #if it.numbering != none [#counter(heading).display(it.numbering)#h(0.6em)]#it.body
  ])
  show heading.where(level: 2): it => block(above: 0.7em, below: 0.3em, text(size: 1.02em, it.body))
  // Figures: small slate captions, no "Figure n" label on a one-pager.
  show figure.caption: it => text(size: 0.86em, fill: slate, it.body)
  if title != none {
    block(below: 0.45em, text(font: kn-heading-font, weight: 600, size: 1.8em, fill: deep, title))
  }
  if subtitle != none or date != none {
    block(below: 0.6em, text(size: 0.86em, fill: slate)[#subtitle#if subtitle != none and date != none [ · ]#date])
  }
  line(length: 100%, stroke: 0.5pt + rule)
  doc
}

$if(title)$
#set document(title: [$title$])
$endif$
#set text(lang: "$if(lang)$$lang$$else$en$endif$")

#show: doc => kn-onepager(
  $if(title)$title: [$title$],$endif$
  $if(subtitle)$subtitle: [$subtitle$],$endif$
  $if(date)$date: [$date$],$endif$
  authors: ($for(by-author)$[$it.name.literal$], $endfor$),
  contact: ($if(identity.email)$[$identity.email$], $endif$$if(identity.url)$[$identity.url$], $endif$),
  $if(fontsize)$fontsize: $fontsize$,$endif$
  doc,
)
