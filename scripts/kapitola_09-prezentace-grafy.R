# Graphs for the slides of the chapter 9 presentation (presentations/kapitola_09/): one graph per slide, redrawn
# in a slide format with larger labels (R98) and statistical symbols in the math font (R89). Data, seeds and
# calculations come from scripts/kapitola_09.R, so every value agrees with the chapter; sourcing it also redraws
# the chapter figures (assets/chapter-09/plots, gitignored). Three figures re-run the chapter's own drawing code
# at the slide size (Wald and Wilson intervals, tea choice, chi-square distributions); six are redrawn for the
# slide: the coverage of the Wald and Wilson intervals as one row, the construction of the Newcombe interval with
# short panel titles, one proportion three ways as two panels (exact binomial distribution with the normal curve,
# right tail of the chi-square distribution), the row proportions of the coping table with the legend above the
# bars, the ten tables of Fisher's test with a shorter title and the Daniels intervals with two-line labels.
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_09-prezentace-grafy.R
# Output: SVG files in tmp/chapter09-presentation/img/ (converted to PNG and embedded into the PPTX).
# Every graph is drawn at 15 pt and placed on the 16.67 x 9.375 in slide at 1.25 times its size, so the
# labels read at about 17 pt; the sizes below are the slide areas divided by 1.25.
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_09.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter09-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
slide_bg <- '#FAFAF7'

slide_svg <- function(name, code, w, h) {
  # svg() is the cairo device that finds the per-user STIX Two Math font; glyphs become paths, so the
  # PNG conversion does not need the font. The par() settings are those of ch9_draw() in the chapter script.
  svg(file.path(out_dir, paste0(name, '.svg')), width = w, height = h, family = 'sans', bg = slide_bg, pointsize = 15)
  fl_check_font()
  par(mar = c(4.5, 4.5, 2.6, .8), mgp = c(2.7, .7, 0), las = 1, col.axis = ch9_ink, col.lab = ch9_ink, fg = ch9_ink, cex = .9)
  force(code); dev.off()
  invisible(name)
}
# The drawing code of a chapter figure: the second argument of its ch9_draw() call in scripts/kapitola_09.R.
chapter_code <- local({
  ex <- parse('scripts/kapitola_09.R', encoding = 'UTF-8', keep.source = FALSE)
  draws <- Filter(function(e) is.call(e) && identical(e[[1]], as.name('ch9_draw')), as.list(ex))
  names(draws) <- vapply(draws, function(e) as.character(e[[2]]), '')
  function(name) draws[[name]][[3]]
})
chapter_svg <- function(name, w, h) slide_svg(name, eval(chapter_code(name), globalenv()), w, h)

# Slide 7: Wald and Wilson intervals for 10 of 20 and 0 of 15 (chapter figure, wider and lower).
chapter_svg('wald-wilson', 11.2, 4.0)
# Slide 13: observed and expected counts of the tea choice.
chapter_svg('pozice', 8.4, 5.0)
# Slide 15: chi-square distributions and the simulated statistic.
chapter_svg('chi-kvadrat', 11.2, 4.75)

# Slide 8: exact coverage of the Wald and Wilson intervals, upper row of the chapter figure only.
slide_svg('pokryti-wald-wilson', {
  par(mfrow = c(1, 4), mar = c(4.2, 4.4, 2.4, .5), cex = .9)
  for (n in ch9_cover_n) {
    m <- ch9_cover_res[[as.character(n)]]
    plot(NA, xlim = c(0, 1), ylim = c(.4, 1), xlab = '', ylab = if (n == 10) 'Skutečné pokrytí' else '', main = '', bty = 'l', xaxt = 'n')
    axis(1, at = seq(0, 1, .25), labels = c('0', '', '0,5', '', '1'))
    fl_title(main = paste0('*n* = ', n), xlab = 'Populační podíl π')
    lines(ch9_cover_pi, m[, 'wald'], col = ch9_orange, lwd = 1.6); lines(ch9_cover_pi, m[, 'wilson'], col = ch9_blue, lwd = 1.6)
    abline(h = .95, lty = 2, col = ch9_ink)
    # In the largest sample the curves stay near the top, so the legend fits below them.
    if (n == 100) legend(x = .5, y = .42, c('Waldův interval', 'Wilsonův interval', 'slibovaných 95 %'), col = c(ch9_orange, ch9_blue, ch9_ink),
                         lty = c(1, 1, 2), lwd = c(2.2, 2.2, 1.2), bty = 'n', cex = .85, xjust = .5, yjust = 0, seg.len = 1.4,
                         x.intersp = .5, xpd = NA)
  }
}, 11.2, 4.0)

