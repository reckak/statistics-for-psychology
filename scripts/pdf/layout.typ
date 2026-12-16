#set par(justify: true, leading: 0.65em)
#show link: set text(fill: rgb("245b78"))
#show figure.caption: set text(size: 9pt)
#show table: set text(size: 9pt)
#show table: set par(justify: false)
#show table: set text(hyphenate: false)
#show figure.where(kind: "quarto-float-tbl"): set figure.caption(position: top)
#show figure.where(kind: "quarto-float-tbl"): set align(left)
#show figure.where(kind: "quarto-float-tbl"): it => {
  show figure.caption: cap => context {
    let label = [#cap.supplement #counter(figure.where(kind: "quarto-float-tbl")).display(it.numbering)]
    // Sticky: a caption never stays alone at the foot of a page above a breakable table.
    block(above: 0pt, below: 6pt, sticky: true)[#strong(label) #linebreak()#emph(cap.body)]
  }
  // A table narrower than the text width is centred together with its caption,
  // which keeps the table's left edge. The auto column takes the natural width
  // (at most the text width) and, unlike layout(), still breaks across pages.
  grid(columns: (1fr, auto, 1fr), [], it, [])
}
// Pandoc supplies table.header and cells in source order. Find semantic totals.
// The book PDF also asks for rows kept together (keep) and a note as the last row.
#let pdf-table(it, keep: false, note: none) = {
  let cells = ()
  let head-cells = 0
  for child in it.children {
    if child.func() == table.header or child.func() == table.footer {
      cells += child.children
      if child.func() == table.header { head-cells += child.children.len() }
    } else if child.func() == table.cell { cells.push(child) }
  }
  let columns = it.columns.len()
  let rows = calc.ceil(cells.len() / columns)
  let head = calc.ceil(head-cells / columns)
  let summaries = ()
  for (i, cell) in cells.enumerate() {
    if calc.rem(i, columns) == 0 and repr(cell.body).contains(regex("(Součet|Celkem)")) {
      summaries.push(calc.floor(i / columns))
    }
  }
  // With keep, a final row (the note, or an empty row of no height) carries the
  // closing rule as its top line. Typst closes every page fragment with the table's
  // bottom line, which is now empty: a table continued on the next page stays open.
  let end = keep or note != none
  // Rows kept on one page, as (first row, count): the first two body rows and the
  // last two with the final row. An unbreakable empty cell spanning them in an added
  // zero-width column ties them; this needs a grid without merged cells.
  let simple = calc.rem(cells.len(), columns) == 0 and calc.rem(head-cells, columns) == 0 and cells.all(c =>
    c.func() == table.cell and c.at("colspan", default: 1) == 1 and c.at("rowspan", default: 1) == 1)
  let body = rows - head
  let extra = if end { 1 } else { 0 }
  let groups = if not (keep and simple) { () } else if body >= 4 {
    ((head, 2), (rows - 2, 2 + extra))
  } else if body >= 2 { ((rows - 2, 2 + extra),) } else if extra == 1 { ((head, 2),) } else { () }
  let hidden = groups.len() > 0
  let filler = table.cell(inset: 0pt, [])
  let slot(y) = {
    let group = groups.find(g => g.at(0) == y)
    if group != none { (table.cell(rowspan: group.at(1), breakable: false, inset: 0pt, []),) }
    else if groups.any(g => g.at(0) < y and y < g.at(0) + g.at(1)) { () } else { (filler,) }
  }
  let children = ()
  let count = 0
  for child in it.children {
    if hidden and child.func() == table.header {
      let fields = child.fields()
      let kids = fields.remove("children")
      let row = ()
      for (i, kid) in kids.enumerate() {
        row.push(kid)
        if calc.rem(i + 1, columns) == 0 { row += slot(calc.quo(i, columns)) }
      }
      children.push(table.header(..fields, ..row))
    } else if hidden and child.func() == table.cell {
      children.push(child)
      count += 1
      if calc.rem(count, columns) == 0 { children += slot(head + calc.quo(count, columns) - 1) }
    } else { children.push(child) }
  }
  if note != none {
    // A table note keeps the look of a note below the table: justified, hyphenated.
    children.push(table.cell(colspan: columns, inset: (x: 0pt, top: 12pt, bottom: 0pt), align: left + top, {
      set par(justify: true)
      set text(hyphenate: auto)
      note
    }))
  } else if end { children.push(table.cell(colspan: columns, inset: 0pt, [])) }
  if end and hidden { children += slot(rows) }
  let args = it.fields()
  let _ = args.remove("children")
  if hidden {
    args.columns = it.columns + (0pt,)
    if type(it.align) == array { args.align = it.align + (auto,) }
  }
  args.stroke = (x, y) => (
    top: if y <= 1 or y in summaries or y == rows { 0.8pt } else { (paint: rgb("c8c8c8"), thickness: 0.3pt) },
    // The header's own rule keeps the strong line below a header repeated on a new page.
    bottom: if y == rows - 1 or y < head { 0.8pt } else { none },
    left: none, right: none,
  )
  // Override the writer's explicit default hline with the agreed header rule.
  show table.hline: set table.hline(stroke: 0.8pt)
  table(..args, ..children)
}
#show table: it => if type(it.stroke) == function { it } else { pdf-table(it) }
#show raw: set text(size: 8.5pt)
#show <refs>: set par(hanging-indent: 1.27cm, justify: false)
