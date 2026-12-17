# Graphs for the slides of the chapter 4 presentation (presentations/kapitola_04/): the chapter figures redrawn
# in the size of their place on the slide with larger labels (R98). The drawing code, data, seeds and simulations
# are those of scripts/kapitola_04.R, so every value agrees with the chapter: the script sources it (this also
# redraws the chapter figures in assets/chapter-04/plots, gitignored) and evaluates its ch4_draw() calls again
# with a slide device. Figures whose smallest labels stay small at the slide size get a slide variant below.
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_04-prezentace-grafy.R
# Output: SVG files in tmp/chapter04-presentation/img/ (converted to PNG and embedded into the PPTX). Needs the
# STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_04.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter04-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

# Width and height of the place on the 16.67 x 9.375 in slide (inches) and the base point size. The graph is
# embedded at this size, so the base text of the chapter code (cex 0.9) has 0.9 times the point size on the slide.
slide_spec <- list(
  'z-jako-jednotka' = c(9.5, 6.6, 19), standardizace = c(9.5, 6.7, 19), parametry = c(10.6, 5.9, 18),
  hustota = c(10.4, 5.9, 18), distribucni = c(7.95, 7.3, 16.5), oblasti = c(12.0, 7.35, 17), kvantily = c(10.4, 5.9, 18),
  skaly = c(9.45, 6.92, 17.5), 'pasma-skoru' = c(8.5, 8.75, 17), normalizace = c(9.45, 6.96, 17.5),
  'histogram-krivka' = c(10.4, 5.79, 18), 'qq-priklad' = c(9.6, 6.7, 19), 'qq-konstrukce' = c(9.5, 7.25, 18),
  'diagnostika-normalni' = c(14.8, 5.95, 18), 'diagnostika-sikme' = c(14.8, 5.95, 18),
  'diagnostika-sikme_vlevo' = c(14.8, 5.95, 18), 'diagnostika-chvosty' = c(14.8, 5.95, 18),
  'diagnostika-lehke' = c(14.8, 5.95, 18), 'diagnostika-smes' = c(14.8, 5.95, 18))

slide_device <- function(name) {
  s <- slide_spec[[name]]
  # svg() is the cairo device that finds the per-user STIX Two Math font; glyphs become paths, so the PNG
  # conversion does not need the font.
  svg(file.path(out_dir, paste0(name, '.svg')), width = s[1], height = s[2], family = 'sans', bg = '#FAFAF7', pointsize = s[3])
  fl_check_font()
  par(mar = c(4.5, 4.5, 2.6, .8), mgp = c(2.7, .7, 0), las = 1, col.axis = '#223744', col.lab = '#223744', fg = '#223744', cex = .9)
  if (!is.null(slide_par[[name]])) par(slide_par[[name]])
}
# Settings the chapter code does not change itself (par(mfrow = ...) keeps them): the axis title of the upper
# panel must not reach the title of the lower one, the quantile values under the axis must not reach the axis
# title, and the long panel titles must fit at the larger point size.
slide_par <- list(standardizace = list(mgp = c(2.1, .6, 0)), kvantily = list(mgp = c(3.2, .7, 0)),
  parametry = list(cex.main = 1.05), hustota = list(cex.main = 1.1))
# Same interface as in the chapter script; figures without a place on a slide are skipped.
ch4_draw <- function(name, code, width = 8, height = 4.5) {
  if (is.null(slide_spec[[name]]) || name %in% names(slide_variants)) return(invisible(NULL))
  slide_device(name); force(code); dev.off()
  invisible(name)
}

# Slide variants: the chapter code with larger small labels. -----------------------------------------------
slide_variants <- list()

# Area 50-60 of the model: the label of the area sits right of the curve at the larger point size.
slide_variants$hustota <- function() {
  par(mfrow = c(1, 2), mar = c(4.6, 4.7, 3, .7))
  plot(NA, xlim = c(20, 80), ylim = c(0, .048), xlab = 'Skór (body)', ylab = 'Hustota (na bod)', main = 'Schéma histogramu', bty = 'l')
  b <- seq(20, 80, 10); heights <- c(.005, .015, .03, .03, .015, .005)
  rect(b[-7], 0, b[-1], heights, col = c(rep('#E1E8EB', 3), ch4_fill, rep('#E1E8EB', 2)), border = 'white')
  text(55, .039, '0,03 × 10 = 0,30', cex = .9)
  ch4_curve(main = 'Normální model')
  ch4_area(50, 60)
  text(64, .031, 'Plocha\n0,341', cex = .95, adj = 0)
  arrows(66, .025, 57, .018, length = .07, col = '#223744')
}

