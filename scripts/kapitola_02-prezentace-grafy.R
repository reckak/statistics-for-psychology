# Graphs for the slides of the chapter 2 presentation (presentations/kapitola_02/), R98: as large as the slide
# allows, with labels that stay legible when projected. The data and the drawing follow scripts/kapitola_02.R
# (same CSV, intervals, colours and labels); each PNG is drawn at the physical size it has on the slide, so the
# base point size is the size of the axis labels on the slide. The graphs contain no statistical symbols, so the
# STIX Two Math font (R89) is not needed. The two native PowerPoint charts of the presentation (floor and ceiling
# effect, truncated axis) are not drawn here.
# Run from the project root: Rscript scripts/kapitola_02-prezentace-grafy.R
# Output: PNG files in tmp/chapter02-presentation/img/ (embedded into the PPTX by hand or by a local generator).
d <- read.csv('data/kapitola_02.csv', na.strings = '', fileEncoding = 'UTF-8')
out_dir <- 'tmp/chapter02-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- '#223744'; blue <- '#267888'; orange <- '#B16A26'; grey <- '#92ADB1'; bg <- '#FAFAF7'
old_options <- options(OutDec = ',')

# Sizes in inches = size of the picture on the slide (16:9 slide 16.67 x 9.375 in).
sizes <- list(single = c(11, 5.9), pair = c(14.4, 5.9), dots = c(7.45, 5.3))
slide_png <- function(name, code, shape = 'single', pointsize = 17) {
  wh <- sizes[[shape]]
  png(file.path(out_dir, paste0(name, '.png')), width = wh[1], height = wh[2], units = 'in', res = 200,
      type = 'cairo', family = 'Arial', bg = bg, pointsize = pointsize)
  par(mar = c(4.2, 4.6, 1.2, 1), mgp = c(2.8, .8, 0), las = 1, col.axis = ink, col.lab = ink, fg = ink,
      col.main = ink, cex.main = 1.05, font.main = 2)
  force(code)
  dev.off()
  invisible(name)
}
s <- d$spanek_h[!is.na(d$spanek_h)]
hist_panel <- function(breaks, main = '', xlim = c(3.5, 10.5), ylim = c(0, 20), labels = FALSE, xlab = 'Doba spánku (h)') {
  h <- hist(s, breaks = breaks, right = TRUE, include.lowest = FALSE, col = blue, border = 'white', main = main,
            xlab = xlab, ylab = 'Počet účastníků', xlim = xlim, ylim = ylim, xaxt = 'n')
  axis(1, at = seq(floor(xlim[1]), ceiling(xlim[2]), 1))
  if (labels) text(h$mids, h$counts, h$counts, pos = 3, offset = .35)
  invisible(h)
}

# Bar and pie chart: main study method of 36 students (chapter: vysecovy.svg).
slide_png('vysecovy', {
  par(mfrow = c(1, 2), cex = 1) # mfrow would otherwise shrink the labels
  vals <- c(14, 12, 10); labs <- c('Procvičování', 'Čtení', 'Vysvětlování'); cols <- c(blue, orange, grey)
  par(mar = c(1.2, 2, 2.2, 2))
  pie(vals, labels = paste0(labs, '\n', c('38,9 %', '33,3 %', '27,8 %')), col = cols, border = 'white',
      main = 'Výsečový graf', radius = .9, cex = 1)
  par(mar = c(3.2, 4.6, 2.2, 1))
  bp <- barplot(vals, names.arg = labs, col = blue, border = NA, ylim = c(0, 16), ylab = 'Počet účastníků',
                main = 'Sloupcový graf')
  text(bp, vals, vals, pos = 3, offset = .35)
}, 'pair')

# Dot plot of the 36 word-recall results (chapter: tecky.svg).
slide_png('tecky', {
  par(mar = c(4.2, 1, 2, 1))
  v <- sort(d$slova); yy <- ave(v, v, FUN = seq_along)
  plot(v, yy, pch = 21, bg = blue, col = 'white', cex = 2.3, xlim = c(-.5, 12.5), ylim = c(.5, 6.6),
       xaxt = 'n', yaxt = 'n', bty = 'n', xlab = 'Počet správně vybavených slov', ylab = '')
  axis(1, at = 0:12)
  mtext('Jedna tečka = jeden účastník', side = 3, adj = 0, line = .5)
}, 'dots')

# Histogram of 33 valid sleep durations, upper limit included (chapter: histogram.svg).
slide_png('histogram', {
  hist_panel(4:10, xlim = c(4, 10), ylim = c(0, 12), labels = TRUE, xlab = 'Uvedená doba spánku (hodiny)')
}, 'single')

# Interval width and position of the limits (chapter: intervaly.svg, upper and lower pair).
slide_png('sirka', {
  par(mfrow = c(1, 2), cex = 1, mar = c(4.2, 4.6, 2.2, 1))
  hist_panel(seq(4, 10, .5), 'Šířka 0,5 h'); hist_panel(seq(4, 10, 2), 'Šířka 2 h')
}, 'pair')
slide_png('poloha', {
  par(mfrow = c(1, 2), cex = 1, mar = c(4.2, 4.6, 2.2, 1))
  hist_panel(4:10, 'Šířka 1 h; meze na celých hodinách'); hist_panel(seq(3.5, 10.5, 1), 'Šířka 1 h; meze posunuté o 0,5 h')
}, 'pair')

