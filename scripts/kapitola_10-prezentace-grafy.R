# Graphs for the slides of the chapter 10 presentation (presentations/kapitola_10/): one graph per slide.
# The data, seeds and calculations come from scripts/kapitola_10.R (sourced without its figures), so every
# value shown agrees with the chapter; the panels of the chapter's multi-panel figures are drawn one by one
# in a slide format with larger labels. Two graphs are new (the chapter 8 sleep pairs against the line of equal
# values; the 15 pairs of six students coloured as concordant or discordant), and the four scatterplots of
# task 1 use new authored teaching data (seed below). Task 6 data are generated here as well (no graph).
# Run from the project root: Rscript scripts/kapitola_10-prezentace-grafy.R
# Output: SVG files in tmp/chapter10-presentation/img/ (converted to PNG and embedded into the PPTX by the generator) and a summary
# of the new data on the console. Needs the STIX Two Math font (R89, docs/PROVOZ.md).
Sys.setenv(CH10_NOFIG = '1')
source('scripts/kapitola_10.R', encoding = 'UTF-8')
Sys.unsetenv('CH10_NOFIG')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter10-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
num <- ch10_num

# One PNG per slide graph. 'scatter' fits the right-hand graph area of a slide, 'wide' the area below the text.
slide_png <- function(name, code, shape = 'scatter') {
  wh <- switch(shape, scatter = c(7.4, 5.8), square = c(6.6, 6.0), wide = c(11, 4.7), task = c(8.4, 6.6),
               pair = c(11.6, 5.4), row3 = c(13, 4.9), row4 = c(13, 4.2), model4 = c(8.2, 8.2), grid = c(8.8, 6.8), nelin = c(11.6, 6.8))
  # svg() is the cairo device that finds the per-user STIX Two Math font; it stores glyphs as paths, so the
  # SVG converts to PNG without the font (tmp/chapter10-presentation/svg2png.cjs).
  svg(file.path(out_dir, paste0(name, '.svg')), width = wh[1], height = wh[2], family = 'sans', bg = '#FAFAF7', pointsize = 15)
  fl_check_font()
  par(mar = c(4.6, 4.9, 3.1, 1), mgp = c(3, .8, 0), las = 1, col.axis = ch10_ink, col.lab = ch10_ink, fg = ch10_ink,
      cex.main = 1.1, font.main = 1)
  force(code); dev.off()
  invisible(name)
}
pts <- function(x, y, ...) points(x, y, pch = 21, bg = ch10_fill, col = ch10_blue, ...)

# 1. Question and scatterplot ---------------------------------------------------------------------
slide_png('uzkost-vykon', {
  plot(ch10_uz_jit$x, ch10_uz_jit$y, type = 'n', xlab = 'Úzkost před testem (body)', ylab = 'Výkon v testu (body)', bty = 'l', main = '')
  ch10_quadrants(ch10_uz$uzkost, ch10_uz$vykon, lab = FALSE); pts(ch10_uz_jit$x, ch10_uz_jit$y, cex = 1.5)
  fl_title(main = paste0('40 studentů: *r* = ', num(ch10_uz_r)))
})
slide_png('spanek-k8', {
  d <- ch10_k8; lim <- c(36, 64)
  plot(d$bezny, d$kratky, type = 'n', xlim = lim, ylim = lim, asp = 1, bty = 'l', main = '',
       xlab = 'Pozornost po běžném spánku (body)', ylab = 'Pozornost po krátkém spánku (body)')
  abline(0, 1, lty = 2, col = ch10_gray); text(47.5, 49.6, 'stejný výsledek', srt = 45, cex = .85, col = ch10_gray)
  pts(d$bezny, d$kratky, cex = 1.7)
  fl_title(main = paste0('12 studentů: *r* = ', num(ch10_k8_r), ', průměrná změna −3,5 bodu'))
})
# Slides 6-8 show several forms of relationship side by side; the data are the chapter's (scripts/kapitola_10.R,
# section 7): the linear cloud with seed 62022, its mirror image, the monotonic cloud and its mirror image, the
# inverted U and the U cloud (seed 62023).
forms <- ch10_forms[c('kladny', 'zaporny', 'monotonni', 'monotonni_kles', 'obraceneU', 'U')]
forms_r <- sapply(forms, function(d) c(r = cor(d$x, d$y), rs = cor(d$x, d$y, method = 'spearman')))
print(round(forms_r, 3)) # slides 6-8
form_panel <- function(k, label) {
  d <- forms[[k]]
  plot(d$x, d$y, type = 'n', xlab = 'X', ylab = 'Y', xaxt = 'n', yaxt = 'n', bty = 'l', main = '')
  pts(d$x, d$y, cex = 1.45)
  title(main = label, line = 1.9, cex.main = 1, font.main = 2)
  fl_title(main = paste0('*r* = ', num(forms_r['r', k]), ', *r*_{*s*} = ', num(forms_r['rs', k])), line = .5, cex.main = 1)
}
slide_png('tvar-linearni', { par(mfrow = c(1, 2), mar = c(2.2, 2.2, 3.8, 1.5), mgp = c(.8, .5, 0), cex = 1)
  form_panel('kladny', 'Kladný lineární'); form_panel('zaporny', 'Záporný lineární') }, 'pair')
