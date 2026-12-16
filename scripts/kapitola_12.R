# Figures for the picture questions of chapter 12 (practice questions, R94); base R, UTF-8, deterministic.
# The data are authored teaching models. Pearson r of the panels is set exactly by construction
# (residuals orthogonal to x), so the values in the solutions do not depend on the random draw.
# CH12_PNG=1 writes PNG copies to tmp/chapter-12-png/ for inspection only.
# The values quoted in quarto/kapitola_12.qmd are checked in quarto/_verification/check-chapter-12.R,
# which sources this file with CH12_NOFIG=1.
ch12_out <- 'assets/chapter-12/plots'
dir.create(ch12_out, recursive = TRUE, showWarnings = FALSE)
ch12_blue <- '#245D78'; ch12_fill <- '#B8DDE8'; ch12_ink <- '#223744'; ch12_pale <- '#E1E8EB'
ch12_draw <- function(name, code, width = 6, height = 4.2) {
  if (nzchar(Sys.getenv('CH12_NOFIG'))) return(invisible(NULL))
  if (nzchar(Sys.getenv('CH12_PNG'))) { dir.create('tmp/chapter-12-png', recursive = TRUE, showWarnings = FALSE)
    png(file.path('tmp/chapter-12-png', paste0(name, '.png')), width = width, height = height, units = 'in', res = 110, family = 'sans', bg = 'white') }
  else svg(file.path(ch12_out, paste0(name, '.svg')), width = width, height = height, family = 'sans', bg = 'white')
  par(mar = c(4.5, 4.7, 2.2, .8), mgp = c(2.8, .7, 0), las = 1, col.axis = ch12_ink, col.lab = ch12_ink, fg = ch12_ink, cex = .9)
  force(code); dev.off()
}
ch12_z <- function(v) (v - mean(v)) / sd(v)
# y with sample correlation exactly r to x: noise made orthogonal to x, then standardized.
ch12_exact <- function(x, r, noise) {
  e <- ch12_z(resid(lm(noise ~ x))); r * ch12_z(x) + sqrt(1 - r^2) * e
}
ch12_points <- function(x, y, ...) {
  plot(x, y, type = 'n', ...)
  abline(h = axTicks(2), v = axTicks(1), col = ch12_pale, lwd = .8)
  points(x, y, pch = 21, col = ch12_blue, bg = ch12_fill, cex = 1.05, lwd = .9)
  box(col = ch12_ink)
}

# Closed question: practice and the time to see the hidden figure in an ambiguous picture.
# Negative, monotonic but not linear (fast improvement first, then levelling off), tight.
set.seed(20261215)
ch12_trenink <- sort(round(runif(60, 0, 20)))
ch12_cas <- round(5 + 22 * exp(-ch12_trenink / 4) + rnorm(60, 0, 1.1), 1)
ch12_vztah <- c(r = cor(ch12_trenink, ch12_cas), rs = cor(ch12_trenink, ch12_cas, method = 'spearman'))
ch12_draw('vztah-trenink', ch12_points(ch12_trenink, ch12_cas, xlim = c(0, 20), ylim = c(0, 30),
  xlab = 'Počet předchozích tréninků', ylab = 'Doba do rozpoznání obrazce (s)'))

# Open question: four studies on nostalgia (horizontal axis) and four other variables, 50 people each.
# A: r = 0.80, B: r = -0.40, C: r = 0, D: inverted U with r = 0.
set.seed(20261216)
ch12_n <- 50
ch12_x <- round(runif(ch12_n, 0, 30), 1)
ch12_panely <- list(
  A = list(y = 20 + 5 * ch12_exact(ch12_x, .80, rnorm(ch12_n)), lab = 'Smysluplnost života (body)'),
  B = list(y = 25 + 6 * ch12_exact(ch12_x, -.40, rnorm(ch12_n)), lab = 'Osamělost (body)'),
  C = list(y = 172 + 8 * ch12_exact(ch12_x, 0, rnorm(ch12_n)), lab = 'Výška postavy (cm)')
)
ch12_u <- -(ch12_x - 15)^2 / 12 + rnorm(ch12_n, 0, 1.6)
ch12_u <- resid(lm(ch12_u ~ ch12_x)); ch12_u <- 20 + 4 * ch12_u / sd(ch12_u)
ch12_panely$D <- list(y = ch12_u, lab = 'Pocit klidu (body)')
ch12_odhad <- sapply(ch12_panely, function(p) cor(ch12_x, p$y))
ch12_draw('odhad-r', {
  par(mfrow = c(2, 2), mar = c(4.2, 4.8, 2.2, .8), cex = 1)
  for (k in names(ch12_panely)) {
    ch12_points(ch12_x, ch12_panely[[k]]$y, xlim = c(0, 30), xlab = 'Nostalgie (body)', ylab = ch12_panely[[k]]$lab)
    title(main = k, adj = 0, font.main = 2, cex.main = 1.1, col.main = ch12_ink)
  }
}, width = 7.2, height = 6.4)

# The same ten pairs of scores in each panel, with one additional observation.
ch12_body <- data.frame(x = 8:17, y = c(9, 12, 8, 13, 10, 15, 11, 16, 13, 17))
ch12_navic <- data.frame(x = c(12, 39, 38), y = c(38, 0, 37), row.names = c('I', 'II', 'III'))
ch12_korelace <- function(d) cor(d$x, d$y)
ch12_s_bodem <- sapply(1:3, function(i) ch12_korelace(rbind(ch12_body, ch12_navic[i, ])))
ch12_bez_bodu <- ch12_korelace(ch12_body)
ch12_draw('vliv-bodu', {
  par(mfrow = c(1, 3), mar = c(3.2, 2.4, 1.8, .6), mgp = c(1.8, .4, 0),
      oma = c(.2, 1.5, 0, 0), cex = .95, tcl = -.2)
  for (i in 1:3) {
    ch12_points(ch12_body$x, ch12_body$y, xlim = c(0, 40), ylim = c(0, 40),
                xlab = 'První měření', ylab = '', asp = 1)
    points(ch12_navic$x[i], ch12_navic$y[i], pch = 23, bg = '#E88737', col = '#873D10', cex = 1.5)
    title(main = rownames(ch12_navic)[i], cex.main = 1, col.main = ch12_ink, line = .3)
  }
  mtext('Druhé měření', side = 2, outer = TRUE, las = 0, line = .1, cex = .94)
}, width = 8.4, height = 3.25)

# Chronotype scores. Left endpoints are included, including the score 15.
ch12_skory <- c(1,2,3,4,5,5,6,6,7,7,8,8,9,9,10,11,12,12,13,14,15,17,19,21,32)
ch12_hist <- hist(ch12_skory, breaks = seq(0,35,5), right = FALSE, plot = FALSE)
ch12_draw('chronotyp', {
  par(mar = c(4.2,4.2,.6,.6), xaxs = 'i', yaxs = 'i')
  plot(ch12_hist, axes = FALSE, main = '', ylim = c(0,10.5), xlim = c(0,35),
       xlab = 'Skór chronotypu (body)', ylab = 'Absolutní četnost',
       col = ch12_fill, border = ch12_blue)
  axis(1, at = ch12_hist$breaks)
  axis(2, at = 0:10)
  abline(h = 1:10, col = '#245D7830', lty = 3)
}, height = 3.8)
