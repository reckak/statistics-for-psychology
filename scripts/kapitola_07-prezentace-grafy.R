# Graphs for the slides of the chapter 7 presentation (presentations/kapitola_07/): one graph per slide, redrawn in a
# slide format with larger labels (R98). Data, seeds and calculations come from scripts/kapitola_07.R, so every value
# agrees with the chapter; sourcing it also redraws the chapter figures (assets/chapter-07/plots, gitignored). The two
# panels of the chapter figure 'opakovane-intervaly' are separate graphs (slides 7 and 13).
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_07-prezentace-grafy.R
# Output: SVG files in tmp/chapter07-presentation/img/ (converted to PNG and placed into the PPTX). The size of each SVG
# in inches is the size of the graph on the 16.67 x 9.375 in slide, so the 15 pt text keeps its size on the slide.
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_07.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter07-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- ch7_ink; blue <- ch7_blue; orange <- ch7_orange; gray <- ch7_gray
num <- ch7_num
slide_svg <- function(name, code, w, h) {
  # svg() is the cairo device that finds the per-user STIX Two Math font; glyphs become paths, so the PNG
  # conversion does not need the font.
  svg(file.path(out_dir, paste0(name, '.svg')), width = w, height = h, family = 'sans', bg = '#FAFAF7', pointsize = 15)
  fl_check_font()
  par(mar = c(4.4, 4.9, 2.8, 1), mgp = c(2.9, .75, 0), las = 1, col.axis = ink, col.lab = ink, fg = ink, col.main = ink,
      cex.main = 1.05)
  force(code); dev.off()
  invisible(name)
}
# Negative axis labels use the minus sign U+2212 instead of the hyphen.
minus_axis <- function(side = 1, at = axTicks(side)) {
  axis(side, at = at, labels = sub('^-', '\u2212', format(at, trim = TRUE)))
}
tall <- c(8.2, 8.45)    # right of a narrow text column, full height (slides 7 and 13)
wide <- function(h) c(14, h)  # below the text, across the slide

# Slides 7 and 13: 100 intervals with known sigma and with the sample s ---------------------------------------
repeated <- function(k) {
  ci <- if (k == 1) ch7_sim_z else ch7_sim_t; hit <- if (k == 1) ch7_hit_z else ch7_hit_t
  par(mar = c(4.4, 2.6, 3.6, 1))
  plot(NA, xlim = c(36, 58), ylim = c(.5, ch7_reps + 4), yaxt = 'n', xlab = 'Skór v testu pozornosti (body)', ylab = '',
       bty = 'l', main = '', yaxs = 'i')
  fl_title(main = if (k == 1) 'Známá σ = 10: stejná šířka' else 'Výběrová *s*: šířka kolísá', line = 1.9)
  segments(ch7_mu_sim, 0, ch7_mu_sim, ch7_reps + 1.2, lty = 2, lwd = 2, col = ink)
  segments(ci[, 1], 1:ch7_reps, ci[, 2], 1:ch7_reps, col = ifelse(hit, blue, orange), lwd = ifelse(hit, 2, 3.6))
  points(ch7_sim_m, 1:ch7_reps, pch = 16, cex = .45, col = ifelse(hit, blue, orange))
  fl_mtext(paste0('μ zachytilo ', sum(hit), ' ze 100 intervalů (oranžově: minuly)'), side = 3, line = .45, cex = .95, col = gray)
  mtext('výběr 1 až 100', side = 2, line = .9, las = 0, cex = .95, col = gray)
  # The label of mu stands above the intervals, at the top of its dashed line.
  fl_text(ch7_mu_sim, ch7_reps + 2.4, 'μ = 47', cex = .95, col = ink)
}
slide_svg('intervaly-znama-sigma', repeated(1), tall[1], tall[2])
slide_svg('intervaly-vyberova-s', repeated(2), tall[1], tall[2])

