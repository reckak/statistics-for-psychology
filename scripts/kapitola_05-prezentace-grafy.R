# Graphs for the slides of the chapter 5 presentation (presentations/kapitola_05/): the chapter figures redrawn in the
# size of their place on the slide with larger labels (R98). Data, seeds, colours and helper functions come from
# scripts/kapitola_05.R, so every value agrees with the chapter; sourcing it also redraws the chapter figures
# (assets/chapter-05/plots, gitignored). Some figures are rearranged to fit the slide: the legend of the cards sits
# below the grid, the diagram from the random experiment to the distribution has larger boxes.
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_05-prezentace-grafy.R
# Output: SVG files in tmp/chapter05-presentation/img/ (converted to PNG and placed into the PPTX at the same size).
# Sizes are pixels of the 1600 x 900 slide area the graph fills (118 px per inch, 15 pt text as in chapters 3 and 10).
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_05.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter05-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- '#223744'
slide_svg <- function(name, code, w, h) {
  # svg() is the cairo device that finds the per-user STIX Two Math font; glyphs become paths, so the PNG
  # conversion does not need the font. The background is the slide colour.
  svg(file.path(out_dir, paste0(name, '.svg')), width = w / 118, height = h / 118, family = 'sans', bg = '#FAFAF7', pointsize = 15)
  fl_check_font()
  par(mar = c(4.4, 4.6, 2.8, 1), mgp = c(2.7, .8, 0), las = 1, col.axis = ink, col.lab = ink, fg = ink, col.main = ink, cex.main = 1.05)
  force(code); dev.off()
  invisible(name)
}

# Slide 6: five simulated series of guesses ---------------------------------------------------------------
slide_svg('relativni-cetnost', {
  par(mfrow = c(1, 2), mar = c(4.4, 4.9, 2.6, 2.6))
  cols <- c(ch5_blue, '#6E9FB3', '#8A6D3B', ch5_gray, '#7A4E8A')
  for (k in 1:2) {
    m <- c(50, 1000)[k]
    plot(NA, xlim = c(1, m), ylim = c(0, if (k == 1) 1 else .5), xlab = 'Počet dosavadních pokusů', ylab = 'Relativní četnost správných tipů',
         main = c('Prvních 50 pokusů', 'Celých 1 000 pokusů')[k], bty = 'l')
    abline(h = ch5_pi, lty = 2, lwd = 2.2, col = ch5_orange)
    for (j in 1:5) lines(1:m, ch5_runs[1:m, j], col = cols[j], lwd = 2, lty = j)
    axis(4, at = ch5_pi, labels = '0,25', col.axis = ch5_orange, tick = FALSE, line = -.9, font = 2)
  }
}, 1440, 540)

# Slide 8: one hundred cards, legend below the grid -------------------------------------------------------
slide_svg('karticky', {
  par(mar = c(.3, .3, 2, .3))
  plot(NA, xlim = c(-.1, 15.1), ylim = c(-.1, 10.1), axes = FALSE, xlab = '', ylab = '', asp = 1, main = 'Sto kartiček se slovy: 100 možných výsledků')
  kind <- rep(1:3, ch5_cards); fills <- c(ch5_fill, ch5_sand, ch5_pale); lab <- c('P', 'S', 'A')
  for (i in 0:99) {
    x <- i %% 10; y <- 9 - i %/% 10
    rect(x + .06, y + .06, x + .94, y + .94, col = fills[kind[i + 1]], border = '#7F929C')
    text(x + .5, y + .5, lab[kind[i + 1]], cex = .95)
  }
  rect(9.03, 9.03, 9.97, 9.97, border = ch5_orange, lwd = 3.5)
  arrows(11.05, 9.5, 10.08, 9.5, length = .1, col = ch5_orange, lwd = 2)
  text(11.15, 9.5, 'jedna kartička\n= jeden výsledek', adj = 0, cex = .95, col = ch5_orange, font = 2)
  for (k in 1:3) {
    y <- 6.9 - (k - 1) * 1.05
    rect(10.55, y - .35, 11.25, y + .35, col = fills[k], border = '#7F929C'); text(10.9, y, lab[k], cex = .95)
    text(11.45, y, c('podstatné jméno, 40', 'sloveso, 35', 'přídavné jméno, 25')[k], adj = 0, cex = .95)
  }
  text(10.55, 2.2, 'Jev „podstatné jméno“\nobsahuje 40 výsledků.', adj = 0, cex = .95, font = 2)
}, 850, 640)