# Slides 7 and 8: two scatterplots of the common forms, below them a small row with only the curves of less common
# forms of the same kind (no data, no coefficients).
curve_panel <- function(f, label) {
  x <- seq(0, 10, length.out = 300)
  plot(x, f(x), type = 'l', lwd = 3, col = ch10_blue, xlab = 'X', ylab = 'Y', xaxt = 'n', yaxt = 'n', bty = 'l', main = '')
  title(main = label, line = .6, cex.main = .95, font.main = 2)
}
forms_with_curves <- function(k, labels, curves) {
  layout(matrix(c(1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5), 2, byrow = TRUE), heights = c(2.5, 1))
  par(mar = c(2.2, 2.2, 3.8, 1.5), mgp = c(.8, .5, 0), cex = 1)
  form_panel(k[1], labels[1]); form_panel(k[2], labels[2])
  par(mar = c(1.6, 1.8, 2.2, 1.2), mgp = c(.5, .5, 0), cex = .85)
  for (nm in names(curves)) curve_panel(curves[[nm]], nm)
}
slide_png('tvar-monotonni', forms_with_curves(c('monotonni', 'monotonni_kles'), c('Rostoucí monotónní', 'Klesající monotónní'),
  list('Zrychlující se růst' = function(x) exp(.45 * x), 'S-křivka' = function(x) 1 / (1 + exp(-1.3 * (x - 5))),
       'Prahový' = function(x) pmax(0, x - 5))), 'nelin')
slide_png('tvar-nelinearni', forms_with_curves(c('obraceneU', 'U'), c('Obrácené U', 'Tvar U'),
  list('J-křivka' = function(x) (x - 3.5)^2, 'Obrácené J' = function(x) -(x - 3.5)^2,
       'Cyklický' = function(x) sin(2 * pi * x / 5))), 'nelin')
slide_png('anscombe', {
  par(mfrow = c(2, 2), mar = c(3.6, 3.6, 2.6, .8), mgp = c(2.2, .6, 0)); par(cex = 1.1)
  for (k in seq_along(ch10_same)) { d <- ch10_same[[k]]
    plot(d$x, d$y, type = 'n', xlab = 'X', ylab = 'Y', xlim = c(3, 20), ylim = c(3, 13), bty = 'l', main = '')
    pts(d$x, d$y, cex = 1.7)
    fl_title(main = paste0(c('I', 'II', 'III', 'IV')[k], ': *r* = ', num(ch10_same_r[[k]]))) }
}, 'grid')
ov_axes <- function(main) { axis(1, at = 1:7); axis(2, at = 1:7); fl_title(main = main) }
p_prekryvani_a <- function() {
  u <- unique(ch10_ov)
  plot(u$spanek, u$unava, xlim = c(.4, 7.6), ylim = c(.4, 7.6), xaxt = 'n', yaxt = 'n', bty = 'l', main = '',
       xlab = 'Kvalita spánku (1–7)', ylab = 'Únava během dne (1–7)', pch = 21, bg = ch10_fill, col = ch10_blue, cex = 1.5)
  ov_axes(paste0('Bez úpravy: jen ', ch10_ov_cells, ' viditelných bodů'))
}
p_prekryvani_c <- function() {
  plot(ch10_ov_jit$maly$x, ch10_ov_jit$maly$y, xlim = c(.4, 7.6), ylim = c(.4, 7.6), xaxt = 'n', yaxt = 'n', bty = 'l', main = '',
       xlab = 'Kvalita spánku (1–7)', ylab = 'Únava během dne (1–7)', pch = 16, col = adjustcolor(ch10_blue, .25), cex = 1.25)
  ov_axes(paste0('Jitter ±0,2 a průhlednost: *r* = ', num(ch10_ov_r)))
}
slide_png('prekryvani', { par(mfrow = c(1, 2), cex = 1); p_prekryvani_a(); p_prekryvani_c() }, 'pair')