# Slide 9: width of the interval -------------------------------------------------------------------------------
slide_svg('sirka-intervalu', {
  par(mar = c(4.4, 5.2, 2.4, 1))
  n <- 4:200; lev <- c(.90, .95, .99); cols <- c(ch7_mute, blue, orange)
  plot(NA, xlim = c(0, 200), ylim = c(0, 26), xlab = '', ylab = 'Šířka intervalu (body)', main = '', bty = 'l', yaxs = 'i')
  fl_title(main = 'Šířka intervalu při známé σ = 10', xlab = 'Velikost výběru *n*')
  for (j in 1:3) lines(n, 2 * qnorm(1 - (1 - lev[j]) / 2) * 10 / sqrt(n), lwd = 3, col = cols[j])
  k <- c(25, 100); w <- 2 * qnorm(.975) * 10 / sqrt(k)
  points(k, w, pch = 21, bg = blue, col = ink, cex = 1.7)
  # The labels stand in the empty space above the curves, joined to their points by thin leaders.
  lx <- c(45, 100); ly <- c(14, 10)
  segments(k + c(1.2, 0), w + c(.5, .55), lx - c(1, 0), ly - c(.4, .8), lwd = 1.2, col = blue)
  fl_text(lx, ly, paste0('*n* = ', k, ': ', num(w), ' bodu'), adj = c(0, 0), cex = 1, col = blue)
  legend('topright', c('99% interval', '95% interval', '90% interval'), lwd = 3, col = rev(cols), bty = 'n', cex = 1)
}, wide(5.4)[1], wide(5.4)[2])

# Slide 10: substituting s for sigma, and the t distributions --------------------------------------------------
slide_svg('t-rozdeleni', {
  par(mfrow = c(1, 2), mar = c(4.4, 5, 2.8, 1), cex = 1)
  br <- seq(-12, 12, by = .25)
  h <- hist(pmax(pmin(ch7_tstat5, 11.99), -11.99), breaks = br, plot = FALSE)
  plot(NA, xlim = c(-5, 5), ylim = c(0, .56), xlab = 'Standardizovaný průměr výběru pěti lidí', ylab = 'Hustota', main = '',
       bty = 'l', yaxs = 'i', xaxt = 'n')
  minus_axis(1, seq(-4, 4, 2))
  fl_title(main = 'Dosazení *s* místo σ: těžší chvosty')
  rect(br[-length(br)], 0, br[-1], h$density, col = ch7_fill, border = 'white', lwd = .4)
  curve(dnorm(x), -5, 5, add = TRUE, lwd = 2.6, lty = 2, col = orange, n = 400)
  curve(dt(x, 4), -5, 5, add = TRUE, lwd = 2.6, col = blue, n = 400)
  fl_legend('topleft', c('10 000 hodnot (*m* − μ)/(*s*/√5)', 'normované normální', '*t*-rozdělení, 4 stupně volnosti'),
            fill = c(ch7_fill, NA, NA), border = c('white', NA, NA), lty = c(NA, 2, 1), lwd = c(NA, 2.6, 2.6),
            col = c(NA, orange, blue), bty = 'n', cex = .95)
  plot(NA, xlim = c(-4, 4), ylim = c(0, .56), xlab = 'Hodnota statistiky', ylab = 'Hustota', main = '', bty = 'l',
       yaxs = 'i', xaxt = 'n')
  minus_axis(1, seq(-4, 4, 2))
  title(main = 'Více stupňů volnosti: blíže normálnímu')
  df <- c(2, 5, 24); cols <- c(orange, ch7_mute, blue)
  for (j in 1:3) curve(dt(x, df[j]), -4, 4, add = TRUE, lwd = 2.6, col = cols[j], n = 400)
  curve(dnorm(x), -4, 4, add = TRUE, lwd = 2.2, lty = 2, col = ink, n = 400)
  legend('topright', c('2 stupně volnosti', '5 stupňů volnosti', '24 stupňů volnosti', 'normované normální'), lty = c(1, 1, 1, 2),
         lwd = 2.6, col = c(cols, ink), bty = 'n', cex = .95)
}, wide(5.5)[1], wide(5.5)[2])

