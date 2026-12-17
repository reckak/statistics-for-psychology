# Graphs for the slides of the chapter 3 presentation (presentations/kapitola_03/): one graph per slide, redrawn in a
# slide format with larger labels (R98). Data, seeds and calculations come from scripts/kapitola_03.R, so every value
# agrees with the chapter; sourcing it also redraws the chapter figures (assets/chapter-03/plots, gitignored). The
# multi-panel figures of the chapter are split or rearranged to fit the slide: deviations and squares are separate
# graphs, the three centre models and the shape models are drawn side by side, the boxplot keeps its vertical form.
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_03-prezentace-grafy.R
# Output: SVG files in tmp/chapter03-presentation/img/ (converted to PNG and embedded into the PPTX by the generator).
# Sizes are pixels of the 1600 x 900 slide area the graph fills (118 px per inch, 15 pt text as in chapter 10).
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_03.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter03-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- '#223744'; teal <- '#267888'; orange <- '#B16A26'; purple <- '#72549B'; violet <- '#8055A0'; grey <- '#667078'
brown <- '#8A4D17'; pale <- '#E7EFF4'; light <- '#70AABB'
num <- function(x, d = 2) ch3_num(x, d)
slide_svg <- function(name, code, w, h) {
  # svg() is the cairo device that finds the per-user STIX Two Math font; glyphs become paths, so the PNG
  # conversion (tmp/chapter03-presentation/svg2png.cjs) does not need the font.
  svg(file.path(out_dir, paste0(name, '.svg')), width = w / 118, height = h / 118, family = 'sans', bg = '#FAFAF7', pointsize = 15)
  fl_check_font()
  par(mar = c(4.4, 4.6, 2.8, 1), mgp = c(2.7, .8, 0), las = 1, col.axis = ink, col.lab = ink, fg = ink, col.main = ink, cex.main = 1.05)
  force(code); dev.off()
  invisible(name)
}
dots <- function(x, cex = 2.4) points(x, ave(x, x, FUN = seq_along), pch = 21, bg = teal, col = 'white', cex = cex, lwd = 1.5)

