# Graphs for the slides of the chapter 6 presentation (presentations/kapitola_06/): one graph per slide, redrawn in a
# slide format with larger labels (R98). Data, seeds and calculations come from scripts/kapitola_06.R, so every value
# agrees with the chapter; sourcing it also redraws the chapter figures (assets/chapter-06/plots, gitignored). The two
# panels of the chapter figure 'plocha-prumeru' are separate graphs (slides 16 and 17); the eight panels of 'zvc-clv'
# have axis titles only where they are needed. The row title of 'zvc-clv' uses "variabilita" (R76).
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_06-prezentace-grafy.R
# Output: SVG files in tmp/chapter06-presentation/img/ (converted to PNG and placed into the PPTX). The size of each SVG
# in inches is the size of the graph on the 16.67 x 9.375 in slide, so the 15 pt text keeps its size on the slide.
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_06.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter06-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- ch6_ink; blue <- ch6_blue; orange <- ch6_orange; gray <- ch6_gray
num <- ch6_num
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
wide <- c(14, 5.75)   # area below three lines of text (slides 5, 6, 10, 20, 21, 29)
right <- c(9.4, 7.5)  # area right of a text column (slides 7, 8)
# mfrow and layout with three or more rows or columns shrink the text to 0.66 (two: 0.83); the slide graphs set cex back.
# Negative axis labels use the minus sign U+2212 instead of the hyphen.
minus_axis <- function(side = 1) {
  at <- axTicks(side); axis(side, at = at, labels = sub('^-', '\u2212', format(at, trim = TRUE)))
}

# Slide 5: sampling distribution of a proportion ----------------------------------------------------------
slide_svg('podil-rozdeleni', {
  par(mfrow = c(1, 2), mar = c(4.4, 5.2, 2.8, 1.2))
  for (n in c(20, 80)) {
    k <- 0:n; p <- dbinom(k, n, .25)
    plot(k / n, p, type = 'h', lwd = if (n == 20) 13 else 4.5, lend = 1, col = blue, xlim = c(0, .6), ylim = c(0, .23),
         xlab = 'Podíl správných odpovědí ve výběru', ylab = 'Pravděpodobnost', main = paste0('Test s ', n, ' otázkami'),
         bty = 'l', yaxs = 'i')
    abline(v = .25, lty = 2, lwd = 2, col = orange)
    text(.6, .205, paste0('směrodatná chyba\npodílu ', num(sqrt(.25 * .75 / n))), adj = 1, cex = .95)
    fl_text(.262, .218, 'π = 0,25', adj = 0, cex = .95, col = orange)
  }
}, wide[1], wide[2])

# Slide 6: all nine samples ----------------------------------------------------------------------------
slide_svg('devet-vyberu', {
  layout(matrix(1:2, 1), widths = c(1.12, 1)); par(mar = c(.4, .4, 2.6, .4))
  plot(NA, xlim = c(-1.35, 3.05), ylim = c(-.1, 3.75), axes = FALSE, xlab = '', ylab = '', asp = 1,
       main = 'Devět stejně pravděpodobných výběrů')
  for (i in 1:3) for (j in 1:3) {
    m <- (ch6_three[i] + ch6_three[j]) / 2
    rect(j - 1, 3 - i, j, 4 - i, col = if (m == 35) ch6_fill else 'white', border = ink)
    text(j - .5, 3.68 - i, paste0(ch6_three[i], ' a ', ch6_three[j]), cex = .95)
    text(j - .5, 3.3 - i, paste0('průměr ', format(m)), cex = .95, font = 2)
  }
  text(1:3 - .5, 3.17, ch6_three, cex = .95, col = gray); text(1.5, 3.53, 'druhá vylosovaná doba (s)', cex = .95, col = gray)
  text(-.17, 3:1 - .5, ch6_three, cex = .95, col = gray); text(-.82, 1.5, 'první\nvylosovaná\ndoba (s)', cex = .95, col = gray)
  par(mar = c(4.4, 5.2, 2.6, 1))
  m <- ch6_exact$prumer; p <- ch6_exact$p
  plot(m, p, type = 'h', lwd = 24, lend = 1, col = blue, xlim = c(15, 55), ylim = c(0, .4), xaxt = 'n', xlab = 'Průměr dvou dob (s)',
       ylab = 'Pravděpodobnost', main = 'Výběrové rozdělení průměru', bty = 'l', yaxs = 'i')
  axis(1, at = m, labels = c('20', '27,5', '35', '42,5', '50')); text(m, p + .025, c('1/9', '2/9', '3/9', '2/9', '1/9'), cex = .95)
}, wide[1], wide[2])