# Slide 21: p-value of the two-sided t-test for different tested values -----------------------------------------
slide_svg('p-funkce', {
  par(mar = c(4.4, 5.2, 2.4, 1))
  mu <- seq(38, 54, by = .02); p <- ch7_p2(46, 11, 25, mu)
  plot(mu, p, type = 'n', ylim = c(0, 1.04), xlab = '', ylab = '', main = '', bty = 'l', yaxs = 'i')
  fl_title(main = '*p*-hodnota *t*-testu pro různé testované hodnoty', xlab = 'Testovaná hodnota μ_{0} (body)',
           ylab = 'Oboustranná *p*-hodnota')
  abline(h = .05, lty = 2, lwd = 1.6, col = gray)
  rect(ch7_ci_att_t[1], 0, ch7_ci_att_t[2], .05, col = adjustcolor(ch7_fill, .8), border = NA)
  lines(mu, p, lwd = 3, col = blue)
  segments(ch7_ci_att_t, 0, ch7_ci_att_t, .05, lwd = 2, col = ink)
  text(ch7_ci_att_t[1] - .08, .1, num(ch7_ci_att_t[1]), adj = c(1, 0), cex = .95, col = ink)
  text(ch7_ci_att_t[2] + .08, .1, num(ch7_ci_att_t[2]), adj = c(0, 0), cex = .95, col = ink)
  text(46, .2, 'vnitřek 95% intervalu:\nnezamítnuté hodnoty', cex = .95, col = ink)
  arrows(46, .135, 46, .06, length = .08, col = ink)
  points(c(50, 48), ch7_p2(46, 11, 25, c(50, 48)), pch = 21, bg = orange, col = ink, cex = 1.7)
  # The label of mu0 = 50 stands above its point on a short leader, clear of the label of the upper bound 50,54.
  segments(50, ch7_p2(46, 11, 25, 50) + .03, 50, .27, lwd = 1.2, col = ink)
  fl_text(49.95, .29, paste0('μ_{0} = 50: ', num(ch7_p2(46, 11, 25, 50), 3)), adj = c(0, 0), cex = 1)
  fl_text(48.4, ch7_p2(46, 11, 25, 48) + .04, paste0('μ_{0} = 48: ', num(ch7_p2(46, 11, 25, 48), 2)), adj = 0, cex = 1)
  text(54, .085, 'hladina 0,05', adj = 1, cex = .95, col = gray)
  fl_text(46.5, .97, 'vrchol u *m* = 46', adj = 0, cex = .95, col = gray)
}, wide(4.95)[1], wide(4.95)[2])

# Slide 22: acceptance region around mu0 and the interval around m ---------------------------------------------
slide_svg('zrcadlo-intervalu', {
  par(mar = c(4.4, 17.5, 2.4, 1))
  me <- ch7_q24 * 11 / 5
  plot(NA, xlim = c(38, 60), ylim = c(.4, 3), yaxt = 'n', xlab = 'Skór v testu pozornosti (body)', ylab = '',
       main = 'Stejná vzdálenost, dva pohledy', bty = 'l')
  fl_axis(2, at = 2, labels = 'Oblast nezamítnutí kolem μ_{0} = 50', tick = FALSE, cex.axis = 1)
  fl_axis(2, at = 1, labels = '95% interval kolem *m* = 46', tick = FALSE, cex.axis = 1)
  rect(ch7_accept[1], 1.82, ch7_accept[2], 2.18, col = ch7_sand, border = orange, lwd = 2)
  segments(ch7_ci_att_t[1], 1, ch7_ci_att_t[2], 1, lwd = 9, col = blue, lend = 1)
  points(c(50, 50), c(2, 1), pch = 23, bg = orange, col = ink, cex = 1.8)
  points(c(46, 46), c(2, 1), pch = 21, bg = 'white', col = ink, cex = 1.8)
  text(ch7_accept, 2.36, num(ch7_accept), cex = 1, col = orange)
  text(ch7_ci_att_t, 1.24, num(ch7_ci_att_t), cex = 1, col = blue)
  arrows(46, 1.55, 50, 1.55, code = 3, length = .09, lwd = 1.6, col = ink)
  fl_text(48, 1.7, '|*m* − μ_{0}| = 4', cex = 1)
  text(55.4, 1.5, paste0('mezní chyba ', num(me), '\nna každou stranu'), adj = 0, cex = 1, col = gray)
  fl_legend('topleft', legend = c('výběrový průměr *m*', 'testovaná hodnota μ_{0}'), pch = c(21, 23), pt.bg = c('white', orange),
            col = ink, pt.cex = 1.6, bty = 'n', cex = 1, horiz = TRUE)
}, wide(5.5)[1], wide(5.5)[2])