# 2. Covariance and Pearson r -----------------------------------------------------------------------
slide_png('kvadranty', {
  d <- ch10_m6; s <- ch10_m6_dx * ch10_m6_dy
  plot(d$uzkost, d$vykon, type = 'n', xlim = c(8, 38), ylim = c(11, 28), bty = 'l', main = '',
       xlab = 'Úzkost X (body)', ylab = 'Výkon Y (body)')
  ch10_quadrants(d$uzkost, d$vykon)
  points(d$uzkost, d$vykon, pch = 21, bg = ifelse(s > 0, ch10_blue, ch10_orange), col = ch10_ink, cex = 2)
  text(d$uzkost, d$vykon, paste0(d$id, ': ', num(s, 0)), pos = c(4, 4, 4, 4, 2, 2), offset = .8, cex = .9)
  text(mean(d$uzkost), 11.4, '23', pos = 4, cex = .85, col = ch10_gray); text(37.8, mean(d$vykon), '19', adj = c(1, -.4), cex = .85, col = ch10_gray)
  fl_title(main = 'Součiny odchylek: součet −138')
})
# Covariance slide: the same six students with their covariance rectangles. Each rectangle spans from the point of
# the two means to the student's point, so its area is the product of the deviations; blue = positive, orange =
# negative. Rectangles are semi-transparent, so overlaps stay visible.
slide_png('kovariance', {
  d <- ch10_m6; s <- ch10_m6_dx * ch10_m6_dy; mx <- mean(d$uzkost); my <- mean(d$vykon)
  plot(d$uzkost, d$vykon, type = 'n', xlim = c(8, 38), ylim = c(11, 28), bty = 'l', main = '',
       xlab = 'Úzkost X (body)', ylab = 'Výkon Y (body)')
  col <- ifelse(s > 0, ch10_blue, ch10_orange)
  rect(mx, my, d$uzkost, d$vykon, col = adjustcolor(col, .22), border = adjustcolor(col, .8), lwd = 1.5)
  abline(v = mx, h = my, lty = 2, col = ch10_gray)
  points(d$uzkost, d$vykon, pch = 21, bg = col, col = ch10_ink, cex = 2)
  # each product inside its own rectangle, in the part no other rectangle covers (rectangle 5 lies inside 6, so its
  # label sits in its centre and the label of 6 in the part right of point 5); sign symbols in the quadrants
  stopifnot(identical(d$id, 1:6))
  lx <- c(15, 20.5, 21.5, 23.5, 26.5, 32); ly <- c(20.5, 23.5, 18, 20, 17, 16.5)
  text(lx, ly, num(s, 0), cex = c(1, 1, 1, .85, 1, 1), font = 2, col = col)
  text(c(36, 10, 36, 10), c(27, 12, 12, 27), c('+', '+', '−', '−'), cex = 2.2, font = 2,
       col = c(ch10_blue, ch10_blue, ch10_orange, ch10_orange))
  text(mx, 11.4, '23', pos = 4, cex = .85, col = ch10_gray); text(37.8, my, '19', adj = c(1, -.4), cex = .85, col = ch10_gray)
  fl_title(main = 'Plocha obdélníku = součin odchylek; součet −138')
}, 'square')

