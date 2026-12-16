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
// A longer table that breaks keeps its first two and last two body rows on one page.
#show table: it => if type(it.stroke) == function { it } else { pdf-table(it, keep: true) }
// book.lua passes a table followed by its note. A short table and its note move to
// the next page together. In a longer one the note becomes the table's last row,
// kept with the last two body rows; the note is as wide as the table, which the
// note must not widen when the columns take their natural width.
#let pdf-noted-table(body, note) = context {
  if measure({ body; note }, width: 170mm).height <= 9cm {
    block(breakable: false, { body; note })
  } else {
    show table: it => if type(it.stroke) == function { it } else {
      let width = measure(pdf-table(it), width: 170mm).width
      pdf-table(it, keep: true, note: if width < 169mm { block(width: width, note) } else { note })
    }
    body
  }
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