# Six panels: layout() with three columns lowers cex to 0.66; on the slide the text keeps cex 0.9 and the
# differences of the distribution function are written on two lines left of the curve.
slide_variants$oblasti <- function() {
  layout(matrix(1:6, 2)); par(cex = .9)
  ttl <- c('Nejvýše 60', 'Nad 60', 'Nad 60 a nejvýše 70')
  for (k in 1:3) {
    ch4_density_panel(ttl[k], ylab = if (k == 1) 'Hustota (na bod)' else '')
    if (k == 1) { ch4_area(-Inf, 60, fill = ch4_hi); text(43, .014, ch4_fmt(ch4_F(60)), col = ch4_hi_text, font = 2) }
    if (k == 2) { ch4_area(-Inf, 60, fill = ch4_lo); ch4_area(60, Inf, fill = ch4_hi)
      text(43, .014, ch4_fmt(ch4_F(60)), col = ch4_lo_text, font = 2); text(77, .017, ch4_fmt(1 - ch4_F(60)), col = ch4_hi_text, font = 2) }
    if (k == 3) { ch4_area(-Inf, 60, fill = ch4_lo); ch4_area(60, 70, fill = ch4_hi)
      text(43, .014, ch4_fmt(ch4_F(60)), col = ch4_lo_text, font = 2); text(79, .021, ch4_fmt(ch4_F(70) - ch4_F(60)), col = ch4_hi_text, font = 2) }
    ch4_density_line()
    xs <- if (k == 3) c(60, 70) else 60
    ndc <- ch4_link_start(xs)
    ch4_cdf_panel('', ylab = if (k == 1) 'Podíl nejvýše po hranici' else '')
    if (k == 1) { ch4_column(60, list(list(0, ch4_F(60), ch4_hi)))
      text(63, .42, ch4_fmt(ch4_F(60)), col = ch4_hi_text, font = 2, adj = 0) }
    if (k == 2) { ch4_column(60, list(list(0, ch4_F(60), ch4_lo), list(ch4_F(60), 1, ch4_hi)))
      text(63, .42, ch4_fmt(ch4_F(60)), col = ch4_lo_text, font = 2, adj = 0)
      text(12, .88, paste0('1 − ', ch4_fmt(ch4_F(60)), '\n= ', ch4_fmt(1 - ch4_F(60))), col = ch4_hi_text, font = 2, adj = 0, cex = .88) }
    if (k == 3) { segments(60, ch4_F(60), 70, ch4_F(60), lty = 3, col = ch4_gray)
      ch4_column(70, list(list(0, ch4_F(60), ch4_lo), list(ch4_F(60), ch4_F(70), ch4_hi)))
      text(73, .42, ch4_fmt(ch4_F(60)), col = ch4_lo_text, font = 2, adj = 0)
      text(12, .88, paste0(ch4_fmt(ch4_F(70)), ' − ', ch4_fmt(ch4_F(60)), '\n= ', ch4_fmt(ch4_F(70) - ch4_F(60))), col = ch4_hi_text, font = 2, adj = 0, cex = .88) }
    ch4_cdf_line(); ch4_link_end(xs, ndc)
  }
}