# Slide 7: population, one sample and the sampling distribution -------------------------------------------
slide_svg('tri-urovne', {
  par(mfrow = c(3, 1), mar = c(2.4, 5.4, 2.2, 1), mgp = c(3.6, .7, 0), cex = .9)
  x <- seq(0, 100, length.out = 500)
  plot(NA, xlim = c(0, 100), ylim = c(0, .034), xlab = '', ylab = 'Hustota', main = 'Populace ve výukovém modelu', bty = 'l', yaxs = 'i',
       yaxt = 'n')
  axis(2, at = seq(0, .03, .01))
  polygon(c(x, 100, 0), c(ch6_dpop(x), 0, 0), col = ch6_pale, border = NA); lines(x, ch6_dpop(x), lwd = 2.5, col = blue)
  segments(ch6_mu, 0, ch6_mu, ch6_dpop(ch6_mu), lty = 2, lwd = 2, col = orange)
  text(ch6_mu + 1.5, .0045, 'populační průměr 35 s', adj = 0, cex = .95, col = orange)
  text(100, .026, 'jedna hodnota na ose\n= doba jednoho řidiče', adj = 1, cex = .95)
  plot(NA, xlim = c(0, 100), ylim = c(0, 1), yaxt = 'n', xlab = '', ylab = '', main = 'Jeden výběr: 30 řidičů', bty = 'l')
  y <- .58 + ((seq_along(ch6_one_sample) * 7) %% 11 - 5) / 26
  points(ch6_one_sample, y, pch = 21, bg = ch6_fill, col = ink, cex = 1.7)
  points(mean(ch6_one_sample), .12, pch = 17, col = orange, cex = 2)
  text(mean(ch6_one_sample) + 2, .12, paste0('průměr tohoto výběru ', num(mean(ch6_one_sample), 1), ' s'), adj = 0, cex = .95, col = orange)
  text(100, .78, 'jeden bod\n= jeden řidič', adj = 1, cex = .95)
  par(mar = c(4.4, 5.4, 2.2, 1))
  ch6_hist(ch6_means[, 'n30'], 1, c(0, 100), 'Výběrové rozdělení průměru: 10 000 výběrů po 30 řidičích', xlab = '', ylim = c(0, .17))
  title(xlab = 'Doba v sekundách', mgp = c(2.7, .7, 0))
  text(100, .12, 'jedna hodnota na ose\n= průměr jednoho celého výběru', adj = 1, cex = .95)
}, right[1], right[2])

# Slide 8: simulated sampling distributions for n = 5, 30, 100 ---------------------------------------------
slide_svg('prumery-simulace', {
  par(mfrow = c(3, 1), mar = c(2.4, 5.2, 2.2, 1), cex = .9)
  for (j in 2:4) {
    n <- ch6_sizes[j]; if (j == 4) par(mar = c(4.4, 5.2, 2.2, 1))
    ch6_hist(ch6_means[, j], 1, c(10, 65), paste0('Průměry 10 000 výběrů po ', n, ' řidičích'), xlab = if (j == 4) 'Průměr výběru (s)' else '',
             ylim = c(0, .3), yaxt = 'n')
    axis(2, at = seq(0, .3, .1))
    abline(v = ch6_mu, lty = 2, lwd = 2, col = orange)
    text(65, .21, paste0('průměr průměrů ', num(mean(ch6_means[, j]), 2), ' s\nsměrodatná odchylka ', num(sd(ch6_means[, j]), 2), ' s'),
         adj = 1, cex = .95)
  }
}, right[1], right[2])