# 1. Centre ---------------------------------------------------------------------------------------------
slide_svg('stejny-prumer', {
  par(mfrow = c(2, 1), mar = c(4.2, 1.5, 2.6, 1.5))
  for (x in list(c(5, 6, 6, 6, 7), c(2, 4, 6, 8, 10))) {
    plot(NA, xlim = c(1, 11), ylim = c(.6, 3.6), xlab = 'Doba dokončení úlohy (minuty)', ylab = '', axes = FALSE)
    axis(1, at = 1:11); abline(v = 6, col = orange, lty = 2, lwd = 2.5); dots(x)
    title(main = paste0('Průměr 6 min; směrodatná odchylka ', num(sd(x)), ' min'))
  }
}, 854, 675)
slide_svg('odlehle-a-stred', {
  par(mfrow = c(2, 1), mar = c(4.2, 1.5, 2.6, 1.5))
  for (x in list(ch3_x, c(4, 5, 5, 6, 30))) {
    plot(NA, xlim = c(0, 32), ylim = c(.6, 3.3), xlab = 'Doba dokončení úlohy (minuty)', ylab = '', axes = FALSE)
    axis(1, at = seq(0, 30, 5))
    abline(v = mean(x), col = orange, lwd = 3); abline(v = median(x), col = teal, lty = 2, lwd = 3); dots(x)
    text(mean(x), 3, paste0('průměr ', mean(x)), pos = 4, offset = .4, col = orange, font = 2)
    text(median(x), 3, paste0('medián ', median(x)), pos = 2, offset = .4, col = teal, font = 2)
    title(main = paste0('Průměr ', mean(x), ' min; medián ', median(x), ' min'))
  }
}, 854, 675)
# Three continuous models on a 0-100 scale (scripts/kapitola_03.R: symmetric beta and two mirrored betas) side by side.
slide_svg('stred-a-tvar', {
  par(mfrow = c(1, 3), mar = c(6.9, 1.2, 2.4, 1.2), mgp = c(2, .6, 0)); par(cex = 1)
  cols <- c(orange, teal, purple); grid <- seq(0, 100, length.out = 1001)
  # y coordinate of a margin line below the axis (user units of the current panel)
  below <- function(l) par('usr')[3] - l * par('mai')[1] / par('mar')[1] * diff(par('usr')[3:4]) / par('pin')[2]
  for (j in 1:3) {
    model <- ch3_centre_models[j, ]; f <- function(v) dbeta(v / 100, model$a, model$b) / 100
    plot(grid, f(grid), type = 'n', xlim = c(0, 100), ylim = c(0, .03), axes = FALSE, xlab = '', ylab = '', xaxs = 'i', yaxs = 'i',
         main = c('Souměrné rozdělení', 'Zešikmené doleva', 'Zešikmené doprava')[j])
    polygon(c(grid, 100, 0), c(f(grid), 0, 0), col = pale, border = NA)
    axis(1, at = seq(0, 100, 20)); lines(grid, f(grid), col = '#315D80', lwd = 2.5)
    mtext('Skór (body)', side = 1, line = 5.6)
    if (j == 1) {
      segments(50, 0, 50, f(50), col = ink, lwd = 2.5)
      text(50, below(2.9), 'Průměr = medián = modus = 50', xpd = NA, font = 2)
    } else {
      centres <- as.numeric(model[c('mean', 'median', 'mode')]); o <- order(centres)
      label_x <- if (j == 2) c(45, 70, 93) else c(7, 30, 55)
      for (k in 1:3) {
        i <- o[k]; at <- centres[i]
        segments(at, 0, at, f(at), col = cols[i], lty = i, lwd = 2.5)
        segments(at, below(1.8), label_x[k], below(2.3), xpd = NA, col = cols[i], lwd = 1.5)
        text(label_x[k], below(2.4), paste0(c('Průměr', 'Medián', 'Modus')[i], '\n', num(at, 1)), adj = c(.5, 1), xpd = NA, col = cols[i], font = 2)
      }
    }
  }
}, 1424, 520)
slide_svg('vazeny-prumer', {
  par(mar = c(0, 0, 0, 0)); plot.new(); plot.window(xlim = c(0, 10), ylim = c(0, 7.8), xaxs = 'i', yaxs = 'i')
  rect(.3, 5.3, 4.6, 7.5, col = '#E5F1F3', border = teal, lwd = 2)
  rect(5.4, 5.3, 9.7, 7.5, col = '#FAECDD', border = orange, lwd = 2)
  text(2.45, 6.4, '10 lidí × průměr 4 min\ncelkový čas 40 min', cex = 1.1)
  text(7.55, 6.4, '30 lidí × průměr 8 min\ncelkový čas 240 min', cex = 1.1)
  arrows(c(2.45, 7.55), 5.2, c(4.3, 5.7), 4.35, length = .12, lwd = 1.5)
  text(5, 3.85, '(40 + 240) min / (10 + 30) lidí = 7 min', font = 2, cex = 1.1)
  segments(1, 2.1, 9, 2.1, col = ink, lwd = 1.5)
  points(c(1, 9), c(2.1, 2.1), pch = 19, col = c(teal, orange), cex = 2.2); points(7, 2.1, pch = 18, cex = 3.2, col = ink)
  text(c(1, 7, 9), 1.3, c('4 min', '7 min\nspolečný průměr', '8 min'))
  text(5, .35, 'Větší skupina má při průměrování všech lidí větší váhu.')
}, 854, 675)