# 3. Rank coefficients ----------------------------------------------------------------------------------
slide_png('stres-spanek', {
  tab <- as.data.frame(table(ch10_ss$stres, ch10_ss$spanek)); tab <- tab[tab$Freq > 0, ]
  x <- as.numeric(as.character(tab$Var1)); y <- as.numeric(as.character(tab$Var2))
  plot(x, y, cex = 1.6 + 1.3 * (tab$Freq - 1), pch = 21, bg = ch10_fill, col = ch10_blue, xlim = c(0, 16), ylim = c(.6, 7.4),
       xlab = 'Vnímaný stres (body, 0–16)', ylab = 'Kvalita spánku (1–7)', main = '', bty = 'l', yaxt = 'n')
  axis(2, at = 1:7); text(x[tab$Freq > 1], y[tab$Freq > 1], tab$Freq[tab$Freq > 1], cex = .8, col = ch10_ink)
  legend('topright', legend = c('1 student', '2 studenti'), pt.cex = 1.6 + 1.3 * (0:1), pch = 21, pt.bg = ch10_fill, col = ch10_blue,
         bty = 'n', cex = .85, y.intersp = 1.5, x.intersp = 1.5)
  fl_title(main = paste0('30 studentů: *r*_{*s*} = ', num(ch10_ss_rs)))
})
p_poradi_hodnoty <- function() {
  d <- ch10_rt; plot(d$hodiny, d$ms, type = 'n', xlab = 'Trénink (hodiny)', ylab = 'Reakční doba (ms)', main = '', bty = 'l')
  pts(d$hodiny, d$ms, cex = 1.6); fl_title(main = paste0('Původní hodnoty: *r* = ', num(ch10_rt_r)))
}
p_poradi_poradi <- function() {
  d <- ch10_rt; plot(rank(d$hodiny), rank(d$ms), type = 'n', xlab = 'Pořadí tréninku', ylab = 'Pořadí reakční doby', main = '', bty = 'l')
  pts(rank(d$hodiny), rank(d$ms), cex = 1.6); fl_title(main = paste0('Pořadí: *r*_{*s*} = ', num(ch10_rt_rs)))
}
slide_png('poradi', { par(mfrow = c(1, 2), cex = 1); p_poradi_hodnoty(); p_poradi_poradi() }, 'pair')
slide_png('dvojice', {
  d <- ch10_m6; ij <- combn(6, 2); conc <- sign(d$uzkost[ij[1, ]] - d$uzkost[ij[2, ]]) * sign(d$vykon[ij[1, ]] - d$vykon[ij[2, ]]) > 0
  plot(d$uzkost, d$vykon, type = 'n', xlim = c(9, 37), ylim = c(12.5, 26.5), bty = 'l', main = '',
       xlab = 'Úzkost X (body)', ylab = 'Výkon Y (body)')
  o <- order(conc)
  segments(d$uzkost[ij[1, o]], d$vykon[ij[1, o]], d$uzkost[ij[2, o]], d$vykon[ij[2, o]],
           col = ifelse(conc[o], ch10_blue, adjustcolor(ch10_orange, .75)), lwd = ifelse(conc[o], 4, 1.8), lty = ifelse(conc[o], 1, 2))
  points(d$uzkost, d$vykon, pch = 21, bg = 'white', col = ch10_ink, cex = 3.2); text(d$uzkost, d$vykon, d$id, cex = .95, font = 2)
  legend('topright', legend = c(paste0('konkordantní: ', sum(conc)), paste0('diskordantní: ', sum(!conc))), col = c(ch10_blue, ch10_orange),
         lwd = c(4, 1.8), lty = c(1, 2), bty = 'n', cex = .9, seg.len = 2.5)
  fl_title(main = paste0('15 dvojic šesti studentů: τ_{*a*} = ', num(ch10_m6_tau[['tau_a']], 3)))
})