# Slides 10, 14, 17: the 2 x 2 table as a mosaic ----------------------------------------------------------
mosaic_pair <- function(left, right, foot_left, foot_right, foot_lines = 1) {
  par(mfrow = c(1, 2), mar = c(1.3 + 1.25 * foot_lines, .4, 2.6, .4))
  do.call(ch5_mosaic, left); for (j in seq_along(foot_left)) fl_mtext(foot_left[j], 1, line = .5 + 1.25 * (j - 1), cex = 1)
  do.call(ch5_mosaic, right); for (j in seq_along(foot_right)) fl_mtext(foot_right[j], 1, line = .5 + 1.25 * (j - 1), cex = 1)
}
slide_svg('prunik-sjednoceni', mosaic_pair(
  list(ch5_dependent, matrix(c(TRUE, FALSE, FALSE, FALSE), 2, byrow = TRUE), 'Průnik: žena a zároveň zvýšený stres'),
  list(ch5_dependent, matrix(c(TRUE, TRUE, TRUE, FALSE), 2, byrow = TRUE), 'Sjednocení: žena nebo zvýšený stres'),
  '40 z 200, tedy 0,20', '40 + 60 + 30 = 130 z 200, tedy 0,65'), 1440, 430)
slide_svg('podmineni', mosaic_pair(
  list(ch5_dependent, matrix(c(TRUE, FALSE, TRUE, FALSE), 2, byrow = TRUE), 'Celek: všech 200 studentů'),
  list(ch5_dependent, matrix(c(TRUE, FALSE, FALSE, FALSE), 2, byrow = TRUE), 'Podmínka: jen 100 žen', dim_row = 2),
  '*P*(zvýšený stres) = 70/200 = 0,35', '*P*(zvýšený stres | žena) = 40/100 = 0,40'), 1440, 500)
slide_svg('nezavislost', mosaic_pair(
  list(ch5_independent, matrix(c(TRUE, FALSE, TRUE, FALSE), 2, byrow = TRUE), 'Nezávislost: v obou řádcích 30 %'),
  list(ch5_dependent, matrix(c(TRUE, FALSE, TRUE, FALSE), 2, byrow = TRUE), 'Závislost: 40 % a 30 %'),
  c('*P*(zvýšený stres | žena) = *P*(zvýšený stres | muž)', '= *P*(zvýšený stres) = 0,30'),
  c('*P*(zvýšený stres | žena) = 0,40', '*P*(zvýšený stres | muž) = 0,30'), foot_lines = 2), 1440, 460)

# Slide 21: tree of natural frequencies -------------------------------------------------------------------
slide_svg('strom', {
  # The labels of the lower branches stand above the leaf boxes, where there is room for them.
  par(mar = c(.3, .3, .3, .3))
  f <- ch5_screen(1000, .10)
  plot(NA, xlim = c(0, 10), ylim = c(-.1, 7), axes = FALSE, xlab = '', ylab = '')
  ch5_box(5, 6.5, 2.4, .85, '1 000 studentů', cex = 1.05)
  ch5_box(2.5, 4.6, 3, 1.05, paste0(f['present'], '\nporucha přítomna'), cex = 1.05)
  ch5_box(7.5, 4.6, 3, 1.05, paste0(f['absent'], '\nporucha nepřítomna'), cex = 1.05)
  segments(5, 6.07, 2.5, 5.13); segments(5, 6.07, 7.5, 5.13)
  text(3.3, 5.75, '0,10\n(prevalence)', cex = .95, adj = 1); text(6.7, 5.75, '0,90\n(1 − prevalence)', cex = .95, adj = 0)
  xs <- c(1.15, 3.85, 6.15, 8.85)
  labs <- c(paste0(f['tp'], '\npozitivní'), paste0(f['fn'], '\nnegativní'), paste0(f['fp'], '\npozitivní'), paste0(f['tn'], '\nnegativní'))
  branch <- c('0,95\n(senzitivita)', '0,05\n(1 − senzitivita)', '0,10\n(1 − specificita)', '0,90\n(specificita)')
  for (i in 1:4) {
    ch5_box(xs[i], 1.85, 2.05, 1.05, labs[i], fill = if (i %in% c(1, 3)) ch5_fill else 'white', lwd = if (i %in% c(1, 3)) 2.6 else 1, cex = 1.05)
    segments(c(2.5, 2.5, 7.5, 7.5)[i], 4.07, xs[i], 3.2)
    text(xs[i], 2.78, branch[i], cex = .88)
  }
  text(5, .78, 'Pozitivní výsledek má 95 + 90 = 185 studentů; poruchu z nich má 95.', cex = 1)
  text(5, .18, 'Prediktivní hodnota pozitivního testu: 95/185 = 0,514', cex = 1.05, font = 2)
}, 1000, 650)