# 2. Quantiles -----------------------------------------------------------------------------------------
slide_svg('kvantil-interpolace', {
  par(mfrow = c(2, 1), mar = c(4.1, 4.2, 2.4, 1), mgp = c(2.5, .7, 0))
  plot(100 * ch3_interpolation_levels, ch3_interpolation, type = 'o', pch = 21, bg = teal, col = teal, lwd = 2, cex = 1.5,
       xaxt = 'n', yaxt = 'n', bty = 'l', xlab = 'Přiřazená úroveň kvantilu (%)', ylab = 'Doba (min)', xlim = c(0, 100), ylim = c(3, 23),
       main = 'Jedenáct časů, kroky po 10 procentních bodech')
  axis(1, at = seq(0, 100, 10)); axis(2, at = c(4, 8, 12, 16, 20))
  rect(10, 5, 20, 7, border = orange, lwd = 2.5)
  arrows(33, 5.6, 21.5, 6, length = .1, col = orange, lwd = 1.5); text(34, 5.6, 'detail dole', adj = 0, col = brown, font = 2)
  plot(c(10, 20), c(5, 7), type = 'o', pch = 21, bg = teal, col = teal, lwd = 2, cex = 1.7, xaxt = 'n', yaxt = 'n', bty = 'l',
       xlim = c(8.2, 21), ylim = c(4.75, 7.6), xlab = 'Přiřazená úroveň kvantilu (%)', ylab = 'Doba (min)',
       main = 'Detail: 17. percentil leží 0,7 cesty od 5 k 7')
  axis(1, at = c(10, 17, 20)); axis(2, at = c(5, 6.4, 7), labels = c('5', '6,4', '7'))
  segments(17, 4.75, 17, 6.4, lty = 2, col = orange, lwd = 2.5); segments(8.2, 6.4, 17, 6.4, lty = 2, col = orange, lwd = 2.5)
  points(17, 6.4, pch = 21, bg = orange, col = 'white', cex = 2)
  text(17.35, 6.3, '6,4 min', adj = c(0, 1), col = brown, font = 2)
  text(10, 5, '2. čas', pos = 2, offset = .8); text(19.7, 7.12, '3. čas', adj = c(1, 0))
}, 774, 675)
slide_svg('percentil-a-poradi', {
  par(mar = c(0, 0, 0, 0)); plot.new(); plot.window(xlim = c(0, 10), ylim = c(0, 8.6), xaxs = 'i', yaxs = 'i')
  xs <- seq(.9, 6.1, length.out = 5)
  for (k in 1:2) {
    y <- if (k == 1) 5.7 else 1.9
    text(.25, y + 2.1, if (k == 1) 'Jaký je 50. percentil?' else 'Jaké percentilové pořadí má 5 minut?', adj = 0, font = 2, cex = 1.1)
    text(.25, y + 1.35, if (k == 1) 'Známe úroveň, hledáme hodnotu.' else 'Známe hodnotu, počítáme časy nejvýše 5 minut.', adj = 0)
    selected <- if (k == 1) seq_along(ch3_x) == 3 else ch3_x <= 5
    points(xs, rep(y, 5), pch = 21, cex = 4.4, bg = ifelse(selected, teal, 'white'), col = ink, lwd = 1.5)
    text(xs, y - .85, ch3_x, cex = 1.1)
    text(8.35, y, if (k == 1) 'medián\n= 5 minut' else '3 / 5 = 60 %\npercentilové\npořadí 60', font = 2, cex = 1.05)
  }
  text(.25, .3, 'Stejných pět časů 4, 5, 5, 6 a 10 minut; kruh = jeden čas.', adj = 0, cex = .95, col = grey)
}, 774, 675)