# 4. From sample to population ---------------------------------------------------------------------
# Slide 26: the four clouds of the chapter figure 'dvourozmerne' (same data, seed 9010) in a 2 x 2 grid on the right
# of the slide: the bivariate normal cloud and three forms of heteroscedasticity (widening, narrowing, wider in the
# middle). Axis titles only on the outer panels (y on the left column, x on the bottom row); all panels have the same
# margins, so the plot regions are equally large. The y range is narrower than in the chapter (all points lie within
# it), so the clouds are taller on the slide.
p_model_panel <- function(x, y, col, main, xlab = TRUE, ylab = TRUE) {
  par(mar = c(3.4, 4.4, 3.4, .8))
  plot(x, y, pch = 16, col = adjustcolor(col, .45), cex = .75, xlab = '', ylab = '', main = '', bty = 'l',
       xlim = c(-3.2, 3.2), ylim = c(-3.6, 4))
  fl_title(main = main, ylab = if (ylab) 'Y (*z*-skór)')
  if (xlab) fl_title(xlab = 'X (*z*-skór)', line = 2.2)
}
local({ y <- unlist(ch10_bvn[c('y', 'y2', 'y3', 'y4')]); stopifnot(min(y) > -3.6, max(y) < 4) })
slide_png('model', {
  par(mfrow = c(2, 2), cex = 1)
  p_model_panel(ch10_bvn$x, ch10_bvn$y, ch10_blue, 'Homoskedasticita:\nvšude stejná šířka', FALSE, TRUE)
  p_model_panel(ch10_bvn$x2, ch10_bvn$y2, ch10_orange, 'Heteroskedasticita:\nšířka roste s X', FALSE, FALSE)
  p_model_panel(ch10_bvn$x3, ch10_bvn$y3, ch10_orange, 'Heteroskedasticita:\nšířka klesá s X', TRUE, TRUE)
  p_model_panel(ch10_bvn$x4, ch10_bvn$y4, ch10_orange, 'Heteroskedasticita:\nširší uprostřed', TRUE, FALSE)
}, 'model4')
hist_r <- function(v, br, main, xlab, mark, lines = NULL) {
  hist(v, breaks = br, col = ch10_fill, border = 'white', main = '', xlab = '', ylab = 'Počet výběrů z 10 000')
  fl_title(main = main, xlab = xlab); abline(v = mark, col = ch10_orange, lwd = 3)
  if (!is.null(lines)) abline(v = lines, lty = 2, lwd = 2, col = ch10_gray)
}
slide_png('vyberove-r-0', hist_r(ch10_sim_r[, 'rho0'], seq(-1, 1, .025), 'ρ = 0, *n* = 20: prostředních 95 % mezi −0,45 a 0,43',
  'Výběrové *r*', 0, ch10_sim_sum[c('q025', 'q975'), 'rho0']), 'wide')
slide_png('vyberove-r-08', hist_r(ch10_sim_r[, 'rho08'], seq(-.2, 1, .02), 'ρ = 0,8, *n* = 20: šikmé rozdělení, delší levý chvost',
  'Výběrové *r*', .8, ch10_sim_sum[c('q025', 'q975'), 'rho08']), 'wide')