# Slide 23: two prevalences ---------------------------------------------------------------------------------
slide_svg('dve-prevalence', {
  par(mar = c(4.2, 11.6, 2.4, 1))
  a <- ch5_screen(10000, .10); b <- ch5_screen(10000, .01)
  plot(NA, xlim = c(0, 2600), ylim = c(.35, 2.95), yaxt = 'n', xlab = 'Počet pozitivních výsledků z 10 000 testovaných', ylab = '', bty = 'l',
       main = 'Stejný test, různá prevalence')
  axis(2, at = c(2.2, 1), labels = c('Prevalence 10 %\n(poradna)', 'Prevalence 1 %\n(plošný screening)'), tick = FALSE)
  for (k in 1:2) {
    f <- list(a, b)[[k]]; y <- c(2.2, 1)[k]
    rect(0, y - .3, f['tp'], y + .3, col = ch5_blue, border = 'white'); rect(f['tp'], y - .3, f['tp'] + f['fp'], y + .3, col = ch5_sand, border = ink)
    text(f['tp'] / 2, y + .5, f['tp'], col = ch5_blue, font = 2); text(f['tp'] + f['fp'] / 2, y, f['fp'])
    text(f['tp'] + f['fp'] + 30, y, paste0('prediktivní hodnota\npozitivního testu ', ch5_num(ch5_ppv(f))), adj = 0, font = 2, xpd = NA)
  }
  legend('topright', c('správně pozitivní', 'falešně pozitivní'), fill = c(ch5_blue, ch5_sand), bty = 'n', inset = c(0, -.03))
}, 1440, 530)