# Slide 10: standard deviation versus standard error ------------------------------------------------------
slide_svg('smerodatna-chyba', {
  par(mfrow = c(1, 2), mar = c(4.4, 5.2, 2.8, 1.2))
  x <- seq(0, 90, length.out = 700)
  plot(NA, xlim = c(0, 90), ylim = c(0, .29), xlab = 'Doba (s)', ylab = 'Hustota', main = 'Řidiči a průměry sta řidičů', bty = 'l', yaxs = 'i')
  polygon(c(x, 90, 0), c(ch6_dpop(x), 0, 0), col = ch6_pale, border = NA); lines(x, ch6_dpop(x), lwd = 2.5, col = gray)
  lines(x, dnorm(x, ch6_mu, ch6_se(100)), lwd = 2.5, col = blue)
  text(90, .06, 'jednotliví řidiči:\nsměrodatná odchylka 15 s', adj = 1, cex = .95, col = gray)
  text(41, .2, 'průměry sta řidičů:\nsměrodatná chyba 1,5 s', adj = 0, cex = .95, col = blue)
  n <- 1:400
  plot(n, ch6_se(n), type = 'l', lwd = 2.5, col = blue, ylim = c(0, 15.5), xlab = '', ylab = 'Směrodatná chyba průměru (s)',
       main = 'Čtyřnásobný výběr, poloviční chyba', bty = 'l', yaxs = 'i')
  fl_title(xlab = 'Velikost výběru *n*')
  k <- c(25, 100, 400); points(k, ch6_se(k), pch = 21, bg = orange, col = ink, cex = 1.7)
  fl_text(k[1:2] + 12, ch6_se(k[1:2]) + 1.3, paste0('*n* = ', k[1:2], ': ', c('3,0', '1,5'), ' s'), adj = 0, cex = .95)
  fl_text(k[3], ch6_se(k[3]) + 1.8, '*n* = 400: 0,75 s', adj = 1, cex = .95)
}, wide[1], wide[2])

# Slide 14: law of large numbers and central limit theorem -----------------------------------------------
slide_svg('zvc-clv', {
  layout(matrix(c(1, 1, 1, 1, 2:5, 6, 6, 6, 6, 7:10), 4, byrow = TRUE), heights = c(.15, 1, .15, 1)); par(cex = .92)
  strip <- function(label) { par(mar = c(0, 0, 0, 0)); plot.new(); text(.5, .4, label, font = 2, cex = 1.05) }
  strip('Průměry v sekundách: variabilita klesá')
  for (j in 1:4) {
    par(mar = c(2.4, if (j == 1) 4.6 else 3.2, 2, .4), mgp = c(2.6, .6, 0))
    ch6_hist(ch6_means[, j], 1, c(0, 90), paste0('*n* = ', ch6_sizes[j]), ylab = if (j == 1) 'Podíl výběrů' else '',
             ylim = c(0, .29), xaxt = 'n')
    axis(1, at = seq(0, 80, 20), labels = c(0, '', 40, '', 80))  # every other label: a narrow panel drops overlapping ones
  }
  strip('Tytéž průměry po standardizaci: tvar se blíží normální křivce (přerušovaně)')
  for (j in 1:4) {
    par(mar = c(2.4, if (j == 1) 4.6 else 3.2, 2, .4), mgp = c(2.6, .6, 0))
    z <- (ch6_means[, j] - ch6_mu) / ch6_se(ch6_sizes[j])
    ch6_hist(z, .25, c(-4, 5), paste0('*n* = ', ch6_sizes[j]), ylab = if (j == 1) 'Hustota' else '',
             ylim = c(0, .52), density = TRUE, xaxt = 'n')
    axis(1, at = seq(-4, 4, 2), labels = c('\u22124', '', '0', '', '4'))
    curve(dnorm(x), from = -4, to = 5, add = TRUE, lwd = 2.2, lty = 2, col = orange, n = 300)
  }
}, 11.1, 7.5)  # the row titles name the axes (seconds, standardized means), so the panels have no x-axis titles

