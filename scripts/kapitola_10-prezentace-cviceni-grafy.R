# Helper graphs for the Excel exercises of the chapter 10 presentation
# (presentations/kapitola_10/kapitola_10_korelace_cviceni.xlsx, sheets U1 to U4).
# Inputs are read from the workbook, so the graphs follow its data. Needs the readxl package and the
# STIX Two Math font for statistical symbols (R89, scripts/figure-labels.R).
# Run from the project root: Rscript scripts/kapitola_10-prezentace-cviceni-grafy.R
# Output: presentations/kapitola_10/kapitola_10_korelace_cviceni_grafy.pdf, one page per sheet (16:9).
suppressPackageStartupMessages(library(readxl))
source('scripts/figure-labels.R', encoding = 'UTF-8')
wb <- 'presentations/kapitola_10/kapitola_10_korelace_cviceni.xlsx'
out_file <- 'presentations/kapitola_10/kapitola_10_korelace_cviceni_grafy.pdf'
old_options <- options(OutDec = ',')

cells <- function(sheet, range) {
  x <- read_excel(wb, sheet = sheet, range = range, col_names = FALSE, .name_repair = 'minimal')
  matrix(as.numeric(unlist(x, use.names = FALSE)), nrow = nrow(x))
}
u1 <- cells('U1_pearson', 'D4:E11'); u2 <- cells('U2_spearman', 'D4:E13'); u3 <- cells('U3_kendall', 'D4:E9'); u4 <- cells('U4_test_interval', 'D4:E5')
stopifnot(!anyNA(c(u1, u2, u3, u4)), nrow(u1) == 8, nrow(u2) == 10, nrow(u3) == 6)

# Chapter palette (scripts/kapitola_10.R) ------------------------------------------
c_blue <- '#245D78'; c_orange <- '#B54E24'; c_fill <- '#B8DDE8'; c_gray <- '#4D5A63'; c_pale <- '#E1E8EB'; c_ink <- '#223744'; c_mute <- '#A9BAC3'
num <- function(x, digits = 3) sub('^-', '−', formatC(x + sign(x) * 1e-12, format = 'f', digits = digits, decimal.mark = ','))
eq_p <- function(p) if (p < .001) '*p* < 0,001' else paste0('*p* = ', num(p, 3))
cov_ <- function(x, y) sum((x - mean(x)) * (y - mean(y))) / (length(x) - 1)
r_ <- function(x, y) cov_(x, y) / (sd(x) * sd(y))
rs_ <- function(x, y) r_(rank(x), rank(y))
tau_ <- function(x, y) { ij <- combn(length(x), 2); p <- sign(x[ij[2, ]] - x[ij[1, ]]) * sign(y[ij[2, ]] - y[ij[1, ]])
  n0 <- ncol(ij); tx <- sum(x[ij[2, ]] == x[ij[1, ]]); ty <- sum(y[ij[2, ]] == y[ij[1, ]])
  list(nc = sum(p > 0), nd = sum(p < 0), tx = tx, ty = ty, n0 = n0, ta = (sum(p > 0) - sum(p < 0)) / n0,
       tb = (sum(p > 0) - sum(p < 0)) / sqrt((n0 - tx) * (n0 - ty)), ij = ij, p = p) }

# Page frame: graphs on the left, explanatory panel on the right -------------------
set.seed(1010)  # jitter of the sleep hours in U2
frame <- function(widths) { layout(matrix(seq_along(widths), 1), widths = widths); par(las = 1, col.axis = c_ink, col.lab = c_ink, fg = c_ink, cex = 1.05, mgp = c(2.9, .7, 0)) }
heading <- function(title, subtitle = NULL) {
  fl_title(main = title, line = 2.4, adj = 0, cex.main = 1.12, col.main = c_ink)
  if (!is.null(subtitle)) fl_mtext(subtitle, side = 3, line = .9, adj = 0, cex = .88, col = c_gray)
}
panel <- function(items) {
  par(mar = c(4.6, .6, 4.6, .6)); plot.new(); plot.window(c(0, 1), c(0, 1)); y <- .98
  for (it in items) {
    if (is.null(it$text)) { y <- y - .035; next }
    nl <- length(strsplit(it$text, '\n')[[1]])
    fl_text(0, y, it$text, adj = c(0, 1), cex = if (isTRUE(it$head)) 1 else .92, font = if (isTRUE(it$head)) 2 else 1, col = if (is.null(it$col)) c_ink else it$col)
    y <- y - .047 * nl - .02
  }
}
H <- function(text) list(text = text, head = TRUE); T <- function(text, col = NULL) list(text = text, col = col); G <- list()