# Slide 25: from the random experiment to the distribution ---------------------------------------------------
slide_svg('od-pokusu-k-rozdeleni', {
  par(mar = c(.2, .2, .2, .2))
  plot(NA, xlim = c(0, 10), ylim = c(0, 10), axes = FALSE, xlab = '', ylab = '')
  rect(.6, 9.27, 9.4, 9.9, col = ch5_pale, border = ink)
  fl_text(5, 9.585, 'Náhodný pokus: tip na dvě otázky se čtyřmi možnostmi (π = 0,25)', cex = .92, font = 2)
  arrows(5, 9.27, 5, 9.0, length = .07, col = ink)
  rect(.1, 5.5, 9.9, 8.97, border = ink, lwd = 1.3)
  text(.25, 8.74, 'Výběrový prostor: všechny výsledky', adj = 0, cex = .92, font = 2)
  text(9.75, 8.74, 'jistý jev, součet 1', adj = 1, cex = .85, col = ch5_gray)
  rect(2.72, 5.62, 7.28, 8.45, col = '#EEF6F9', border = ch5_blue, lty = 2, lwd = 1.8)
  fl_text(5, 6.55, 'Jev *A* = {*X* = 1}', cex = .9, font = 2, col = ch5_blue)
  fl_text(5, 6.05, '*P*(*A*) = 0,1875 + 0,1875 = 0,375', cex = .85, col = ch5_blue)
  xs <- c(NN = 1.4, NS = 4.0, SN = 6.0, SS = 8.6)
  calc <- c(NN = '0,75 × 0,75\n= 0,5625', NS = '0,75 × 0,25\n= 0,1875', SN = '0,25 × 0,75\n= 0,1875', SS = '0,25 × 0,25\n= 0,0625')
  for (o in names(xs)) {
    hl <- o == 'NN'
    rect(xs[o] - .92, 6.95, xs[o] + .92, 8.25, col = 'white', border = if (hl) ch5_orange else ink, lwd = if (hl) 3 else 1)
    text(xs[o], 7.98, o, cex = 1.1, font = 2)
    text(xs[o], 7.4, calc[o], cex = .8)
  }
  text(xs['NN'], 6.6, 'jeden výsledek', cex = .85, col = ch5_orange, font = 2)
  text(xs['SS'], 6.55, 'S = správně\nN = nesprávně', cex = .8, col = ch5_gray)
  vx <- c(1.4, 5, 8.6); tgt <- c(NN = 1, NS = 2, SN = 2, SS = 3)
  for (o in names(xs)) arrows(xs[o], 5.5, vx[tgt[o]], 4.42, length = .09, col = ink, lwd = 1.4)
  fl_text(2.95, 5.12, '*X*: počet správných', cex = .85, font = 2)
  fl_text(7.05, 5.12, '(náhodná proměnná)', cex = .85, col = ch5_gray)
  for (i in 1:3) { rect(vx[i] - .45, 3.8, vx[i] + .45, 4.4, col = ch5_sand, border = ink); text(vx[i], 4.1, i - 1, cex = 1.15, font = 2) }
  text(3.2, 4.1, 'hodnoty', cex = .8, font = 3, col = ch5_gray); text(6.8, 4.1, 'hodnoty', cex = .8, font = 3, col = ch5_gray)
  fl_text(.25, 3.4, 'Rozdělení pravděpodobnosti *X*', adj = 0, cex = .92, font = 2)
  text(9.75, 3.4, 'součet 1', adj = 1, cex = .85, col = ch5_gray)
  segments(.2, .55, 9.8, .55, col = ink)
  h <- ch5_two_dist * 3.4
  lab <- c('*P*(*X* = 0) = 0,5625', '*P*(*X* = 1) = 0,375', '*P*(*X* = 2) = 0,0625')
  for (i in 1:3) {
    rect(vx[i] - .5, .55, vx[i] + .5, .55 + h[i], col = if (i == 2) ch5_fill else ch5_pale, border = ink, lwd = if (i == 2) 2.2 else 1)
    fl_text(vx[i], .55 + h[i] + .25, lab[i], cex = .85, font = if (i == 2) 2 else 1)
    fl_text(vx[i], .25, paste0('*X* = ', i - 1), cex = .85)
  }
}, 900, 800)

# Slide 26: model and data ----------------------------------------------------------------------------------
slide_svg('rozdeleni-model-data', {
  par(mfrow = c(1, 2), mar = c(4.4, 4.9, 2.6, .8))
  k <- 0:ch5_n; p <- dbinom(k, ch5_n, ch5_pi); obs <- as.numeric(table(factor(ch5_sim_hadani, levels = k))) / length(ch5_sim_hadani)
  plot(k, p, type = 'h', lwd = 16, lend = 1, col = ch5_blue, xlim = c(-.5, 5.5), ylim = c(0, .5), xlab = 'Počet správných tipů z pěti', ylab = 'Pravděpodobnost',
       main = 'Model: rozdělení pravděpodobnosti', bty = 'l')
  text(k, p + .035, ch5_num(p), cex = .95)
  plot(k, obs, type = 'h', lwd = 16, lend = 1, col = ch5_gray, xlim = c(-.5, 5.5), ylim = c(0, .5), xlab = 'Počet správných tipů z pěti', ylab = 'Relativní četnost',
       main = 'Data: 40 simulovaných studentů', bty = 'l')
  text(k, obs + .035, ch5_num(obs), cex = .95)
}, 1440, 530)