# Cumulative graph of single values: words recalled (chapter: kumulativni.svg).
slide_png('kumulativni', {
  plot(ecdf(d$slova), verticals = FALSE, do.points = FALSE, xlim = c(-.5, 12.5), ylim = c(0, 1), main = '',
       xlab = 'Mez: počet vybavených slov', ylab = 'Kumulativní podíl', xaxt = 'n', yaxt = 'n', col = blue, lwd = 3,
       frame.plot = FALSE)
  axis(1, at = 0:12); axis(2, at = c(0, .25, .5, .75, 1), labels = c('0 %', '25 %', '50 %', '75 %', '100 %'))
  abline(h = c(.25, .5, .75, 1), col = '#E6EBED')
  f <- table(factor(d$slova, levels = 0:12)); cum <- cumsum(f) / nrow(d)
  points(0:12, cum, pch = 16, col = blue, cex = 1.5)
  points((0:12)[f > 0], c(0, head(cum, -1))[f > 0], pch = 21, bg = 'white', col = blue, cex = 1.5)
}, 'single')

# Cumulative graph of grouped data: points on the upper limits (chapter: kumulativni-seskupene.svg).
slide_png('kumulativni-seskupene', {
  h <- hist(s, breaks = 4:10, right = TRUE, include.lowest = FALSE, plot = FALSE)
  cumulative <- c(0, cumsum(h$counts)) / length(s)
  par(mar = c(4.2, 5.4, 1, 1))
  plot(h$breaks, cumulative, type = 'n', xlim = c(4, 10), ylim = c(0, 1), xlab = 'Mez doby spánku (h)',
       ylab = 'Kumulativní relativní četnost', xaxt = 'n', yaxt = 'n', bty = 'l', mgp = c(4, .8, 0))
  axis(1, at = 4:10); axis(2, at = c(0, .25, .5, .75, 1), labels = c('0 %', '25 %', '50 %', '75 %', '100 %'))
  abline(h = c(.25, .5, .75, 1), col = '#E6EBED')
  lines(h$breaks, cumulative, col = blue, lwd = 3, lty = 2)
  points(h$breaks, cumulative, col = blue, pch = 16, cex = 1.6)
  text(7.12, cumulative[4] - .03, '16 z 33 (48,5 %)', adj = c(0, 1))
  legend('topleft', legend = c('Body: známé podíly až po mez včetně', 'Spojnice: uvnitř intervalu průběh neznáme'),
         col = blue, pch = c(16, NA), lty = c(NA, 2), lwd = c(NA, 3), pt.cex = 1.4, bty = 'n', cex = .95)
}, 'single')

# Frequency polygon over the interval midpoints (chapter: polygon.svg).
slide_png('polygon', {
  h <- hist(s, breaks = 4:10, right = TRUE, include.lowest = FALSE, plot = FALSE)
  plot(h$mids, h$counts, type = 'o', pch = 16, col = blue, lwd = 3, cex = 1.6, ylim = c(0, 12), xlim = c(4, 10),
       xlab = 'Střed třídního intervalu spánku (h)', ylab = 'Počet účastníků', bty = 'l', xaxt = 'n')
  axis(1, at = h$mids, labels = format(h$mids, nsmall = 1))
  text(h$mids, h$counts, h$counts, pos = 3, offset = .6)
}, 'single')

# Shapes of distributions: deliberately constructed examples (chapter: tvary.svg).
slide_png('tvary', {
  par(mfrow = c(2, 3), cex = .95, mar = c(2.2, 2.6, 1.9, .6), mgp = c(1.8, .6, 0))
  sets <- list(c(1,2,4,7,10,7,4,2,1), c(1,3,10,8,5,3,2,1,1), c(1,1,2,3,5,8,10,3,1),
               c(1,6,10,4,1,4,10,6,1), c(4,4,4,4,4,4,4,4,4), c(1,3,8,9,4,1,0,0,1))
  titles <- c('Přibližná souměrnost', 'Zešikmení doprava', 'Zešikmení doleva', 'Dva výrazné vrcholy',
              'Rovnoměrné rozdělení', 'Odlehlé pozorování')
  for (i in seq_along(sets)) {
    plot(1:9, sets[[i]], type = 'h', lwd = 22, lend = 1, col = blue, xlim = c(.5, 9.5), ylim = c(0, 11),
         main = titles[i], xlab = '', ylab = '', bty = 'l', xaxt = 'n', yaxt = 'n')
    axis(1, at = c(1, 5, 9)); axis(2, at = c(0, 5, 10))
  }
}, 'pair')

options(old_options)
cat('Chapter 2 presentation: 9 slide graphs in', out_dir, '\n')