slide_png('fisher-krivka', {
  r <- seq(-.995, .995, length.out = 400)
  plot(r, atanh(r), type = 'l', lwd = 3, col = ch10_blue, xlab = '', ylab = '', bty = 'l', ylim = c(-3, 3), main = '')
  fl_title(main = 'Fisherova transformace natahuje okraje stupnice', xlab = 'Korelace *r*', ylab = 'Převedená hodnota *z*_{*r*}')
  abline(0, 1, lty = 3, lwd = 2, col = ch10_gray); abline(h = 0, v = 0, col = ch10_pale)
  points(c(ch10_uz_r, .8), atanh(c(ch10_uz_r, .8)), pch = 21, bg = ch10_orange, col = ch10_ink, cex = 1.8)
  fl_text(ch10_uz_r + .1, atanh(ch10_uz_r) - .75, paste0('*r* = ', num(ch10_uz_r, 3), '\n*z*_{*r*} = ', num(atanh(ch10_uz_r), 3)), adj = c(0, .5), cex = .9)
  fl_text(.8, atanh(.8), paste0('*r* = 0,8\n*z*_{*r*} = ', num(atanh(.8), 3)), pos = 2, offset = .9, cex = .9)
})
slide_png('fisher-z', {
  zv <- atanh(ch10_sim_r[, 'rho08'])
  hist(zv, breaks = seq(-.4, 2.8, .05), col = ch10_fill, border = 'white', main = '', xlab = '', ylab = 'Počet výběrů z 10 000')
  zz <- seq(-.4, 2.8, length.out = 300); lines(zz, 10000 * .05 * dnorm(zz, atanh(.8), 1 / sqrt(17)), col = ch10_ink, lwd = 2.4)
  abline(v = atanh(.8), col = ch10_orange, lwd = 3)
  fl_title(main = 'Tytéž výběry po transformaci: přibližně normální, směrodatná chyba 1/√17', xlab = 'Převedené *z*_{*r*}')
}, 'wide')
slide_png('permutace-presna', {
  tb <- as.numeric(sub(',', '.', names(ch10_t6_dist), fixed = TRUE)); fr <- as.vector(ch10_t6_dist)
  ext <- abs(tb) >= round(abs(ch10_t6_tau[['tau_b']]), 3) - 1e-9
  plot(tb, fr, type = 'h', lwd = 16, lend = 1, col = ifelse(ext, ch10_orange, ch10_mute), xlim = c(-1, 1), ylim = c(0, max(fr) * 1.2),
       bty = 'l', xaxt = 'n', xlab = '', ylab = 'Počet přiřazení', main = '')
  axis(1, at = seq(-1, 1, .25), labels = num(seq(-1, 1, .25)))
  text(tb[ext], fr[ext], fr[ext], pos = 3, cex = .95, col = ch10_orange, font = 2)
  fl_title(main = 'Všech 720 přiřazení: 48 stejně nebo více vzdálených od nuly než −0,741',
           xlab = 'τ_{*b*} pro jedno přiřazení hodnot kvality spánku')
}, 'wide')
slide_png('permutace', {
  v <- ch10_ss_1999$pm[, 2]; o <- ch10_ss_tau[['tau_b']]
  hist(v, breaks = seq(-.6, .6, .025), col = ch10_fill, border = 'white', xlab = '', ylab = 'Počet přeskupení z 1 999', main = '')
  abline(v = c(o, -o), col = ch10_orange, lwd = 3, lty = c(1, 2))
  text(o, par('usr')[4] * .9, paste0('pozorováno ', num(o)), pos = 2, cex = .95, col = ch10_orange)
  text(-o, par('usr')[4] * .9, paste0('zrcadlově ', num(-o)), pos = 4, cex = .95, col = ch10_orange)
  fl_title(main = 'τ_{*b*} v 1 999 přeskupeních: stejně nebo více vzdálených od nuly jen 9',
           xlab = 'τ_{*b*} po náhodném přeskupení hodnot kvality spánku')
}, 'wide')
slide_png('bootstrap', {
  v <- ch10_ss_1999$bt[, 2]; ci <- ch10_ss_1999$tb_ci
  hist(v, breaks = seq(-.9, .2, .025), col = ch10_fill, border = 'white', xlab = '', ylab = 'Počet výběrů z 1 999', main = '')
  abline(v = ci, col = ch10_blue, lwd = 3, lty = 2); abline(v = ch10_ss_tau[['tau_b']], col = ch10_orange, lwd = 3)
  text(ci, par('usr')[4] * .9, c(paste0('2,5. percentil\n', num(ci[1])), paste0('97,5. percentil\n', num(ci[2]))), pos = c(2, 4), cex = .95, col = ch10_blue)
  fl_title(main = paste0('τ_{*b*} v 1 999 bootstrapových výběrech (pozorováno ', num(ch10_ss_tau[['tau_b']]), ')'),
           xlab = 'τ_{*b*} v bootstrapovém výběru')
}, 'wide')