# Slide 10: construction of the Newcombe interval; three parts below each other with short titles.
slide_svg('newcombe-konstrukce', {
  w <- ch9_stres_w; r <- ch9_stres_two; p1 <- .40; p2 <- .30
  dl <- c(p1 - w[['zeny', 'dolni']], w[['muzi', 'horni']] - p2); du <- c(w[['zeny', 'horni']] - p1, p2 - w[['muzi', 'dolni']])
  layout(matrix(c(1, 1, 2, 3, 4, 4), 3, byrow = TRUE), heights = c(1.2, 1.5, 1.05))
  par(mar = c(3.6, 5.6, 2.4, .6), cex = .9)
  plot(NA, xlim = c(.18, .53), ylim = c(.5, 2.75), yaxt = 'n', xlab = '', ylab = '', bty = 'l', main = '1. Wilsonovy intervaly: od podílu k příslušné mezi', cex.main = .95)
  mtext('Podíl se zvýšeným stresem', side = 1, line = 2.3, cex = .85)
  fl_axis(2, at = 2:1, labels = c('ženy', 'muži'), tick = FALSE)
  segments(w[['zeny', 'dolni']], 2, p1, 2, lwd = 9, col = ch9_orange, lend = 1); segments(p1, 2, w[['zeny', 'horni']], 2, lwd = 9, col = ch9_blue, lend = 1)
  segments(w[['muzi', 'dolni']], 1, p2, 1, lwd = 9, col = ch9_blue, lend = 1); segments(p2, 1, w[['muzi', 'horni']], 1, lwd = 9, col = ch9_orange, lend = 1)
  points(c(p1, p2), 2:1, pch = 21, bg = 'white', col = ch9_ink, cex = 1.6)
  text(c((w[['zeny', 'dolni']] + p1) / 2, (p2 + w[['muzi', 'horni']]) / 2), c(2.4, 1.4), ch9_num(dl, 3), col = ch9_orange, font = 2)
  text(c((p1 + w[['zeny', 'horni']]) / 2, (w[['muzi', 'dolni']] + p2) / 2), c(2.4, 1.4), ch9_num(du, 3), col = ch9_blue, font = 2)
  pyth <- function(a, b, col, main) {
    par(mar = c(.3, .3, 2.2, .3))
    plot(NA, xlim = c(-b - .01, a + b + .01), ylim = c(-a - .005, a + b + .005), asp = 1, axes = FALSE, xlab = '', ylab = '', main = main, cex.main = .95)
    polygon(c(0, a, a, 0), c(0, 0, -a, -a), col = adjustcolor(col, .22), border = col)
    polygon(c(0, 0, -b, -b), c(0, b, b, 0), col = adjustcolor(col, .22), border = col)
    polygon(c(a, 0, b, a + b), c(0, b, a + b, a), col = adjustcolor(col, .5), border = col)
    polygon(c(0, a, 0), c(0, 0, b), col = 'white', border = ch9_ink, lwd = 1.6)
    text(a / 2, -a / 2, paste0(ch9_num(a, 3), '²'), cex = .9)
    text(-b / 2, b / 2, paste0(ch9_num(b, 3), '²'), cex = .9)
    text((a + b) / 2, (a + b) / 2, paste0('součet\n', ch9_num(a^2 + b^2, 4), '\nstrana\n', ch9_num(sqrt(a^2 + b^2), 3)), cex = .9, font = 2)
  }
  pyth(dl[1], dl[2], ch9_orange, '2a. Dolní mez')
  pyth(du[1], du[2], ch9_blue, '2b. Horní mez')
  par(mar = c(3.6, 5.6, 2.4, .6))
  plot(NA, xlim = c(-.08, .3), ylim = c(.6, 2.05), yaxt = 'n', xlab = '', ylab = '', bty = 'l', main = '3. Interval pro rozdíl ženy − muži', cex.main = .95, xaxt = 'n')
  at <- seq(-.05, .25, .1); axis(1, at = at, labels = ch9_num(at, 2)); mtext('Rozdíl podílů', side = 1, line = 2.3, cex = .85)
  segments(0, .6, 0, 1.12, lty = 2, col = ch9_gray)  # zero difference, kept below the labels
  segments(r[['dolni']], 1, r[['rozdil']], 1, lwd = 9, col = ch9_orange, lend = 1); segments(r[['rozdil']], 1, r[['horni']], 1, lwd = 9, col = ch9_blue, lend = 1)
  points(r[['rozdil']], 1, pch = 21, bg = 'white', col = ch9_ink, cex = 1.6)
  # Each label starts above the end of the interval it computes and runs towards the centre.
  text(r[['dolni']], 1.6, paste0('0,10 − ', ch9_num(sqrt(sum(dl^2)), 3), '\n= ', ch9_num(r[['dolni']], 3)), col = ch9_orange, font = 2, adj = c(0, .5))
  text(r[['horni']], 1.6, paste0('0,10 + ', ch9_num(sqrt(sum(du^2)), 3), '\n= ', ch9_num(r[['horni']], 3)), col = ch9_blue, font = 2, adj = c(1, .5))
}, 6.3, 7.2)

