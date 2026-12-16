-- Used only by render-book-pdf.ps1: one PDF from the introduction, the chapters,
-- literature and the three reference overviews. It runs before Quarto's own filters.
local site = 'https://reckak.github.io/statistics-for-psychology/'
-- Pages contained in the PDF and the identifier of their first heading;
-- chapters are added from the document's top-level headings in Pandoc().
local pages = {
  index = 'pdf-index', literatura = 'pdf-literatura', slovnicek = 'pdf-slovnicek',
  znaceni = 'pdf-znaceni', excel = 'pdf-excel'
}
-- Short tables in chapters 4 and 5 stay on one page, as in the chapter PDFs.
local chapterRules = {
  [4] = '#show table: it => block(breakable: false, it)',
  [5] = '#show table: it => block(breakable: false, { show raw: set text(size: 7pt); it })'
}
-- Column shares of the reference tables (the web lets them scroll).
local referenceWidths = {
  ['glossary-table'] = {0.17, 0.15, 0.25, 0.43},
  ['notation-table'] = {0.15, 0.26, 0.29, 0.18, 0.12},
  ['excel-table'] = {0.18, 0.24, 0.17, 0.31, 0.10}
}

-- Row anchors of the reference tables, written as raw Typst labels.
local rowIds = {}
-- Exercise headings whose automatic identifier has diacritics get an ASCII one:
-- viewers built on MuPDF do not resolve such named destinations in the PDF.
local renamedIds = {}

local function raw(text) return pandoc.RawBlock('typst', text) end

-- Split a link target into page name and anchor; nil for external targets.
local function page_of(target)
  if target:match('^%a+:') or target:match('^#') then return nil end
  local file, anchor = target:match('^([^#]*)#?(.*)$')
  local name = file:match('([%w_]+)%.qmd$') or file:match('([%w_]+)%.html$')
  if not name then return nil end
  return name, anchor
end

-- True when a block's chapter links all lead to chapters outside this PDF.
local function only_later(block)
  local inside, outside = 0, 0
  pandoc.walk_block(block, { Link = function(link)
    local name = page_of(link.target)
    if name and name:match('^kapitola_') then
      if pages[name] then inside = inside + 1 else outside = outside + 1 end
    end
  end })
  return outside > 0 and inside == 0
end

-- Exercises and solutions of one chapter: as in chapter.lua, solutions follow all
-- exercises, but here at the end of each chapter instead of the whole document.
local function arrange_chapter(blocks, number)
  local body, solutions = pandoc.List(), pandoc.List()
  local exercise, count = nil, 0
  -- Chapter 12 (R94) has questions instead of exercises; a question's hint opens its solution.
  local one, many = 'cvičení', 'cvičení'
  local key = string.format('k%02d', number)
  for _, block in ipairs(blocks) do
    if block.t == 'Header' and block.level == 3 then
      local label = pandoc.utils.stringify(block.content)
      local n = label:match('^(%d+)%. ') or label:match('^Úloha (%d+): ')
      if n then
        assert(not exercise, 'Exercise without a solution in chapter ' .. number)
        assert(tonumber(n) == count + 1, 'Exercise numbers must be consecutive in chapter ' .. number)
        local ascii = 'pdf-' .. key .. '-exercise-' .. n
        if block.identifier:find('[\128-\255]') then renamedIds[block.identifier] = ascii end
        if block.identifier == '' or renamedIds[block.identifier] then block.identifier = ascii end
        exercise = {number = n, title = block.content, id = block.identifier}
        if label:match(' otázka$') then one, many = 'otázky', 'otázek' end
        block.classes:insert('unnumbered')
        body:insert(raw('#pdf-exercise['))
      end
    end
    if block.t == 'Div' and block.attributes.title == 'Ukázat nápovědu' then
      assert(exercise and not exercise.hint, 'Misplaced hint in chapter ' .. number)
      exercise.hint = block.content
    elseif block.t == 'Div' and block.attributes.title == 'Ukázat řešení' then
      assert(exercise, 'Solution without an exercise heading in chapter ' .. number)
      count = count + 1
      local solution = 'pdf-' .. key .. '-solution-' .. exercise.number
      solutions:insert(pandoc.Header(3, exercise.title, pandoc.Attr(solution, {'unnumbered'})))
      solutions:insert(raw('#block(sticky: true)['))
      solutions:insert(pandoc.Para({pandoc.Link('Zpět na zadání', '#' .. exercise.id)}))
      solutions:insert(raw(']'))
      if exercise.hint then
        assert(exercise.hint[1].t == 'Para', 'A hint must start with a paragraph')
        exercise.hint[1].content:insert(1, pandoc.Strong('Nápověda:'))
        exercise.hint[1].content:insert(2, pandoc.Space())
        solutions:extend(exercise.hint)
      end
      solutions:extend(block.content)
      body:insert(pandoc.Para({pandoc.Link('Řešení ' .. one .. ' ' .. exercise.number, '#' .. solution)}))
      body:insert(raw(']'))
      exercise = nil
    else
      body:insert(block)
    end
  end
  assert(count > 0, 'No exercise solutions found in chapter ' .. number)
  assert(not exercise, 'Last exercise has no solution in chapter ' .. number)
  body:insert(pandoc.Header(2, 'Řešení ' .. many, pandoc.Attr('pdf-' .. key .. '-solutions')))
  body:extend(solutions)
  io.stderr:write('PDF: chapter ' .. number .. ': moved ' .. count .. ' solutions.\n')
  return body