# 5. What changes a correlation --------------------------------------------------------------------------
otit <- c(zaklad = '20 bodů', krajni_x = 'A: krajní X, ve směru vztahu', kombinace = 'B: neobvyklá kombinace', obe = 'C: krajní X i Y, proti směru')
slide_png('odlehle', {
  par(mfrow = c(2, 2), mar = c(3.8, 4, 3.4, .8), mgp = c(2.4, .6, 0), cex = .95)
  for (k in names(ch10_otypes)) {
    d <- ch10_otypes[[k]]; n <- nrow(d); new <- k != 'zaklad' & seq_len(n) == n; s <- ch10_otypes_stat[, k]
    plot(d$x, d$y, type = 'n', xlim = c(25, 105), ylim = c(15, 85), xlab = 'X', ylab = 'Y', bty = 'l', main = '')
    points(d$x, d$y, pch = 21, bg = ifelse(new, ch10_orange, ch10_fill), col = ifelse(new, ch10_ink, ch10_blue), cex = ifelse(new, 2.4, 1.6))
    title(main = otit[[k]], line = 1.9, cex.main = 1, font.main = 2)
    fl_title(main = paste0('*r* = ', num(s[['r']]), ', *r*_{*s*} = ', num(s[['rs']])), line = .5, cex.main = 1)
  }
}, 'grid')
p_omezeni <- function() {
  d <- ch10_rr; adm <- d$test >= ch10_rr_cut
  plot(d$test, d$prospech, pch = 16, col = ifelse(adm, ch10_blue, adjustcolor(ch10_mute, .8)), cex = 1.1, bty = 'l', main = '',
       xlab = 'Přijímací test (body)', ylab = 'Výsledky v 1. ročníku (body)')
  abline(v = ch10_rr_cut, lty = 2, col = ch10_gray)
  title(main = 'Omezení rozsahu', line = 1.9, cex.main = 1, font.main = 2)
  fl_title(main = paste0('všech 200: *r* = ', num(ch10_rr_r[['vse']]), '; 62 přijatých: ', num(ch10_rr_r[['prijati']])), line = .5, cex.main = .85)
}
p_krajni <- function() {
  d <- ch10_rr; ext <- d$test <= quantile(d$test, .15) | d$test >= quantile(d$test, .85)
  plot(d$test, d$prospech, pch = 16, col = ifelse(ext, ch10_orange, adjustcolor(ch10_mute, .8)), cex = 1.1, bty = 'l', main = '',
       xlab = 'Přijímací test (body)', ylab = 'Výsledky v 1. ročníku (body)')
  title(main = 'Krajní skupiny', line = 1.9, cex.main = 1, font.main = 2)
  fl_title(main = paste0('64 uchazečů: *r* = ', num(ch10_rr_r[['extremy']])), line = .5, cex.main = 1)
}
p_slouceni <- function() {
  g <- ch10_cg; m <- g$trida == 'mladší'
  plot(g$slova, g$rychlost, pch = ifelse(m, 21, 24), bg = ifelse(m, ch10_fill, ch10_sand), col = ifelse(m, ch10_blue, ch10_orange), cex = 1.5,
       bty = 'l', main = '', xlab = 'Slovní zásoba (body)', ylab = 'Rychlost čtení (slov za minutu)', ylim = c(28, 118))
  # direct labels instead of a legend, placed in the empty corners of the plot
  text(min(g$slova), 31, 'mladší třída', adj = c(0, .5), col = ch10_blue, cex = .95, font = 2)
  text(max(g$slova), 115, 'starší třída', adj = c(1, .5), col = ch10_orange, cex = .95, font = 2)
  title(main = 'Sloučení skupin', line = 1.9, cex.main = 1, font.main = 2)
  fl_title(main = paste0('celkem *r* = ', num(ch10_cg_r[['vse']]), '; uvnitř ', num(ch10_cg_r[['mladsi']]), ' a ', num(ch10_cg_r[['starsi']])), line = .5, cex.main = .85)
}
slide_png('faktory', { par(mfrow = c(1, 3), mar = c(4.4, 4.6, 3.6, .8)); par(cex = 1.1); p_omezeni(); p_krajni(); p_slouceni() }, 'row3')
rel_plot <- function(x, y, col, xl, yl, main) {
  plot(x, y, pch = 16, col = adjustcolor(col, .5), cex = 1.05, xlim = c(-4.2, 4.2), ylim = c(-4.2, 4.2), xlab = xl, ylab = yl, bty = 'l', main = '')
  fl_title(main = main)
}
slide_png('reliabilita', { par(mfrow = c(1, 2), cex = 1)
  rel_plot(ch10_rel_sim$tx, ch10_rel_sim$ty, ch10_blue, 'Pravý skór X', 'Pravý skór Y', paste0('Pravé skóry: *r* = ', num(ch10_rel_sim_r[['prave']])))
  rel_plot(ch10_rel_sim$x, ch10_rel_sim$y, ch10_orange, 'Naměřený skór X', 'Naměřený skór Y', paste0('Reliabilita 0,6: *r* = ', num(ch10_rel_sim_r[['namerene']])))
}, 'pair')
slide_png('shoda-hodnot', {
  d <- ch10_rat
  plot(d$A, d$B, type = 'n', xlim = c(8, 24), ylim = c(8, 24), asp = 1, xlab = 'Hodnotitelka A (body)', ylab = 'Hodnotitel B (body)', main = '', bty = 'l')
  abline(0, 1, lty = 2, col = ch10_gray); text(20.6, 19.6, 'shodné hodnoty', srt = 45, cex = .85, col = ch10_gray)
  pts(d$A, d$B, cex = 1.9)
  fl_title(main = paste0('Osm esejí: *r* = ', num(ch10_rat_r), ', B dává o 3 až 5 bodů víc'))
}, 'square')