# 3. Variability ----------------------------------------------------------------------------------------
# Panels A and B of the chapter figure as two graphs; both axes in minutes with the same scale (asp = 1).
dev_cols <- c('#B35A18', '#0072B2', '#00836B', '#667078', '#8055A0')
dev_panel <- function(panel) {
  par(mar = c(4.2, 4.4, 2.4, .6), mgp = c(2.6, .7, 0))
  plot(seq_along(ch3_x), ch3_x, type = 'n', xlim = if (panel == 1) c(.3, 7) else c(-1.5, 9.5), ylim = c(2.5, 10.8),
       asp = if (panel == 1) NA else 1, axes = FALSE,
       xlab = 'Číslo pozorování', ylab = 'Doba dokončení (minuty)',
       main = if (panel == 1) 'Délka úsečky = absolutní odchylka' else 'Plocha čtverce = druhá mocnina odchylky')
  axis(1, at = 1:5); axis(2, at = seq(2, 10, 2)); box(bty = 'l')
  if (panel == 2) for (i in seq_along(ch3_x)) if (ch3_square_width[i] > 0) {
    rect(ch3_square_left[i], min(ch3_x[i], 6), ch3_square_left[i] + ch3_square_width[i], max(ch3_x[i], 6),
         col = adjustcolor(dev_cols[i], .2), border = dev_cols[i], lwd = 2)
    lab <- if (ch3_square_width[i] == 1) '1' else paste0(ch3_deviations[i]^2, ' min²')
    text(ch3_square_left[i] + ch3_square_width[i] / 2, (ch3_x[i] + 6) / 2, lab, cex = if (ch3_square_width[i] == 1) .85 else 1.05,
         col = dev_cols[i], font = 2)
  }
  abline(h = 6, lty = 2, col = ink, lwd = 1.5)
  if (panel == 1) text(6.95, 6.35, 'průměr 6 min', adj = 1) else text(-1.45, 6.4, 'průměr 6 min', adj = 0)
  segments(1:5, 6, 1:5, ch3_x, col = dev_cols, lwd = 3.5)
  points(1:5, ch3_x, pch = 21, bg = dev_cols, col = 'white', cex = 1.8)
  if (panel == 1) {
    text((1:5)[-4] + .1, (ch3_x[-4] + 6) / 2, c('−2', '−1', '−1', '+4'), adj = 0, col = dev_cols[-4], font = 2, cex = 1.05)
    text(4, 5.55, '0', col = dev_cols[4], font = 2, cex = 1.05)
    text(6, 3.6, 'součet délek\n8 min', cex = 1.05)
  } else {
    text(4, 6.6, '0', col = dev_cols[4], font = 2)
    text(7.3, 3.6, 'součet ploch\n22 min²', cex = 1.05)
  }
}
slide_svg('odchylky', dev_panel(1), 894, 675)
slide_svg('ctverce', dev_panel(2), 894, 675)
slide_svg('korekce-rozptylu', {
  # Points: the first 400 replications of each size (jittered, seed as in the chapter); crosses: means of all 20 000.
  z <- ch3_simulation_summary; cols <- c(orange, teal); xc <- c(1, 4.4, 7.8); off <- c(-.45, .45)
  par(mar = c(3.4, 4.6, 4.4, .8), mgp = c(2.8, .8, 0))
  plot(NA, xlim = c(-1, 9.6), ylim = c(0, 21), xaxt = 'n', bty = 'l', xaxs = 'i', ylab = 'Rozptyl jednoho výběru (min²)', xlab = '')
  fl_axis(1, at = xc, labels = paste0('*n* = ', z$n), tick = FALSE)
  abline(h = 8, lty = 2, lwd = 2)
  set.seed(20261016)
  for (k in seq_along(ch3_simulations)) for (j in 1:2) {
    v <- head(ch3_simulations[[k]][[c('variance_n', 'variance_n1')[j]]], 400)
    points(xc[k] + off[j] + runif(length(v), -.28, .28), v, pch = 16, cex = .7, col = adjustcolor(cols[j], .3))
  }
  means <- rbind(z$variance_n, z$variance_n1)
  for (j in 1:2) {
    points(xc + off[j], means[j, ], pch = 4, cex = 2.1, lwd = 6, col = 'white')
    points(xc + off[j], means[j, ], pch = 4, cex = 2.1, lwd = 3, col = ink)
    lab <- num(means[j, ]); w <- strwidth(lab, font = 2); h <- strheight(lab, font = 2)
    lx <- xc + off[j] + c(-.4, .4)[j]; l0 <- if (j == 1) lx - w else lx
    rect(l0 - .05, means[j, ] - .8 * h, l0 + w + .05, means[j, ] + .8 * h, col = 'white', border = NA)
    text(l0, means[j, ], lab, adj = 0, font = 2, col = cols[j])
  }
  fl_legend('top', inset = c(0, -.2), xpd = NA, legend = c('dělení *n*', 'dělení *n* − 1', 'průměr', 'populační rozptyl 8'),
            col = c(cols, ink, ink), pch = c(16, 16, 4, NA), pt.cex = c(1.2, 1.2, 1.4, NA), lty = c(NA, NA, NA, 2), lwd = c(NA, NA, 3, 2),
            bty = 'n', ncol = 2, x.intersp = .6)
}, 834, 675)