# Slides 16 and 17: probability of a mean and of a difference of two means --------------------------------
slide_svg('plocha-prumeru', {
  se <- ch6_se(100)
  cv <- ch6_curve(ch6_mu, se, c(29, 41), 'Průměr sta řidičů ve výukovém modelu', 'Průměr výběru (s)')
  ch6_area(38, 41, ch6_mu, se, orange); lines(cv$x, cv$y, lwd = 2.5, col = blue)
  segments(c(35, 38), 0, c(35, 38), dnorm(c(35, 38), ch6_mu, se), lty = 2, col = gray, lwd = 1.5)
  text(38.3, .085, paste0('nad 38 s:\n', num(pnorm(38, ch6_mu, se, lower.tail = FALSE))), adj = 0, cex = 1, col = orange)
}, 9.2, 7.5)
slide_svg('rozdil-prumeru', {
  ch6_hist(ch6_diffs, .5, c(-9, 9), 'Rozdíl průměrů dvou výběrů po 100 řidičích', xlab = 'Rozdíl průměrů (s)', ylab = 'Hustota', ylim = c(0, .3),
           col = ch6_mute, density = TRUE, xaxt = 'n')
  minus_axis()
  ch6_area(-9, -3, 0, ch6_se_diff, adjustcolor(orange, .75)); ch6_area(3, 9, 0, ch6_se_diff, adjustcolor(orange, .75))
  curve(dnorm(x, 0, ch6_se_diff), from = -9, to = 9, add = TRUE, lwd = 2.5, col = blue, n = 400)
  text(-9, .283, 'sloupce: 10 000\nsimulovaných rozdílů', adj = 0, cex = .95, col = gray)
  text(9, .283, paste0('křivka: normální model\nse směrodatnou\nchybou ', num(ch6_se_diff, 2), ' s'), adj = 1, cex = .95, col = blue)
  text(9, .13, paste0('rozdíl větší než 3 s\nkterýmkoli směrem:\n', num(2 * pnorm(-3, 0, ch6_se_diff))), adj = 1, cex = .95, col = orange)
}, 8.4, 7.5)

# Slide 20: direction of the test and more extreme results -----------------------------------------------
slide_svg('extremnejsi', {
  par(mfrow = c(1, 3), mar = c(4.4, 5.2, 3.6, .8), cex = .95)
  obs <- 4; se <- ch6_se_diff
  mains <- c('Alternativa: průměry\nse liší', 'Alternativa: s čekajícím\ntrvá odjezd déle', 'Alternativa: s čekajícím\ntrvá odjezd kratší dobu')
  probs <- c(2 * pnorm(-obs, 0, se), pnorm(obs, 0, se, lower.tail = FALSE), pnorm(obs, 0, se))
  for (k in 1:3) {
    cv <- ch6_curve(0, se, c(-9, 9), mains[k], 'Rozdíl průměrů (s)', ylim = c(0, .25), xaxt = 'n'); minus_axis()
    if (k == 1) { ch6_area(-9, -obs, 0, se, orange); ch6_area(obs, 9, 0, se, orange) }
    if (k == 2) ch6_area(obs, 9, 0, se, orange)
    if (k == 3) ch6_area(-9, obs, 0, se, orange)
    lines(cv$x, cv$y, lwd = 2.5, col = blue); segments(obs, 0, obs, .19, lty = 2, lwd = 2, col = ink)
    text(obs, .205, 'pozorováno 4 s', cex = .95)
    text(-9.3, .236, paste0('vybarveno: ', num(probs[k])), adj = 0, cex = .95, col = orange)
  }
}, wide[1], wide[2])