page_u1 <- function() {
  x <- u1[, 1]; y <- u1[, 2]; d <- (x - mean(x)) * (y - mean(y))
  frame(c(2.6, 1.3)); par(mar = c(4.6, 4.8, 4.6, 1))
  plot(x, y, type = 'n', xlim = c(2, 15), ylim = c(10, 25), bty = 'l', xlab = 'Hodiny učení X', ylab = 'Body v testu Y')
  abline(v = mean(x), h = mean(y), lty = 2, col = c_gray)
  points(x, y, pch = 16, col = ifelse(d >= 0, c_blue, c_orange), cex = 2)
  text(x, y, paste0(seq_along(x), ': ', num(d, 0)), pos = 4, offset = .8, cex = .85)
  heading('U1: doba učení a body v testu', 'přerušovaně průměry; u bodu číslo studenta a součin odchylek (modře kladný, oranžově záporný)')
  panel(list(H('Kovariance'), T(paste0('součet součinů ', num(sum(d), 0), '; *n* − 1 = ', length(x) - 1)), T(paste0('*s*_{*xy*} = ', num(cov_(x, y)))), G,
    H('Pearsonovo *r*'), T(paste0('*s*_{*x*} = ', num(sd(x)), ', *s*_{*y*} = ', num(sd(y)))), T(paste0('*r* = ', num(r_(x, y)))), G,
    H('Čeho si všimnout'), T('Téměř všechny součiny jsou kladné.', c_gray), T(paste0('Student 8 tvoří ', num(max(d), 0), ' z ', num(sum(d), 0), ',\npolovinu součtu.'), c_gray),
    T('Po převodu bodů na procenta\nse kovariance zčtyřnásobí, *r* ne.', c_gray)))
}

page_u2 <- function() {
  x <- u2[, 1]; y <- u2[, 2]; n <- length(x); k <- n
  frame(c(1.3, 1.3, 1.3)); par(mar = c(4.6, 4.8, 4.6, 1))
  plot(x, y, type = 'n', xlim = c(4.5, 9.5), bty = 'l', xlab = 'Spánek X (hodiny)', ylab = 'Reakční doba Y (ms)')
  points(jitter(x, .3), y, pch = 16, col = ifelse(seq_len(n) == k, c_orange, c_blue), cex = 1.8)
  heading('U2: původní hodnoty', paste0('*r* = ', num(r_(x, y)), '; bez studenta 10 *r* = ', num(r_(x[-k], y[-k]))))
  plot(rank(x), rank(y), type = 'n', xlim = c(.5, 10.5), ylim = c(.5, 10.5), bty = 'l', xlab = 'Pořadí X', ylab = 'Pořadí Y')
  points(rank(x), rank(y), pch = 16, col = ifelse(seq_len(n) == k, c_orange, c_blue), cex = 1.8)
  heading('Pořadí', paste0('*r*_{*s*} = ', num(rs_(x, y)), '; bez studenta 10 *r*_{*s*} = ', num(rs_(x[-k], y[-k]))))
  panel(list(H('Student 10 (oranžově)'), T(paste0('spánek ', x[k], ' h, reakční doba ', format(y[k], big.mark = ' '), ' ms')), T('výpadek pozornosti při úloze'), G,
    H('Spearmanův koeficient'), T(paste0('průměr pořadí ', num((n + 1) / 2, 1))), T(paste0('*r*_{*s*} = ', num(rs_(x, y)))), G,
    H('Čeho si všimnout'), T('Jediný bod obrátí znaménko\nPearsonova *r*.', c_gray), T('V pořadí dostane jen pořadí 10,\nale u 10 lidí má stále velký vliv.', c_gray),
    T('Uvést výsledek s ním i bez něj.', c_gray)))
}