# 4. Robust summaries, boxplot, entropy -------------------------------------------------------------------
slide_svg('orezani-winsorizace', {
  par(mar = c(0, 0, 0, 0)); plot.new(); plot.window(xlim = c(0, 11), ylim = c(0, 8.7), xaxs = 'i', yaxs = 'i')
  ys <- c(7.15, 4.35, 1.55); xs <- seq(.75, 10.25, length.out = 10)
  wins <- c(ch3_trim[2], ch3_trim[2:9], ch3_trim[9])
  for (k in 1:3) {
    y <- ys[k]
    text(.3, y + 1.05, c('Původní časy (minuty)', 'Ořezání: krajní hodnoty vynecháme', 'Winsorizace: krajní hodnoty nahradíme')[k],
         adj = 0, font = 2, cex = 1.1)
    vals <- if (k == 3) wins else ch3_trim
    for (i in 1:10) {
      edge <- i %in% c(1, 10)
      rect(xs[i] - .4, y - .38, xs[i] + .4, y + .38, col = if (edge) '#FAECDD' else '#E5F1F3', border = if (edge) orange else teal, lwd = 1.5)
      text(xs[i], y, vals[i], col = if (k == 2 && edge) '#737373' else ink, cex = 1.1)
      if (k == 2 && edge) segments(xs[i] - .36, y - .35, xs[i] + .36, y + .35, col = orange, lwd = 2.5)
    }
    text(.3, y - .82, c('10 hodnot; průměr 8 min', '8 hodnot; průměr 5,875 min', '10 hodnot; průměr 5,9 min')[k], adj = 0)
    if (k == 3) text(xs[c(1, 10)], y + .55, c('2 → 3', '31 → 9'), col = brown, font = 2, cex = .95)
  }
}, 814, 675)
slide_svg('boxplot', {
  x <- ch3_box_x; q <- ch3_box_q; fe <- ch3_box_fences; ins <- range(ch3_box_inside)
  par(mar = c(.5, 4.2, 1.9, .3), mgp = c(2.6, .7, 0))
  plot(NA, xlim = c(0, 6.8), ylim = c(-7, 107), axes = FALSE, xlab = '', ylab = 'Testový skór (body)', xaxs = 'i', yaxs = 'i')
  axis(2, at = seq(0, 100, 10))
  mtext(c('pozorování', 'krabicový graf'), side = 3, line = .3, at = c(.45, 2.05), cex = .9, col = grey)
  off <- ave(x, x, FUN = function(z) (seq_along(z) - (length(z) + 1) / 2) * .15)
  points(.45 + off, x, pch = 16, col = light, cex = 1.15)
  xb <- 2.05; hw <- .38
  segments(xb - .62, fe, xb + .62, fe, lty = 3, col = grey, lwd = 2)
  rect(xb - hw, q[1], xb + hw, q[3], col = '#DCEEF0', border = teal, lwd = 2.5)
  segments(xb - hw, q[2], xb + hw, q[2], lwd = 5, col = ink)
  segments(xb, ins[1], xb, q[1], lwd = 2.5); segments(xb, q[3], xb, ins[2], lwd = 2.5)
  segments(xb - .22, ins, xb + .22, ins, lwd = 2.5)
  points(rep(xb, length(ch3_box_out)), ch3_box_out, pch = 21, bg = orange, col = ink, cex = 1.6)
  bracket <- function(at, lo, hi, col) {
    segments(at, lo, at, hi, col = col, lwd = 2); segments(at - .06, c(lo, hi), at + .06, c(lo, hi), col = col, lwd = 2)
  }
  bracket(xb - hw - .2, q[1], q[3], teal); text(xb - hw - .38, 50, 'IQR = 20', srt = 90, col = teal, font = 2, cex = .9)
  bracket(xb + hw + .25, fe[1], q[1], violet); bracket(xb + hw + .25, q[3], fe[2], violet)
  text(xb + hw + .43, c(25, 75), '1,5 × IQR = 30', srt = 90, col = violet, cex = .9)
  lab <- function(y, txt, to = y, col = ink, from = xb + hw + .05) {
    arrows(3.4, y, from, to, length = .07, col = col); text(3.45, y, txt, adj = 0, col = col)
  }
  lab(62, '3. kvartil = 60', 60); lab(50, 'medián = 50'); lab(38, '1. kvartil = 40', 40)
  lab(80, 'konec vousu 85', 85, from = xb + .25); lab(20, 'konec vousu 15', 15, from = xb + .25)
  lab(90.5, 'horní mez 90', 90, grey, from = xb + .64); lab(9.5, 'dolní mez 10', 10, grey, from = xb + .64)
  lab(101, 'podezřelá odlehlá\npozorování 95 a 98', 98, orange, from = xb + .12); arrows(3.4, 101, xb + .12, 95, length = .07, col = orange)
  lab(-1, 'podezřelá odlehlá\npozorování 2 a 5', 2, orange, from = xb + .12); arrows(3.4, -1, xb + .12, 5, length = .07, col = orange)
}, 774, 675)
slide_svg('entropie', {
  par(mfrow = c(1, 3), mar = c(4.2, 4.8, 2.6, .8), mgp = c(2.6, .7, 0)); par(cex = 1)
  p <- list(c(1, 0, 0, 0), c(.5, .25, .25, 0), rep(.25, 4))
  for (i in 1:3) {
    b <- barplot(p[[i]], names.arg = c('A', 'B', 'C', 'D'), ylim = c(0, 1.12), col = teal, border = NA, yaxt = 'n', ylab = '',
                 xlab = 'Strategie učení', main = c('Entropie 0 bitů', 'Entropie 1,5 bitu', 'Entropie 2 bity')[i])
    axis(2, at = c(0, .25, .5, .75, 1), labels = c('0', '0,25', '0,50', '0,75', '1'))
    text(b, p[[i]], sapply(p[[i]], format, decimal.mark = ','), pos = 3, offset = .35, col = ink)
    if (i == 1) title(ylab = 'Relativní četnost', line = 3.3)
  }
}, 1424, 450)