end

-- An unlabelled first column of short numbers (callouts in chapter 11 screenshots)
-- would get an equal share of a pipe table with long rows; keep it narrow.
local function narrow_number_column(tbl)
  local specs = tbl.colspecs
  if #specs < 3 or type(specs[1][2]) ~= 'number' then return nil end
  local head = tbl.head.rows[1]
  if not head or pandoc.utils.stringify(head.cells[1].contents) ~= '' then return nil end
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.body) do
      if not pandoc.utils.stringify(row.cells[1].contents):match('^%d?%d?$') then return nil end
    end
  end
  local rest = 0
  for i = 2, #specs do rest = rest + specs[i][2] end
  specs[1] = {specs[1][1], 0.06}
  for i = 2, #specs do specs[i] = {specs[i][1], specs[i][2] / rest * 0.94} end
  tbl.colspecs = specs
  return tbl
end

-- A table note follows its table in the same block list, or directly follows the
-- Div holding the table. pdf-noted-table (book-page.typ) keeps the two on one page.
local function ends_with_table(block)
  if block.t == 'Table' then return true end
  return block.t == 'Div' and #block.content > 0 and ends_with_table(block.content[#block.content])
end

local function keep_table_notes(blocks)
  local out, changed = pandoc.List(), false
  for _, block in ipairs(blocks) do
    local previous = out[#out]
    if block.t == 'Div' and block.classes:includes('table-note') and previous and ends_with_table(previous) then
      out[#out] = raw('#pdf-noted-table[')
      out:extend({previous, raw(']['), block, raw(']')})
      changed = true
    else
      out:insert(block)
    end
  end
  if changed then return out end
end

-- Figures and tables of the running text may float to the top of the next page
-- (pdf-float in book-page.typ). Only blocks at the top level of the document are
-- wrapped: inside a note or another box a float would leave its box. A figure or
-- table announced by a sentence ending with a colon stays right below it.
local function float_limit(block)
  if block.t == 'Figure' then return '' end
  if block.t == 'Table' then return ', limit: 9cm' end
  if block.t == 'Div' and #block.content == 1 then return float_limit(block.content[1]) end
end

-- Each wrapped block gets an id from its part and order (e.g. k03-7), by which
-- render-book-pdf.ps1 passes the choices to Typst. Chapter 11 guides through JASP
-- step by step: its screenshots stay with their steps (author's choice, 2026-12-16).
local fixedParts = { k11 = true }

local function float_blocks(blocks)
  local out, count, total, part, i = pandoc.List(), 0, 0, 'start', 1
  while i <= #blocks do
    if blocks[i].t == 'Header' and blocks[i].level == 1 then
      local n = blocks[i].identifier:match('^sec%-kapitola%-(%d+)$')
      part, count = n and ('k' .. n) or blocks[i].identifier, 0
      out:insert(raw('#place.flush()'))
    end
    local group, limit = {blocks[i]}, float_limit(blocks[i])
    if blocks[i].t == 'RawBlock' and blocks[i].text == '#pdf-noted-table[' then
      -- keep_table_notes wrote the table, '][', the note and ']'.
      group = {table.unpack(blocks, i, i + 4)}
      assert(group[5].t == 'RawBlock' and group[5].text == ']', 'Unexpected noted table')
      limit = ', limit: 9cm'
    end
    local previous
    for j = #out, 1, -1 do
      if out[j].t ~= 'RawBlock' then previous = out[j]; break end
    end
    local announced = previous and (previous.t == 'Para' or previous.t == 'Plain')
      and pandoc.utils.stringify(previous):match(':%s*$')
    if limit and not announced and not fixedParts[part] then
      count, total = count + 1, total + 1
      out:insert(raw('#pdf-float(id: "' .. part .. '-' .. count .. '"' .. limit .. ')['))
      out:extend(group)
      out:insert(raw(']'))
    else
      -- Typst numbers figures in the order they are laid out: a figure moved to the
      -- next page is placed before any other figure or table, and before a chapter
      -- resets the counters.
      local numbered = false
      for _, block in ipairs(group) do
        if block.t == 'RawBlock' and block.text:match('counter%(') then numbered = true end
        pandoc.walk_block(pandoc.Div(block), {
          Figure = function() numbered = true end, Table = function() numbered = true end })
      end
      if numbered then out:insert(raw('#place.flush()')) end
      out:extend(group)
    end
    i = i + #group
  end
  io.stderr:write('PDF: ' .. total .. ' figures and tables may move to the next page.\n')
  return out
end

-- A reference table written as raw HTML becomes a native Pandoc table.
local function reference_table(html)
  local id = html:match('<table id="([^"]+)"')
  -- Same-page anchors name their page, so a target in an omitted row goes to the web.
  local page = ({['glossary-table'] = 'slovnicek', ['notation-table'] = 'znaceni',
    ['excel-table'] = 'excel'})[id]
  assert(page, 'Unknown reference table: ' .. tostring(id))
  html = html:gsub('href="#', 'href="' .. page .. '.html#')
  -- Inline TeX and *emphasis* are Markdown in the web source; mark them as HTML.
  -- A < that opens no tag (as in $\mathrm{μ}<50$) is escaped first, so math may contain it.
  html = html:gsub('<([^%a/!])', '&lt;%1')
  html = html:gsub('%$([^$<]+)%$', '<span class="math inline">%1</span>')
  html = html:gsub('%*([^%s*<][^*<]-)%*', '<em>%1</em>')
  local table = pandoc.read(html, 'html').blocks[1]
  assert(table and table.t == 'Table', 'Reference table not recognised: ' .. tostring(id))
  local dropped = 0
  for _, body in ipairs(table.bodies) do
    local kept = pandoc.List()
    for _, row in ipairs(body.body) do
      -- Rows explained only in chapters outside this PDF are left out.
      if only_later(pandoc.Div(row.cells:map(function(c) return pandoc.Div(c.contents) end))) then
        dropped = dropped + 1
      else
        if row.identifier ~= '' then
          rowIds[row.identifier] = true
          -- Anchor without a following space, so the cell text keeps its alignment.
          row.cells[1].contents[1].content:insert(1,
            pandoc.RawInline('typst', '#box(width: 0pt)[]<' .. row.identifier .. '>'))
        end
        kept:insert(row)
      end
    end
    body.body = kept
  end
  local widths = referenceWidths[id]
  if widths then
    for i, spec in ipairs(table.colspecs) do table.colspecs[i] = {spec[1], widths[i]} end
    -- table-style.lua would otherwise reset the widths of a table with Excel formulas (R78).
    table.classes:insert('keep-widths')
  end
  io.stderr:write('PDF: ' .. id .. ': omitted ' .. dropped .. ' rows for chapters outside the PDF.\n')
  return table:walk({
    Span = function(span)
      if span.classes:includes('math') then
        return pandoc.Math('InlineMath', pandoc.utils.stringify(span.content))
      end
    end,
    -- A long Excel formula has no break opportunity after ; or & and would run into
    -- the next column. An empty box between its pieces allows a break there (outside
    -- quotes); unlike a zero-width space it adds no character to text copied from the PDF.
    Code = function(code)
      local pieces, start, quoted = pandoc.List(), 1, false
      for i = 1, #code.text - 1 do
        local c = code.text:sub(i, i)
        if c == '"' then
          quoted = not quoted
        elseif not quoted and (c == ';' or c == '&') then
          pieces:insert(pandoc.Code(code.text:sub(start, i), code.attr))
          pieces:insert(pandoc.RawInline('typst', '#box[]'))
          start = i + 1
        end
      end
      if #pieces == 0 then return nil end
      pieces:insert(pandoc.Code(code.text:sub(start), code.attr))
      return pieces
    end })
end

function Pandoc(doc)
  -- Split the combined document at its top-level headings.
  local parts, current = {}, nil
  for _, block in ipairs(doc.blocks) do
    if block.t == 'Header' and block.level == 1 then
      current = {header = block, blocks = pandoc.List()}
      table.insert(parts, current)
    elseif current then
      current.blocks:insert(block)
    else
      error('Content before the first top-level heading')
    end
  end
  for _, part in ipairs(parts) do
    local n = part.header.identifier:match('^sec%-kapitola%-(%d+)$')
    if n then pages['kapitola_' .. n] = part.header.identifier end
  end
  local result = pandoc.List()
  for _, part in ipairs(parts) do
    local number = tonumber(part.header.identifier:match('^sec%-kapitola%-(%d+)$'))
    local blocks = part.blocks
    if number then
      -- Chapter scope: heading and figure numbers and the chapter's own table rules.
      result:insert(raw(table.concat({
        '#counter(heading).update(' .. (number - 1) .. ')',
        '#counter(figure.where(kind: "quarto-float-fig")).update(0)',
        '#counter(figure.where(kind: "quarto-float-tbl")).update(0)',
        '#[',
        '#set figure(numbering: n => "' .. number .. '." + str(n))',
        chapterRules[number] or ''
      }, '\n')))
      blocks = arrange_chapter(blocks, number)
    else
      result:insert(raw('#['))
      -- Overview paragraphs that only point to chapters outside the PDF are left out;
      -- chapter text keeps its references to later chapters.
      blocks = blocks:filter(function(block) return not (block.t == 'Para' and only_later(block)) end)
    end
    result:insert(part.header)
    result:extend(blocks)
    result:insert(raw(']'))
  end
  doc.blocks = result

  doc = doc:walk({
    RawBlock = function(block)
      if block.format == 'html' and block.text:match('<table') then
        return reference_table(block.text)
      end
    end,
    Para = function(para)
      local text = pandoc.utils.stringify(para)
      if text:match('^Vstupy v ') then
        return {raw('#block(sticky: true)['), para, raw(']')}
      end
    end,
    Div = function(div)
      -- Ordinary notes remain inline. Optional explanations use a breakable box.
      if div.classes:includes('callout-note') then
        local blocks = pandoc.List()
        local title = div.attributes.title
        local optional = div.attributes.collapse == 'true'
        if optional then
          blocks:insert(raw('#pdf-optional['))
          if title then
            -- Two older notes use different title prefixes.
            title = title:gsub('^Rozšíření: ', 'Nepovinné rozšíření: ')
            if title:match('^Podrobněji: ') then
              title = title:gsub('^Podrobněji: ', 'Nepovinné rozšíření: ')
              local first = div.content[1]
              if first and first.t == 'Para' and first.content[1] and first.content[1].t == 'Strong'
                and pandoc.utils.stringify(first.content[1]) == 'Nepovinné rozšíření.' then
                first.content:remove(1)
                if first.content[1] and first.content[1].t == 'Space' then first.content:remove(1) end
                div.content[1] = first
              end
            end
            blocks:insert(raw('#block(sticky: true)['))
          end
        end
        if title then
          local parsed = pandoc.read(title, 'markdown').blocks
          local inlines = #parsed > 0 and parsed[1].content or {pandoc.Str(title)}
          blocks:insert(pandoc.Para({pandoc.Strong(inlines)}))
          if optional then blocks:insert(raw(']')) end
        end
        blocks:extend(div.content)
        if optional then blocks:insert(raw(']')) end
        return pandoc.Div(blocks, pandoc.Attr(div.identifier))
      end
      -- Quarto reads a callout ID as type-label; with an unknown type (rozsireni-…)
      -- it warns and drops the anchor. A plain wrapper keeps the anchor quietly.
      local id = div.identifier
      if id ~= '' and div.classes:find_if(function(c) return c:match('^callout%-') end)
          and not id:match('^nte%-') and not id:match('^tip%-') and not id:match('^wrn%-')
          and not id:match('^imp%-') and not id:match('^cau%-') then
        div.identifier = ''
        return pandoc.Div({div}, pandoc.Attr(id))
      end
    end
  })

  doc = doc:walk({ Blocks = keep_table_notes })
  doc.blocks = float_blocks(doc.blocks)

  -- Every identifier present in the PDF; links elsewhere go to the public web.
  local ids = {}
  local function note(el) if el.identifier and el.identifier ~= '' then ids[el.identifier] = true end end
  doc:walk({Block = note, Inline = note})
  for id in pairs(rowIds) do ids[id] = true end
  for _, part in ipairs(parts) do ids[part.header.identifier] = true end
  local function web(name, anchor)
    local path = name == 'index' and 'index.html' or 'quarto/' .. name .. '.html'
    return site .. path .. (anchor ~= '' and '#' .. anchor or '')
  end
  return doc:walk({
    Table = narrow_number_column,
    Link = function(link)
      local target = link.target
      if target:match('^%.%./data/') or target:match('^data/') then
        link.target = site .. target:gsub('^%.%./', '')
        return link
      end
      local name, anchor = page_of(target)
      if not name then
        local id = target:match('^#(.+)$')
        if id and renamedIds[id] then link.target = '#' .. renamedIds[id]; return link end
        return nil
      end
      anchor = renamedIds[anchor] or anchor
      if pages[name] and anchor == '' then
        link.target = '#' .. pages[name]
      elseif pages[name] and ids[anchor] then
        link.target = '#' .. anchor
      else
        link.target = web(name, anchor)
      end
      return link
    end
  })
end