# Sten and stanine bands: the axis ends at z = ±2.9 instead of ±3.5, so the shares of the bands and the cumulative
# shares can be larger without overlapping (z = ±2.85); the row labels move to the left margin.
slide_variants[['pasma-skoru']] <- function() {
  lim <- 2.85
  par(mfrow = c(2, 1), mar = c(5.3, 4.3, 4.5, .6), cex = .95)
  pct <- function(v) paste0(format(round(100 * v, 1), nsmall = 1, decimal.mark = ',', trim = TRUE), ' %')
  boxed <- function(x, y, label, adj = 0, cex = .8, col = '#223744') {
    w <- fl_strwidth(label, cex = cex); h <- strheight(label, cex = cex)
    x0 <- x - adj * w; rect(x0 - .05, y - h / 2 - .012, x0 + w + .05, y + h / 2 + .012, col = 'white', border = NA)
    fl_text(x0, y, label, adj = c(0, .5), cex = cex, col = col)
  }
  for (k in 1:2) {
    breaks <- if (k == 1) ch4_sten_breaks else ch4_stanine_breaks
    props <- if (k == 1) ch4_sten_proportions else ch4_stanine_proportions
    inner <- breaks[is.finite(breaks)]
    finite_breaks <- pmax(-lim, pmin(lim, breaks)); target <- if (k == 1) ch4_sten(1.2) else ch4_stanine(1.2)
    plot(NA, xlim = c(-lim, lim), ylim = c(0, .48), xlab = '', ylab = 'Hustota', bty = 'l', xaxt = 'n', yaxs = 'i', xaxs = 'i')
    title(main = if (k == 1) 'Deset stenových pásem' else 'Devět staninových pásem', line = 3.1)
    for (j in seq_len(length(breaks) - 1)) {
      v <- seq(finite_breaks[j], finite_breaks[j + 1], length.out = 150)
      polygon(c(v[1], v, tail(v, 1)), c(0, dnorm(v), 0), border = NA,
        col = if (j == target) '#F3C395' else c('#DAEBF1', '#B8DDE8')[(j %% 2) + 1])
    }
    curve(dnorm(x), from = -lim, to = lim, add = TRUE, col = ch4_blue, lwd = 2)
    abline(v = inner, col = '#667078', lty = 3)
    mids <- (head(finite_breaks, -1) + tail(finite_breaks, -1)) / 2
    axis(1, at = inner, cex.axis = .85)
    fl_mtext('*z*-skór', side = 1, line = 1.9, cex = .95)
    mtext(if (k == 1) 'Sten:' else 'Stanin:', side = 1, line = 3.9, at = -lim - .08, adj = 1, cex = .85)
    mtext(seq_along(mids), side = 1, line = 3.9, at = mids, cex = .9)
    outer_band <- !(is.finite(head(breaks, -1)) & is.finite(breaks[-1]))
    text(mids, ifelse(outer_band, .047, .021), pct(props), cex = .74, col = '#223744')
    mtext(pct(pnorm(inner)), side = 3, line = .25, at = inner, cex = .74, col = ch4_hi_text)
    mtext('Kumulativně:', side = 3, line = 1.35, at = -lim, adj = 0, cex = .76, col = ch4_hi_text)
    points(1.2, dnorm(1.2), pch = 19, col = ch4_orange)
    arrows(1.2, .36, 1.2, dnorm(1.2) + .02, length = .08, col = ch4_orange)
    boxed(1.25, .39, paste0('*z* = 1,2 → ', if (k == 1) 'sten ' else 'stanin ', target), cex = .9)
    arrows(c(-2.12, 2.12), c(.088, .088), c(-2.8, 2.8), c(.088, .088), length = .08)
    text(c(-2.45, 2.45), c(.12, .12), 'pokračuje', cex = .8)
    if (k == 1) {
      points(c(1.1, 1.4), c(.07, .07), pch = 21, bg = 'white', col = ch4_orange, cex = .9)
      boxed(-2.78, .41, 'Malé kroužky: *z* = 1,1 a 1,4', cex = .85)
      boxed(-2.78, .35, 'Oba výsledky patří do stenu 8.', cex = .85)
    }
  }
}

# Evaluate the drawing calls of the chapter script (single ch4_draw() calls and the loop over the simulations).
chapter <- parse('scripts/kapitola_04.R', encoding = 'UTF-8', keep.source = FALSE)
is_draw <- function(e) {
  txt <- paste(deparse(e), collapse = ' ')
  (is.call(e) && identical(e[[1]], as.name('ch4_draw'))) ||
    (is.call(e) && identical(e[[1]], as.name('for')) && grepl('ch4_draw(', txt, fixed = TRUE))
}
for (e in Filter(is_draw, as.list(chapter))) eval(e, globalenv())
for (name in names(slide_variants)) { slide_device(name); slide_variants[[name]](); dev.off() }

drawn <- sub('\\.svg$', '', list.files(out_dir, pattern = '\\.svg$'))
missing <- setdiff(names(slide_spec), drawn)
if (length(missing)) stop('Nevykreslené grafy: ', paste(missing, collapse = ', '))
cat('Grafy pro slidy:', length(slide_spec), 'SVG v', out_dir, '\n')
options(old_options)