# Slide 23: one-sided test and the corresponding intervals -----------------------------------------------------
slide_svg('jednostranne-intervaly', {
  par(mar = c(4.4, 15.5, 2.4, 1))
  up1 <- ch7_ci_att_t90[2]; y <- 3:1
  lab <- c('95% oboustranný interval', '90% oboustranný interval', '95% jednostranný interval\ns horní mezí')
  plot(NA, xlim = c(36, 56), ylim = c(.45, 3.75), yaxt = 'n', xlab = 'Skór v testu pozornosti (body)', ylab = '',
       main = 'Jednostranný test „menší“ a odpovídající intervaly', bty = 'l')
  axis(2, at = y, labels = lab, tick = FALSE, cex.axis = 1)
  abline(v = 50, lty = 3, lwd = 2, col = gray); text(50.2, 3.62, 'norma 50', adj = 0, cex = 1, col = gray)
  segments(ch7_ci_att_t[1], 3, ch7_ci_att_t[2], 3, lwd = 4, col = ink)
  segments(ch7_ci_att_t90[1], 2, ch7_ci_att_t90[2], 2, lwd = 9, col = blue, lend = 1)
  arrows(up1, 1, 36.2, 1, lwd = 4, col = orange, length = .14)
  segments(up1, .84, up1, 1.16, lwd = 4, col = orange)
  points(c(46, 46), c(3, 2), pch = 21, bg = 'white', col = ink, cex = 1.7)
  text(ch7_ci_att_t[1], 3.2, num(ch7_ci_att_t[1]), adj = c(.5, 0), cex = 1, col = ink)
  text(ch7_ci_att_t[2] + .2, 3.2, num(ch7_ci_att_t[2]), adj = c(0, 0), cex = 1, col = ink)
  text(ch7_ci_att_t90[1], 2.24, num(ch7_ci_att_t90[1]), adj = c(.5, 0), cex = 1, col = blue)
  text(ch7_ci_att_t90[2] - .15, 2.24, num(ch7_ci_att_t90[2]), adj = c(1, 0), cex = 1, col = blue)
  text(up1 - .15, 1.24, num(up1), adj = c(1, 0), cex = 1, col = orange)
  text(37, 1.24, 'bez dolní meze', adj = c(0, 0), cex = 1, col = orange)
}, wide(5.3)[1], wide(5.3)[2])

# Slide 25: a shift of the mean by 3 points and the share below 40 ----------------------------------------------
slide_svg('pasmo-pouziti', {
  par(mar = c(4.4, 5.2, 3.6, 1))
  x <- seq(10, 90, length.out = 600); mus <- c(47, 50, 53); cols <- c(orange, ink, blue)
  plot(NA, xlim = c(15, 85), ylim = c(0, .05), xlab = 'Skór pozornosti (body)', ylab = 'Hustota', main = '', bty = 'l',
       yaxs = 'i')
  title(main = 'Posun průměru o 3 body a podíl\nlidí pod hranicí 40', line = .8)
  polygon(c(15, x[x <= 40], 40), c(0, dnorm(x[x <= 40], 47, 10), 0), col = adjustcolor(orange, .25), border = NA)
  for (j in 1:3) lines(x, dnorm(x, mus[j], 10), lwd = if (j == 2) 3 else 2.4, lty = if (j == 2) 1 else 2, col = cols[j])
  abline(v = 40, lwd = 2, col = gray)
  text(39.2, .0475, 'hranice 40:\ndoporučení\ndiagnostiky', adj = c(1, 1), cex = .95, col = gray)
  legend(62, .0505, paste0('průměr ', mus, ': pod 40\nje ', num(100 * ch7_share, 1), ' %'), lty = c(2, 1, 2),
         lwd = c(2.4, 3, 2.4), col = cols, bty = 'n', cex = .95, y.intersp = 1.6)
}, 8.5, 7.4)