# Slide 16: one proportion three ways. Left: exact binomial distribution with the normal curve and one horizontal
# axis in three units (parts 1 and 2 of the chapter figure in one panel); right: right tail of the chi-square
# distribution with one degree of freedom (part 4). Part 3 (the squared z of the bars) is explained in the notes.
slide_svg('podil-tri-rozdeleni', {
  ex <- ch9_t20_ex; n <- 20; mu <- 5; sdv <- sqrt(3.75); k <- 10; q <- ch9_t20_score[['z']]^2; crit <- qchisq(.95, 1)
  layout(matrix(1:2, 1), widths = c(1.62, 1))
  x <- 0:15; pr <- ex$pr[x + 1]; less <- ex$less[x + 1]; xl <- c(-2.9, 15.6); xx <- seq(xl[1], xl[2], length.out = 500)
  cols <- ifelse(x == k, ch9_orange, ifelse(less, adjustcolor(ch9_orange, .4), ch9_pale))
  par(mar = c(8.9, 4.6, 2.4, .6), cex = .9)
  plot(NA, xlim = xl, ylim = c(0, .238), xaxs = 'i', xaxt = 'n', xlab = '', ylab = '', main = 'Přesně: binomické rozdělení; přibližně: normální křivka', bty = 'l', cex.main = .95)
  rect(x - .4, 0, x + .4, pr, col = cols, border = ch9_ink)
  for (s in list(seq(xl[1], 2 * mu - k, length.out = 80), seq(k, xl[2], length.out = 120)))
    polygon(c(s, rev(s)), c(dnorm(s, mu, sdv), rep(0, length(s))), col = adjustcolor(ch9_blue, .5), border = NA)
  lines(xx, dnorm(xx, mu, sdv), lwd = 2.2, col = ch9_blue)
  title(ylab = 'Pravděpodobnost', line = 3.4)
  # One horizontal axis in three units: count of correct answers, proportion p and statistic z.
  at <- c(0, 5, 10, 15)
  axis(1, at = 0:15, labels = FALSE, tcl = -.25); axis(1, at = at, mgp = c(2.7, .5, 0)); mtext('počet správných odpovědí', side = 1, line = 1.6, cex = .8, adj = 1)
  axis(1, at = at, labels = ch9_num(at / n), line = 3.0, mgp = c(2.7, .5, 0)); fl_mtext('podíl *p*', side = 1, line = 4.6, cex = .8, adj = 1)
  axis(1, at = at, labels = ch9_num((at - mu) / sdv), line = 6.0, mgp = c(2.7, .5, 0)); fl_mtext('statistika *z*', side = 1, line = 7.6, cex = .8, adj = 1)
  text(xl[2] - .2, .2, paste0('součet oranžových sloupců:\n', ch9_num(ex$p, 3), ' (přesně)'), adj = 1, font = 2, col = ch9_orange, cex = .95)
  text(xl[2] - .2, .135, paste0('plocha modrých chvostů:\n', ch9_num(ch9_t20_score[['p']], 4), ' (přibližně)'), adj = 1, font = 2, col = ch9_blue, cex = .95)
  text(10.35, .03, '10 z 20', col = ch9_orange, font = 2, cex = .9, adj = c(0, .5))
  text(0, pr[x == 0] + .016, '0', col = ch9_orange, font = 2, cex = .9)
  # Right: chi-square distribution with one degree of freedom, right tail.
  xr <- c(2.5, 12); xc <- seq(.15, xr[2], length.out = 500)
  par(mar = c(8.9, 4.2, 2.4, .6))
  plot(NA, xlim = xr, ylim = c(0, .09), xaxs = 'i', yaxs = 'i', xlab = '', ylab = '', main = '', bty = 'l')
  fl_title(main = 'Po umocnění: χ² s 1 stupněm volnosti', cex.main = .95); title(ylab = 'Hustota', line = 3.2)
  fl_mtext('hodnota χ² = *z*²', side = 1, line = 2.3, cex = .8)
  s <- seq(crit, xr[2], length.out = 200); polygon(c(s, rev(s)), c(dchisq(s, 1), rep(0, 200)), col = adjustcolor(ch9_orange, .3), border = NA)
  s <- seq(q, xr[2], length.out = 200); polygon(c(s, rev(s)), c(dchisq(s, 1), rep(0, 200)), col = ch9_orange, border = NA)
  lines(xc, dchisq(xc, 1), lwd = 2.2, col = ch9_blue)
  segments(crit, 0, crit, .062, lty = 3, col = ch9_ink); text(crit + .1, .07, '1,96² = 3,84\n(5 % napravo)', cex = .85, adj = c(0, .5))
  arrows(q, .03, q, .009, length = .08, col = ch9_orange, lwd = 1.8)
  fl_text(q, .036, paste0('2,58² = ', ch9_num(q)), cex = .85, col = ch9_orange, font = 2)
  text(9.4, .052, paste0('plocha napravo\nod ', ch9_num(q), ':\n', ch9_num(ch9_t20_score[['p']], 4)), col = ch9_orange, font = 2, cex = .9)
}, 11.2, 4.4)

