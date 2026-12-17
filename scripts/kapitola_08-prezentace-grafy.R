# Graphs for three slides of the chapter 8 presentation (presentations/kapitola_08/), redrawn in the size of their
# place on the slide with larger labels (R98) and statistical symbols in the math font (R89). The other graphs of
# the presentation are the chapter figures as the author placed them and need no symbols. Data, seeds and
# calculations come from scripts/kapitola_08.R, so every value agrees with the chapter; sourcing it also redraws the
# chapter figures (assets/chapter-08/plots, gitignored).
#   slide 16  pomer-skupin  three panels side by side under the text (chapter: one panel on top, two below)
#   slide 19  dve-skupiny   only the left panel of the chapter figure (both groups), taller and with larger labels
#   slide 27  zmeny-skupin  the chapter figure unchanged (p in the math font since R89)
# Run from the project root with R 4.5.1: Rscript scripts/kapitola_08-prezentace-grafy.R
# Output: SVG files in tmp/chapter08-presentation/img/; the PPTX gets PNG versions (white background, 300 dpi).
# Sizes are the centimetres of the picture frame on the 42.33 x 23.81 cm slide; text sizes are points on the slide.
# Needs the STIX Two Math font (R89, docs/PROVOZ.md).
source('scripts/kapitola_08.R', encoding = 'UTF-8')
old_options <- options(OutDec = ',')
out_dir <- 'tmp/chapter08-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
slide_svg <- function(name, code, w_cm, h_cm, pointsize = 16) {
  svg(file.path(out_dir, paste0(name, '.svg')), width = w_cm / 2.54, height = h_cm / 2.54, family = 'sans', bg = 'white', pointsize = pointsize)
  fl_check_font()
  par(las = 1, col.axis = ch8_ink, col.lab = ch8_ink, fg = ch8_ink, col.main = ch8_ink, cex = 1)
  force(code); dev.off()
  invisible(name)
}

# Slide 16: standard error of the difference by the ratio of group sizes, three panels in one row ---------------
slide_svg('pomer-skupin', {
  x <- seq_len(nrow(ch8_pomer)); pm <- ch8_pomer
  # Only the first panel carries the y-axis title; the tick labels stay in every panel (same scale 0-7).
  layout(matrix(1:3, 1), widths = c(1.2, 1, 1)); par(cex = 1)
  panel <- function(main, se, se_pool = NULL, first = FALSE) {
    par(mar = c(4.7, if (first) 4.6 else 2.4, 2.6, .6), mgp = c(2.9, .6, 0))
    plot(NA, xlim = c(.55, max(x) + .45), ylim = c(0, 7.2), xaxt = 'n', xlab = '', ylab = '', bty = 'l', cex.axis = .9)
    if (first) title(ylab = 'Směrodatná chyba rozdílu průměrů (body)', cex.lab = .95)
    fl_title(main = main, cex.main = 1)
    # Group sizes without the parentheses of the chapter figure, so that the larger labels do not touch.
    axis(1, at = x, labels = paste0(pm$pomer, '\n', pm$n1, ' a ', pm$n2), padj = .5, cex.axis = .85, gap.axis = -1)
    mtext('Poměr velikostí skupin (celkem 90 lidí)', 1, 3.4, cex = .9)
    up <- if (is.null(se_pool)) rep(TRUE, length(x)) else se >= se_pool - 1e-9  # higher point labelled above
    off_above <- .5; off_below <- -.72
    if (!is.null(se_pool)) {
      lines(x, se_pool, lwd = 2.6, lty = 2, col = ch8_gray, type = 'b', pch = 4, cex = 1.3)
      text(x, se_pool + ifelse(up, off_below, off_above), ch8_num(se_pool), cex = .85, col = ch8_gray)
    }
    lines(x, se, lwd = 3, col = ch8_orange, type = 'b', pch = 21, bg = 'white', cex = 1.5)
    text(x, se + ifelse(up, off_above, off_below), ch8_num(se), cex = .85, col = ch8_orange, font = 2)
  }
  leg <- function() legend('bottomright', c('skutečná směrodatná chyba', 'podle společného odhadu rozptylu'), col = c(ch8_orange, ch8_gray),
                           lty = c(1, 2), pch = c(21, 4), pt.bg = 'white', lwd = c(3, 2.6), bty = 'n', cex = .8, inset = c(0, .02))
  panel('Stejné σ = 10 v obou populacích', pm$se_shodne, first = TRUE)
  # With equal sigmas the pooled-variance value equals the true standard error.
  legend('bottomright', 'skutečná směrodatná chyba\n(= podle společného odhadu)', col = ch8_orange, lty = 1, pch = 21, pt.bg = 'white', lwd = 3,
         bty = 'n', cex = .8, inset = c(0, .02))
  panel('Menší skupina σ = 20, větší σ = 10', pm$se_mala_var, pm$se_mala_var_pool); leg()
  panel('Větší skupina σ = 20, menší σ = 10', pm$se_velka_var, pm$se_velka_var_pool); leg()
}, 34.0, 15.3)

# Slide 19: both groups of variant B (left panel of the chapter figure) ------------------------------------------
slide_svg('dve-skupiny', {
  par(mar = c(4.6, 4.4, 2.6, .6), mgp = c(2.8, .7, 0))
  plot(NA, xlim = c(.45, 2.55), ylim = c(18, 72), xaxt = 'n', xlab = '', ylab = 'Skór pozornosti (body)', bty = 'l', cex.axis = .95)
  fl_title(main = 'Dvě skupiny různé velikosti a variability', cex.main = 1)
  fl_axis(1, at = 1:2, labels = c('běžný spánek\n*n* = 30', 'krátký spánek\n*n* = 12'), cex.axis = .95)
  boxplot(list(ch8_sk_bezny, ch8_sk_kratky), at = 1:2, add = TRUE, axes = FALSE, boxwex = .5,
          col = c(adjustcolor(ch8_fill, .6), adjustcolor(ch8_sand, .9)), border = ch8_gray, outline = FALSE, lwd = 1.4)
  # Same horizontal jitter as the chapter figure (seed 9; 30 values, then 12).
  set.seed(9)
  points(1 + runif(30, -.17, .17), ch8_sk_bezny, pch = 21, bg = ch8_blue, col = ch8_ink, cex = 1.35)
  points(2 + runif(12, -.17, .17), ch8_sk_kratky, pch = 21, bg = ch8_orange, col = ch8_ink, cex = 1.35)
}, 16.6, 17.2)

# Slide 27: the chapter figure itself ----------------------------------------------------------------------------
file.copy(file.path(ch8_out, 'zmeny-skupin.svg'), file.path(out_dir, 'zmeny-skupin.svg'), overwrite = TRUE)

options(old_options)
cat('Grafy pro slidy:', paste(list.files(out_dir, '\\.svg$'), collapse = ', '), '\n')