page_u3 <- function() {
  x <- u3[, 1]; y <- u3[, 2]; t <- tau_(x, y); ij <- t$ij; o <- order(t$p)
  frame(c(2.6, 1.3)); par(mar = c(4.6, 4.8, 4.6, 1))
  plot(x, y, type = 'n', xlim = c(0, 8), ylim = c(1.5, 5.5), bty = 'l', xlab = 'Počet kamarádů X', ylab = 'Spokojenost se školou Y (1–5)', yaxt = 'n'); axis(2, at = 1:5)
  segments(x[ij[1, o]], y[ij[1, o]], x[ij[2, o]], y[ij[2, o]], col = c(c_orange, c_mute, c_blue)[sign(t$p[o]) + 2], lwd = c(2.5, 2, 3)[sign(t$p[o]) + 2], lty = c(2, 3, 1)[sign(t$p[o]) + 2])
  points(x, y, pch = 21, bg = 'white', col = c_ink, cex = 3); text(x, y, seq_along(x), cex = .9, font = 2)
  legend('bottomright', c(paste0('konkordantní: ', t$nc), paste0('diskordantní: ', t$nd), paste0('shoda v X nebo Y: ', t$tx + t$ty)),
         col = c(c_blue, c_orange, c_mute), lwd = c(3, 2.5, 2), lty = c(1, 2, 3), bty = 'n', cex = .9, seg.len = 2.5)
  heading('U3: všech 15 dvojic šesti dětí', 'čísla v kroužcích jsou čísla dětí')
  panel(list(H('Počty dvojic'), T(paste0('*n*_{*c*} = ', t$nc, ', *n*_{*d*} = ', t$nd)), T(paste0('*t*_{*x*} = ', t$tx, ', *t*_{*y*} = ', t$ty, ', *n*_{0} = ', t$n0)), G,
    H('Kendallovo τ'), T(paste0('τ_{*a*} = ', t$nc - t$nd, '/', t$n0, ' = ', num(t$ta))), T(paste0('τ_{*b*} = ', num(t$tb))), G,
    H('Čeho si všimnout'), T('Dvojice se shodou nejsou ani\nkonkordantní, ani diskordantní.', c_gray), T('τ_{*b*} je proto větší než τ_{*a*}.', c_gray)))
}

page_u4 <- function() {
  r <- u4[1, ]; n <- u4[2, ]; z <- atanh(r); se <- 1 / sqrt(n - 3); lo <- tanh(z - qnorm(.975) * se); hi <- tanh(z + qnorm(.975) * se)
  t <- r * sqrt(n - 2) / sqrt(1 - r^2); p <- 2 * pt(-abs(t), n - 2)
  frame(c(2.6, 1.3)); par(mar = c(4.6, 9, 4.6, 1))
  plot(NA, xlim = c(-.3, .8), ylim = c(.4, 2.6), yaxt = 'n', bty = 'l', xlab = '', ylab = '')
  fl_title(xlab = 'Korelace v populaci ρ'); axis(2, at = 2:1, labels = paste0('Studie ', c('A', 'B'), '\n', n, ' lidí'), tick = FALSE)
  abline(v = 0, lty = 2, col = c_gray)
  for (j in 1:2) { yy <- 3 - j; segments(lo[j], yy, hi[j], yy, col = c_blue, lwd = 5, lend = 1); points(r[j], yy, pch = 21, bg = 'white', col = c_blue, cex = 1.8, lwd = 2)
    text(hi[j], yy, paste0('(', num(lo[j]), '; ', num(hi[j]), ')'), pos = 4, cex = .9, col = c_blue) }
  heading('U4: stejné *r* = 0,30, různý počet lidí', '95% intervaly přes Fisherovu transformaci; kroužek = výběrové *r*')
  panel(list(H('Studie A'), T(paste0('*t* = ', num(t[1], 2), ', ', n[1] - 2, ' st. v.; ', eq_p(p[1]))), T('H_{0} nezamítáme'), G,
    H('Studie B'), T(paste0('*t* = ', num(t[2], 2), ', ', n[2] - 2, ' st. v.; ', eq_p(p[2]))), T('H_{0} zamítáme'), G,
    H('Čeho si všimnout'), T('Oba intervaly jsou kolem 0,30\nnesouměrné: k nule sahají dál.', c_gray), T('Čtyřnásobný výběr zúží\ninterval asi na polovinu.', c_gray)))
}

cairo_pdf(out_file, width = 13.33, height = 7.5, onefile = TRUE, family = 'Arial')
fl_check_font()
page_u1(); page_u2(); page_u3(); page_u4()
invisible(dev.off())
options(old_options)
cat('Saved', out_file, '\n')
