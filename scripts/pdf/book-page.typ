// Book PDF: each top-level heading opens a page; the running header names it.
#show heading.where(level: 1): it => { pagebreak(weak: true); it }
#set page(header: context {
  let previous = query(heading.where(level: 1).before(here()))
  let starting = query(heading.where(level: 1)).filter(h => h.location().page() == here().page())
  let current = if starting.len() > 0 { starting.first() } else if previous.len() > 0 { previous.last() }
  if current != none and starting.len() == 0 {
    let label = if current.numbering != none {
      [Kapitola #counter(heading).at(current.location()).first() · #current.body]
    } else { current.body }
    text(size: 8pt, fill: rgb("666666"))[Základy statistiky pro psychology · #label]
  }
})
// Long tables, such as the reference overviews, continue on the following pages
// with a repeated header. A table shorter than 9 cm moves whole to the next page,
// so that no single row is left on either page (measured at the text width).
#show figure.where(kind: "quarto-float-tbl"): it => context {
  if measure(it, width: 170mm).height > 9cm { set block(breakable: true); it } else { it }
}
// Chapter and section titles are not hyphenated.
#show heading: set text(hyphenate: false)

// Each page fragment of an optional explanation keeps the fill and left rule.
#let pdf-optional(body) = block(
  width: 100%,
  breakable: true,
  fill: luma(244),
  stroke: (left: 0.75pt + luma(128)),
  inset: (x: 7pt, y: 6pt),
  above: 9pt,
  below: 9pt,
  body,
)