# Slide 18: row proportions of the coping table; legend in two columns above the bars so that it does not cover them.
slide_svg('zvladani', {
  par(mar = c(2.6, 4.6, 4.4, .6), cex = .9)
  m <- t(ch9_zvl_tab$radkove); celkem <- colSums(ch9_zvl) / sum(ch9_zvl)
  b <- barplot(m, beside = TRUE, ylim = c(0, .52), col = c(ch9_blue, ch9_mute, ch9_orange), border = ch9_ink, ylab = '',
               names.arg = rep('', 3), main = '')
  title(ylab = 'Řádkový podíl', line = 3.2)
  fl_axis(1, at = colMeans(b), labels = c('mladí (*n* = 55)', 'dospělí (*n* = 80)', 'senioři (*n* = 55)'), tick = FALSE, mgp = c(2.7, .5, 0))
  for (j in 1:3) segments(b[j, ] - .45, celkem[j], b[j, ] + .45, celkem[j], lty = 2, lwd = 1.8, col = ch9_ink)
  # Value labels on a background patch, so that a dashed line passing behind a label does not cross its digits.
  lab <- ch9_num(m, 2); wl <- strwidth(lab, cex = .85); hl <- strheight('0', cex = .85)
  rect(b - wl / 2 - .04, m + .022 - .6 * hl, b + wl / 2 + .04, m + .022 + .6 * hl, col = slide_bg, border = NA)
  text(b, m + .022, lab, cex = .85)
  par(xpd = NA)
  # Legend in two columns; the fourth entry gets a dashed line in place of the fill box.
  xi <- .6; lg <- legend(x = mean(range(b)), y = .535, c(colnames(ch9_zvl), 'podíl v celém výběru'), fill = c(ch9_blue, ch9_mute, ch9_orange, NA),
                         border = c(ch9_ink, ch9_ink, ch9_ink, NA), bty = 'n', cex = .9, ncol = 2, xjust = .5, yjust = 0, x.intersp = xi)
  xc <- .9 * par('cex') * xinch(par('cin')[1])
  segments(lg$text$x[4] - (xi + 1.4) * xc, lg$text$y[4], lg$text$x[4] - (xi - .1) * xc, lg$text$y[4], lty = 2, lwd = 1.8, col = ch9_ink)
}, 7.5, 3.75)