# Slide 21: p-value of the parking study ----------------------------------------------------------------
slide_svg('p-hodnota', {
  par(mar = c(4.4, 5.2, 2.8, 1))
  se <- ch6_se_diff
  cv <- ch6_curve(0, se, c(-11.5, 11.5), 'Rozdělení rozdílu průměrů, kdyby se populační průměry nelišily', 'Rozdíl průměrů (s)', ylim = c(0, .235),
                  xaxt = 'n'); minus_axis()
  ch6_area(-11.5, -ch6_crit, 0, se, ch6_sand); ch6_area(ch6_crit, 11.5, 0, se, ch6_sand)
  ch6_area(-11.5, -ch6_diff, 0, se, orange); ch6_area(ch6_diff, 11.5, 0, se, orange)
  lines(cv$x, cv$y, lwd = 2.5, col = blue)
  segments(c(-ch6_crit, ch6_crit), 0, c(-ch6_crit, ch6_crit), .125, lty = 2, col = gray, lwd = 1.5)
  text(c(-ch6_crit, ch6_crit), .14, c('−4,16 s', '4,16 s'), cex = .95, col = gray)
  text(c(-4.9, 4.9), .085, c('kritický obor:\nvlevo 2,5 %', 'kritický obor:\nvpravo 2,5 %'), cex = .95, col = gray, pos = c(2, 4), offset = 0)
  arrows(c(-ch6_diff, ch6_diff), .034, c(-ch6_diff, ch6_diff), .004, length = .1, lwd = 2, col = orange)
  text(ch6_diff + .3, .05, 'pozorovaný\nrozdíl 6,88 s', adj = c(0, .5), cex = .95, col = orange)
  text(-ch6_diff - .3, .05, 'stejně velký rozdíl\nopačným směrem', adj = c(1, .5), cex = .95, col = orange)
  fl_text(0, .221, '*p*-hodnota = plocha za oběma šipkami dohromady, přibližně 0,001', cex = .95, col = orange)
}, wide[1], wide[2])

# Slide 26: power for four true differences -------------------------------------------------------------
slide_svg('sila', {
  par(mfrow = c(2, 2), mar = c(4.2, 5, 3, .6), oma = c(1.6, 0, 0, 0), mgp = c(2.8, .6, 0), cex = .95, cex.main = 1)
  se <- ch6_se_diff
  for (d in c(0, 3, 5, 8)) {
    cv <- ch6_curve(d, se, c(-9, 15), if (d == 0) 'Skutečný rozdíl 0 s: platí nulová hypotéza' else paste0('Skutečný rozdíl ', d, ' s'),
                    'Rozdíl výběrových průměrů (s)', ylim = c(0, .25), xaxt = 'n'); minus_axis()
    ch6_area(-9, -ch6_crit, d, se, orange); ch6_area(ch6_crit, 15, d, se, orange)
    lines(cv$x, cv$y, lwd = 2.5, col = blue); abline(v = c(-ch6_crit, ch6_crit), lty = 2, lwd = 1.6, col = ink)
    text(15.4, .222, paste0('pravděpodobnost\nzamítnutí ', num(ch6_power(d), 2)), adj = 1, cex = .95, col = orange)
  }
  fl_mtext('Oboustranný test, α = 0,05; kritické hodnoty −4,16 s a 4,16 s (přerušovaně) jsou ve všech panelech stejné', 1, line = .3,
           outer = TRUE, cex = .95)
}, 10.4, 7.5)

# Slide 29: the same difference with 25 and 2 500 students -----------------------------------------------
slide_svg('stejny-rozdil', {
  par(mfrow = c(1, 2), mar = c(4.4, 5.2, 2.8, 1.2))
  for (n in c(25, 2500)) {
    se <- 10 / sqrt(n)
    cv <- ch6_curve(50, se, c(44, 56), paste0('Výběr ', format(n, big.mark = ' '), ' studentů'), 'Průměr výběru (body)')
    ch6_area(44, 49, 50, se, orange); ch6_area(51, 56, 50, se, orange)
    lines(cv$x, cv$y, lwd = 2.5, col = blue); segments(51, 0, 51, max(cv$y) * 1.03, lty = 2, lwd = 2, col = ink)
    text(51.15, max(cv$y) * 1.05, 'pozorováno 51', adj = c(0, 0), cex = .95)
    text(43.8, max(cv$y) * 1.15, paste0('směrodatná chyba ', format(se), ' bodu'), adj = 0, cex = .95)
    fl_text(43.8, max(cv$y) * 1.075, paste0('*p*-hodnota ', if (n == 25) num(2 * pnorm(-1 / se), 2) else 'menší než 0,001'), adj = 0, cex = .95)
  }
}, wide[1], wide[2])
options(old_options)