# Slide 26: hypotheses of the equivalence test ----------------------------------------------------------------
slide_svg('hypotezy-ekvivalence', {
  par(mar = c(3.6, .8, 2.4, .8))
  plot(NA, xlim = c(40, 60), ylim = c(0, 3), axes = FALSE, xlab = '', ylab = '', main = '')
  fl_title(main = 'Hypotézy testu ekvivalence pro populační průměr μ')
  axis(1, at = seq(40, 60, by = 2), labels = seq(40, 60, by = 2)); fl_mtext('μ (body)', side = 1, line = 2.4, cex = 1)
  rect(40, .4, 47, 1.6, col = ch7_sand, border = NA); rect(53, .4, 60, 1.6, col = ch7_sand, border = NA)
  rect(47, .4, 53, 1.6, col = ch7_fill, border = NA)
  segments(c(47, 53), .2, c(47, 53), 2.2, lwd = 2.4, col = ink); segments(50, .4, 50, .62, lty = 2, lwd = 1.6, col = gray)
  fl_text(43.5, 1, '*H*_{0}: μ ≤ 47', cex = 1.3, col = orange, font = 2)
  fl_text(56.5, 1, '*H*_{0}: μ ≥ 53', cex = 1.3, col = orange, font = 2)
  fl_text(50, 1.18, '*H*_{1}: 47 < μ < 53', cex = 1.3, col = blue, font = 2)
  text(50, .78, 'norma 50', cex = 1, col = gray)
  fl_text(47, 2.55, 'μ_{0} − Δ = 47', cex = 1.1); fl_text(53, 2.55, 'μ_{0} + Δ = 53', cex = 1.1)
  text(c(43.5, 56.5), 2.0, c('první jednostranný test', 'druhý jednostranný test'), cex = 1, col = gray)
}, wide(5.5)[1], wide(5.5)[2])

# Slide 29: nine studies against the equivalence band ---------------------------------------------------------
slide_svg('ctyri-kombinace', {
  par(mar = c(4.4, 9.6, 4.2, 1))
  e <- ch7_eq; k <- nrow(e); y <- k:1
  lab <- paste0('Studie ', e$studie, ' (*n* = ', e$n, ')')
  plot(NA, xlim = c(40, 60), ylim = c(.4, k + .6), yaxt = 'n', xlab = 'Skór v testu pozornosti, online verze (body)', ylab = '',
       main = '', bty = 'l')
  title(main = 'Intervaly devíti studií vůči pásmu ekvivalence 47–53', line = 2.7)
  rect(47, 0, 53, k + .6, col = adjustcolor(ch7_fill, .55), border = NA)
  segments(c(47, 53), 0, c(47, 53), k + .6, lty = 2, lwd = 2, col = ink); segments(50, 0, 50, k + .6, lty = 3, lwd = 2, col = gray)
  fl_axis(2, at = y, labels = lab, tick = FALSE, cex.axis = 1)
  segments(e$ci95_d, y, e$ci95_h, y, lwd = 2, col = ink)
  segments(e$ci95_d, y - .14, e$ci95_d, y + .14, lwd = 2, col = ink); segments(e$ci95_h, y - .14, e$ci95_h, y + .14, lwd = 2, col = ink)
  segments(e$ci90_d, y, e$ci90_h, y, lwd = 9, col = blue, lend = 1)
  points(e$m, y, pch = 21, bg = 'white', col = ink, cex = 1.6)
  par(xpd = NA)
  legend(40, k + 2.15, c('95% interval: test rozdílu od 50', '90% interval: test ekvivalence', 'pásmo ekvivalence', 'norma 50'),
         lwd = c(2, 9, NA, 2), lty = c(1, 1, NA, 3), col = c(ink, blue, NA, gray), fill = c(NA, NA, adjustcolor(ch7_fill, .55), NA),
         border = NA, bty = 'n', cex = .95, ncol = 2, x.intersp = .8)
  par(xpd = FALSE)
}, 10.35, 7.4)
options(old_options)
