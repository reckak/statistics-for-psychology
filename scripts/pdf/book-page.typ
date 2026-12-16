// Book PDF: each top-level heading opens a page; the running header names it.
// A figure moved to the next page (pdf-float) is placed before any heading,
// so it never leaves its section. Before a top-level heading book.lua flushes:
// here, a flush before the page break would leave the heading's location (and
// its PDF bookmark) on the previous page.
#show heading: it => {
  if it.level == 1 { pagebreak(weak: true) } else { place.flush() }
  it
}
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
// An exercise stays on one page with its figures and tables (book.lua).
#let pdf-fixed = state("pdf-fixed", 0)
#let pdf-exercise(body) = {
  place.flush()
  pdf-fixed.update(n => n + 1)
  block(breakable: false, body)
  pdf-fixed.update(n => n - 1)
}
// book.lua wraps figures and tables of the running text. One that does not fit
// at the foot of the page and would leave at least 4 cm empty moves to the top of
// the next page; the text that follows, up to the next heading, fills the gap.
// A table moves only if it is not split (limit: 9 cm, as above). The position is
// read from an anchor placed before the block: unlike a tag it stays on the page
// when the block moves on. A pending figure is placed before the next one, which
// keeps their order (Typst numbers figures in the order they are laid out).
// Each choice depends on all earlier ones, and a figure that switches between flow
// and float between two layouts loses its counter value. The layout therefore
// follows given choices (input pdf-floats, the ids book.lua numbered) and reports
// the choices it calls for (<pdf-floated>); render-book-pdf.ps1 compiles again
// with those until they no longer change.
#let pdf-floats = sys.inputs.at("pdf-floats", default: "").split(",")
// Typst places a float on its own page whenever it fits there after moving the
// text, even above the text that precedes it; such a block is reported
// (<pdf-float-back>) and returns to the flow in the next compile.
#let pdf-float(id: "", limit: none, body) = {
  place.flush()
  place[#metadata(none)<pdf-anchor>]
  if id in pdf-floats {
    place(auto, float: true, clearance: 1.2em, { [#metadata(id)<pdf-float-at>]; body })
  } else { body }
  context {
    let anchor = query(selector(<pdf-anchor>).before(here())).at(-1, default: none)
    let need = measure(body, width: 170mm).height + 1.2em.to-absolute()
    // Margins of 20 mm (book.yml), text width 170 mm.
    let text-height = page.height - 40mm
    if anchor != none and pdf-fixed.get() == 0 and (limit == none or need <= limit) and need <= text-height {
      let room = page.height - 20mm - anchor.location().position().y
      if need > room and room >= 4cm [#metadata(id)<pdf-floated>]
      let at = query(<pdf-float-at>).filter(m => m.value == id)
      if at.len() > 0 and at.first().location().page() <= anchor.location().page() [#metadata(id)<pdf-float-back>]
    }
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