# 6. Practice: task 1 (four new authored data sets) and task 6 (summary only) -------------------------------
set.seed(61147)
u1 <- local({ n <- 30
  a <- data.frame(x = sort(sample(1:10, n, TRUE))); a$y <- pmin(20, round(20 - 15 * exp(-.4 * a$x) + rnorm(n, 0, 1.2)))
  b <- data.frame(x = sample(1:10, n, TRUE)); b$y <- pmin(10, pmax(1, round(8.5 - .32 * (b$x - 5.5)^2 + rnorm(n, 0, .8))))
  cc <- data.frame(x = round(runif(n - 1, 6, 9), 1), y = round(rnorm(n - 1, 50, 6))); cc <- rbind(cc, data.frame(x = 3, y = 18))
  d <- rbind(data.frame(g = 2, x = round(rnorm(15, 128, 5)), y = round(rnorm(15, 40, 6))),
             data.frame(g = 6, x = round(rnorm(15, 150, 6)), y = round(rnorm(15, 70, 6))))
  list(A = a, B = b, C = cc, D = d) })
u1_stat <- sapply(u1, function(d) c(r = ch10_r(d$x, d$y), rs = ch10_rs(d$x, d$y)))
u1_d_in <- sapply(split(u1$D, u1$D$g), function(d) ch10_r(d$x, d$y))
slide_png('uloha-1', {
  par(mfrow = c(2, 2), mar = c(4.2, 4.4, 2.6, 1), mgp = c(2.6, .7, 0), cex = .95)
  lab <- list(A = c('Počet opakování seznamu', 'Vybavená slova'), B = c('Tréma před vystoupením (1–10)', 'Hodnocení vystoupení (1–10)'),
              C = c('Spánek před testem (hodiny)', 'Skóre pozornosti'), D = c('Výška dítěte (cm)', 'Slovní zásoba (body)'))
  for (k in names(u1)) { d <- u1[[k]]
    plot(d$x, d$y, type = 'n', xlab = lab[[k]][1], ylab = lab[[k]][2], bty = 'l', main = '')
    if (k == 'D') points(d$x, d$y, pch = ifelse(d$g == 2, 21, 24), bg = ifelse(d$g == 2, ch10_fill, ch10_sand), col = ifelse(d$g == 2, ch10_blue, ch10_orange), cex = 1.3)
    else pts(jitter(d$x, .4), d$y, cex = 1.3)
    title(main = k, adj = 0, font.main = 2, cex.main = 1.2) }
}, 'task')
set.seed(61002)
u6 <- local({ n <- 25; z <- rnorm(n)
  h <- pmax(2, round(14 + 6 * z + rnorm(n, 0, 6))); o <- pmin(20, pmax(0, round(9 + .5 * z + rnorm(n, 0, 3.2))))
  h[25] <- 300; o[25] <- 19; data.frame(hodiny = h, osamelost = o) })
u6_s <- rbind(vsichni = c(ch10_pearson(ch10_r(u6$hodiny, u6$osamelost), 25), rs = ch10_rs(u6$hodiny, u6$osamelost)),
              bez = c(ch10_pearson(ch10_r(u6$hodiny[-25], u6$osamelost[-25]), 24), rs = ch10_rs(u6$hodiny[-25], u6$osamelost[-25])))
options(OutDec = '.')
cat('Forms of relationship (slides 6-8): r and r_s printed above\n')
cat('Task 1: r and r_s by panel\n'); print(round(u1_stat, 3)); cat('D within groups (2nd, 6th grade):', round(u1_d_in, 3), '\n')
cat('Task 6: 25 students, hours on social networks per week and loneliness; person 25 = 300 h\n')
print(round(u6_s[, c('r', 'n', 't', 'p', 'dolni', 'horni', 'rs')], 4))
cat('Task 6 without person 25: hours', paste(range(u6$hodiny[-25]), collapse = '-'), '; loneliness', paste(range(u6$osamelost), collapse = '-'), '\n')
cat('SVG files:', length(list.files(out_dir, '[.]svg$')), 'in', out_dir, '\n')
options(old_options)