# Slide 28: ten combinations --------------------------------------------------------------------------------
slide_svg('kombinace', {
  par(mar = c(.4, .4, 2, .4))
  cmb <- combn(5, 2)
  plot(NA, xlim = c(-.6, 12.4), ylim = c(-.35, 5.6), axes = FALSE, xlab = '', ylab = '', main = 'Deset způsobů, jak mít právě 2 z 5 tipů správně')
  for (j in 1:10) {
    x0 <- ((j - 1) %/% 5) * 6.6; y <- 5 - (j - 1) %% 5
    text(x0 - .1, y, paste0(j, '.'), adj = 1)
    for (q in 1:5) {
      hit <- q %in% cmb[, j]
      symbols(x0 + q * .95, y, circles = .37, inches = FALSE, add = TRUE, bg = if (hit) ch5_blue else 'white', fg = ink)
      text(x0 + q * .95, y, if (hit) 'S' else 'N', cex = .95, col = if (hit) 'white' else ink, font = 2)
    }
  }
  text(6, -.2, 'S = správně, N = nesprávně; kroužky = otázky 1 až 5', cex = .95)
}, 900, 560)

# Slide 30: shape of the binomial distribution --------------------------------------------------------------
slide_svg('binomicke-tvar', {
  par(mfrow = c(2, 2), mar = c(4.2, 4.7, 2.4, .6)); par(cex = 1)
  ch5_bars(5, .25, '*n* = 5, π = 0,25', ylim = c(0, .45), lwd = 14)
  ch5_bars(20, .25, '*n* = 20, π = 0,25', ylim = c(0, .45), lwd = 6)
  ch5_bars(20, .5, '*n* = 20, π = 0,50', ylim = c(0, .45), lwd = 6)
  ch5_bars(20, .9, '*n* = 20, π = 0,90', ylim = c(0, .45), lwd = 6)
}, 920, 720)

# Slide 31: exactly, at most, at least ----------------------------------------------------------------------
slide_svg('binom-oblasti', {
  par(mfrow = c(1, 3), mar = c(4.3, 4.8, 2.4, .6)); par(cex = 1)
  ch5_bars(20, .25, 'Právě 5', highlight = 5, ylim = c(0, .24), lwd = 7); text(14, .2, ch5_num(dbinom(5, 20, .25)), cex = 1.15, col = ch5_orange, font = 2)
  ch5_bars(20, .25, 'Nejvýše 5', highlight = 0:5, ylim = c(0, .24), lwd = 7); text(14, .2, ch5_num(pbinom(5, 20, .25)), cex = 1.15, col = ch5_orange, font = 2)
  ch5_bars(20, .25, 'Alespoň 10', highlight = 10:20, ylim = c(0, .24), lwd = 7); text(14, .2, ch5_num(1 - pbinom(9, 20, .25)), cex = 1.15, col = ch5_orange, font = 2)
}, 1440, 470)

# Slide 34: normal approximation ----------------------------------------------------------------------------
slide_svg('aproximace', {
  par(mfrow = c(1, 2), mar = c(4.4, 4.9, 2.6, .8))
  ch5_bars(20, .05, '*n* = 20, π = 0,05: podmínka nesplněna', xlim = c(-3, 8), ylim = c(0, .45), lwd = 14)
  curve(dnorm(x, 20 * .05, sqrt(20 * .05 * .95)), from = -3, to = 8, add = TRUE, col = ch5_blue, lwd = 2.5, lty = 2, n = 400)
  abline(v = 0, lty = 3, col = ch5_gray, lwd = 1.5); text(-3.1, .45, 'záporný počet\nnení možný', adj = c(0, 1), cex = .9, col = ch5_gray)
  ch5_bars(200, .6, '*n* = 200, π = 0,60: podmínka splněna', highlight = 135:200, xlim = c(95, 145), ylim = c(0, .066), lwd = 4)
  curve(dnorm(x, 200 * .6, sqrt(200 * .6 * .4)), from = 95, to = 145, add = TRUE, col = ch5_blue, lwd = 2.5, lty = 2, n = 400)
  text(139.5, .028, '135\na více', cex = 1, col = ch5_orange, font = 2)
  legend('topleft', c('binomické pravděpodobnosti', 'normální křivka'), lty = c(1, 2), lwd = c(5, 2.5), col = c('#A9BAC3', ch5_blue), bty = 'n', cex = .9)
}, 1440, 510)

options(OutDec = '.')
cat('SVG files:', length(list.files(out_dir, '[.]svg$')), 'in', out_dir, '\n')
options(old_options)