# Slide 22: the ten possible tables of Fisher's test (chapter figure with a shorter title and more room for the legend).
slide_svg('fisher-tabulky', {
  par(mar = c(.4, 7.2, 3.4, .6)); fi <- ch9_pilot_fisher; a <- fi$a; pr <- fi$pr
  plot(NA, xlim = c(.5, 10.5), ylim = c(-.155, .45), axes = FALSE, xlab = '', ylab = '', main = 'Deset možných tabulek se stejnými okrajovými součty', cex.main = .95)
  # One line on the layout of the small tables, in place of a tiny label under each of them.
  mtext('Malé tabulky: řádky intervence a kontrola, sloupce zlepšení a bez zlepšení', side = 3, line = .25, cex = .85)
  axis(2, at = seq(0, .3, by = .1), labels = ch9_num(seq(0, .3, by = .1), 1)); mtext('Pravděpodobnost tabulky', side = 2, line = 3.4, at = .17, las = 0, cex = .85)
  less <- pr <= fi$pobs * (1 + 1e-7)
  rect(a - .38, 0, a + .38, pr, col = ifelse(a == ch9_pilot[1, 1], ch9_orange, ifelse(less, adjustcolor(ch9_orange, .4), ch9_pale)), border = ch9_ink)
  segments(.55, fi$pobs, 10.45, fi$pobs, lty = 2, col = ch9_orange); text(a, pr + .016, ifelse(pr < .0005, '< 0,001', ch9_num(pr, 3)), cex = .8)
  for (k in a) { ob <- k == ch9_pilot[1, 1]
    rect(k - .38, -.15, k + .38, -.03, col = if (ob) ch9_sand else 'white', border = if (ob) ch9_orange else ch9_gray, lwd = if (ob) 2 else 1)
    segments(k, -.15, k, -.03, col = ch9_mute); segments(k - .38, -.09, k + .38, -.09, col = ch9_mute)
    text(c(k - .19, k + .19, k - .19, k + .19), c(-.06, -.06, -.12, -.12), c(k, 10 - k, 11 - k, k - 1), cex = .9, font = if (ob) 2 else 1) }
  mtext(c('intervence', 'kontrola'), side = 2, at = c(-.06, -.12), las = 1, line = .4, cex = .8)
  text(8, .12, 'pozorovaná\ntabulka', cex = .85, col = ch9_orange, font = 2)
  legend(x = .5, y = .455, c('pozorovaná tabulka', 'stejně nebo méně pravděpodobná než pozorovaná', 'pravděpodobnější než pozorovaná'),
         fill = c(ch9_orange, adjustcolor(ch9_orange, .4), ch9_pale), border = ch9_ink, bty = 'n', cex = .85)
  fl_text(10.45, .42, paste0('*p*-hodnota = součet oranžových sloupců = ', ch9_num(fi$p, 3)), adj = 1, cex = .9, font = 2)
}, 11.2, 4.7)

# Slide 23: Daniels, two proportions and their difference (titles in two lines, short category labels).
slide_svg('daniels', {
  layout(matrix(1:2, 1), widths = c(1.35, 1)); par(mar = c(4.6, 4.7, 3.8, .8), cex = .9)
  w <- ch9_dan_w
  plot(NA, xlim = c(.5, 2.5), ylim = c(0, .55), xaxt = 'n', xlab = '', ylab = '', main = 'Dva podíly\n(95% Wilsonovy intervaly)', bty = 'l', cex.main = 1)
  title(ylab = 'Podíl žen s tématem sebeobjektivizace', line = 3.2)
  fl_axis(1, at = 1:2, labels = c('sexualizované\nfotografie (*n* = 140)', 'sportovní\nfotografie (*n* = 117)'), tick = FALSE, mgp = c(2.7, .4, 0))
  segments(1:2, w[, 'dolni'], 1:2, w[, 'horni'], lwd = 3.5, col = c(ch9_orange, ch9_blue)); points(1:2, w[, 'p'], pch = 21, bg = 'white', col = ch9_ink, cex = 1.6)
  text(1:2 + .12, w[, 'p'], ch9_num(w[, 'p'], 3), adj = 0, cex = .95)
  r <- ch9_dan_two
  plot(NA, xlim = c(.5, 1.7), ylim = c(-.05, .4), xaxt = 'n', xlab = '', ylab = '', main = 'Rozdíl podílů\n(95% Newcombův interval)', bty = 'l', cex.main = 1)
  title(ylab = 'Rozdíl podílů', line = 3.2)
  abline(h = 0, lty = 2, col = ch9_gray); segments(1, r['dolni'], 1, r['horni'], lwd = 3.5, col = ch9_ink); points(1, r['rozdil'], pch = 21, bg = 'white', col = ch9_ink, cex = 1.6)
  text(1.1, r['rozdil'], paste0(ch9_num(r['rozdil'], 3), '\n(', ch9_num(r['dolni'], 3), '; ', ch9_num(r['horni'], 3), ')'), adj = 0, cex = .95)
}, 9.2, 4.25)

options(old_options)
cat('Slide graphs written to', out_dir, '\n')