# 6. Shape ----------------------------------------------------------------------------------------------
slide_svg('stejne-dve-statistiky', {
  par(mfrow = c(1, 3), mar = c(4.2, 4.6, 2.6, .8), mgp = c(2.6, .7, 0)); par(cex = 1)
  for (i in 1:3) {
    p <- ch3_shape_prob[[i]]; ymax <- c(.53, .11, .12)[i]
    plot(NA, xlim = c(-4, 6), ylim = c(0, ymax), xlab = 'Hodnota proměnné', ylab = '', yaxt = 'n', bty = 'l',
         main = c('Jen dvě hodnoty: −1 a 1', 'Souměrné zvonovité rozdělení', 'Rozdělení zešikmené doprava')[i], cex.main = .95)
    ticks <- if (i == 1) seq(0, .5, .1) else seq(0, .1, .02)
    axis(2, at = ticks, labels = format(ticks, decimal.mark = ','))
    if (i == 1) title(ylab = 'Pravděpodobnost v intervalu', line = 3.2)
    rect(head(ch3_shape_breaks, -1), 0, tail(ch3_shape_breaks, -1), p, col = light, border = '#FAFAF7')
    abline(v = 0, lty = 2, col = orange, lwd = 2.5)
  }
}, 1424, 460)
slide_svg('sikmost', {
  par(mfrow = c(1, 3), mar = c(4.2, 1.2, 2.6, .8), mgp = c(2.6, .7, 0)); par(cex = 1)
  z <- seq(-4, 5, length.out = 901)
  for (i in 1:3) {
    m <- ch3_skew_models[[i]]
    plot(z, m$density(z), type = 'n', ylim = c(0, 1.02), xlab = 'Směrodatné odchylky od průměru', ylab = '', bty = 'l', yaxt = 'n', xaxt = 'n',
         main = paste0('Šikmost ', m$skew, c(' (souměrné)', ' (střední)', ' (vysoká)')[i]))
    axis(1, at = -4:5)
    polygon(c(z, rev(z)), c(m$density(z), rep(0, length(z))), col = '#BBD9E1', border = NA)
    lines(z, m$density(z), lwd = 2.5, col = teal)
    if (i > 1) lines(z, dnorm(z), lty = 2, col = grey, lwd = 2)
  }
}, 1424, 450)
slide_svg('exces', {
  layout(matrix(1:6, 2, byrow = TRUE), heights = c(1, 1.08)); par(cex = 1)
  pct <- function(v) paste0(num(100 * v, 2), ' %')
  for (pass in 1:2) for (i in 1:3) {
    m <- ch3_excess_models[[i]]
    zz <- if (pass == 1) seq(-5, 5, length.out = 1001) else seq(2, 5, length.out = 301)
    par(mar = if (pass == 1) c(2.1, 1.2, 2.2, .8) else c(3.9, 1.2, 1.9, .8), mgp = c(2.4, .6, 0))
    plot(zz, m$density(zz), type = 'n', xlim = if (pass == 1) c(-6.3, 5) else range(zz), ylim = c(0, if (pass == 1) .52 else .03), bty = 'l', yaxt = 'n', ylab = '',
         xlab = if (pass == 2) 'Směrodatné odchylky od průměru' else '',
         main = if (pass == 1) paste0('Exces ', m$excess, c(' (normální model)', ' (střední)', ' (vysoký)')[i]) else 'Pravý chvost zvětšený')
    out <- zz[abs(zz) >= 3]
    for (side in c(-1, 1)) {
      o <- sort(out[sign(out) == side])
      if (length(o)) polygon(c(o, rev(o)), c(m$density(o), rep(0, length(o))), col = '#E8B98A', border = NA)
    }
    lines(zz, m$density(zz), lwd = 2.5, col = teal)
    if (i > 1) lines(zz, dnorm(zz), lty = 2, col = grey, lwd = 2)
    abline(v = c(-3, 3), lty = 3, col = orange, lwd = 2)
    if (pass == 1) text(-6.4, .51, paste0('mimo ±3:\n', pct(m$tail)), adj = c(0, 1), col = '#8A4E14', font = 2, cex = .92)
  }
}, 1424, 550)

options(OutDec = '.')
cat('Interpolated 17th percentile:', ch3_quantile(ch3_interpolation, .17), '; boxplot quartiles', ch3_box_q, 'fences', ch3_box_fences,
    'whiskers', range(ch3_box_inside), 'outside', ch3_box_out, '\n')
cat('Simulation means (division by n, n - 1):', round(unlist(ch3_simulation_summary[, 2:3]), 2), '\n')
cat('Tails beyond +-3 SD (%):', round(100 * sapply(ch3_excess_models, `[[`, 'tail'), 2), '\n')
cat('SVG files:', length(list.files(out_dir, '[.]svg$')), 'in', out_dir, '\n')
options(old_options)
