# Graphs for the slides of the chapter 1 presentation (presentations/kapitola_01/): one graph per slide (R98).
# The diagrams redraw the chapter figures of scripts/kapitola_01.R in a slide format: larger lettering
# (the device size is the size on the slide in inches, so the point size equals the printed size), wider layouts
# and no internal titles (the slide title takes their place). Contents, wording, colours and the random positions
# of the target points follow the chapter; the two scatterplots use the chapter simulation unchanged
# (scripts/kapitola_01-simulace.R). No statistical symbols occur, so the STIX Two Math font is not needed (R89).
# Run from the project root: Rscript scripts/kapitola_01-prezentace-grafy.R
# Output: SVG files in tmp/chapter01-presentation/img/ (converted to PNG and embedded into the PPTX by the
# presentation build in tmp/, not part of the repository).
source('scripts/kapitola_01-simulace.R', encoding = 'UTF-8')
out_dir <- 'tmp/chapter01-presentation/img'
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)
ink <- '#223744'; blue <- '#267888'; orange <- '#B16A26'; grey <- '#B9C4CA'; slide_bg <- '#FAFAF7'
sim <- chapter01_simulation()

# A diagram in 0-100 coordinates on both axes; width and height are the size on the slide in inches.
slide_diagram <- function(name, width, height, code, pointsize = 18) {
  svg(file.path(out_dir, paste0(name, '.svg')), width = width, height = height,
      family = 'sans', bg = slide_bg, pointsize = pointsize)
  par(mar = c(0, 0, 0, 0), xaxs = 'i', yaxs = 'i', fg = ink)
  plot.new(); plot.window(xlim = c(0, 100), ylim = c(0, 100))
  force(code); dev.off()
  invisible(name)
}
label <- function(x, y, s, bold = FALSE, cex = 1, col = ink, ...) {
  text(x, y, s, font = if (bold) 2 else 1, cex = cex, col = col, ...)
}
panel <- function(x0, y0, x1, y1, s = '', col = '#EEF4F5', cex = 1) {
  rect(x0, y0, x1, y1, col = col, border = grey, lwd = 1.5)
  if (nzchar(s)) label((x0 + x1) / 2, (y0 + y1) / 2, s, cex = cex)
}
link <- function(x0, y0, x1, y1, col = blue) arrows(x0, y0, x1, y1, length = .14, lwd = 2.6, col = col)
ellipse_xy <- function(cx, cy, rx, ry, t = seq(-pi, pi, length.out = 241)) {
  list(x = cx + rx * cos(t), y = cy + ry * sin(t))
}

# Populace a výběr: sampling, description of the sample and inference back to the population.
slide_diagram('populace-vyber-inference', 9.2, 6.6, pointsize = 21, code = {
  panel(2, 50, 32, 86); panel(68, 60, 98, 86)
  label(17, 92, 'Populace', TRUE, 1.1); label(83, 92, 'Výběr (sample)', TRUE, 1.1)
  p <- expand.grid(x = seq(6.5, 27.5, length.out = 5), y = seq(55, 81, length.out = 4))
  points(p$x, p$y, pch = 21, bg = grey, col = ink, cex = 1.9)
  s <- c(2, 8, 11, 19)
  points(p$x[s], p$y[s], pch = 21, bg = blue, col = ink, cex = 1.9)
  points(c(76, 90, 76, 90), c(79, 79, 67, 67), pch = 21, bg = blue, col = ink, cex = 1.9)
  link(34, 70, 66, 70)
  label(50, 81, 'Vybírání případů\n(sampling)', TRUE, .95)
  label(50, 60, 'získávání případů\ndo studie', cex = .9)
  label(17, 40, 'O kom chceme\nněco zjistit', cex = .95)
  label(83, 53, 'zahrnuté případy', cex = .9)
  label(83, 41, 'Popisná statistika', TRUE, .95)
  label(83, 31, 'shrnuje získaná data', cex = .9)
  link(66, 17, 34, 17, orange)
  label(50, 25, 'Inferenční statistika', TRUE, .95)
  label(50, 7, 'z dat výběru usuzujeme na populaci\ns předpoklady a nejistotou', cex = .9)
})

# Souvislost a příčina: two explanations of the same association (hypotheses, not findings).
slide_diagram('souvislost-pricina', 13.4, 5.3, pointsize = 22, code = {
  label(50, 94, '1. Spánek ovlivňuje výkon', TRUE)
  panel(14, 70, 38, 85, 'Kratší spánek'); panel(62, 70, 86, 85, 'Horší výkon')
  link(39.5, 77.5, 60.5, 77.5)
  label(50, 58, '2. Společná příčina ovlivňuje obojí', TRUE)
  panel(32, 36, 68, 50, 'Náročné zkouškové období')
  panel(4, 8, 28, 23, 'Kratší spánek'); panel(38, 8, 62, 23, 'Vyšší úzkost'); panel(72, 8, 96, 23, 'Horší výkon')
  link(36, 35, 20, 24.5); link(50, 35, 50, 24.5); link(63.5, 15.5, 70.5, 15.5)
})

# Nepovinné rozšíření: common cause and selection on a common consequence (chapter simulation, fictional).
slide_scatter <- function(name, x, y, xlab, ylab, main, groups) {
  svg(file.path(out_dir, paste0(name, '.svg')), width = 7.2, height = 5.9, family = 'sans', bg = slide_bg, pointsize = 19)
  par(mar = c(4.3, 4.5, 2.6, .8), mgp = c(2.9, .8, 0), fg = ink, col.axis = ink, col.lab = ink, las = 1)
  plot(x, y, type = 'n', xlab = xlab, ylab = ylab, bty = 'l')
  grid(col = '#E6ECEF')
  title(main = main, col.main = ink, line = 1.1, cex.main = 1.02)
  force(groups); dev.off()
  invisible(name)
}
d <- sim$support
slide_scatter('podpora-motivace', d$motivace, d$uspesnost, 'Studijní motivace (body)', 'Školní úspěšnost (body)',
  'Společná příčina: podpora vyučujícího', {
  cols <- c(blue, orange, '#79609C'); shapes <- c(16, 17, 15)
  for (j in 1:3) {
    take <- d$podpora == c('nízká', 'střední', 'vysoká')[j]
    points(d$motivace[take], d$uspesnost[take], pch = shapes[j], col = adjustcolor(cols[j], .75), cex = 1)
  }
  legend('topleft', legend = c('Nízká podpora', 'Střední podpora', 'Vysoká podpora'),
    pch = shapes, col = cols, bty = 'n', cex = 1, pt.cex = 1.3)
})
d <- sim$selection
slide_scatter('jednickari-motivace', d$inteligence, d$motivace, 'Inteligence (ilustrační skór)', 'Studijní motivace (body)',
  'Výběr podle společného následku', {
  take <- d$skupina == 'jedničkáři'
  points(d$inteligence[!take], d$motivace[!take], pch = 16, col = adjustcolor('#7C8C98', .45), cex = .95)
  points(d$inteligence[take], d$motivace[take], pch = 17, col = adjustcolor(orange, .88), cex = 1.2)
  legend('topleft', legend = c('Jedničkáři', 'Ostatní'), pch = c(17, 16), col = c(orange, '#7C8C98'),
    bty = 'n', cex = 1, pt.cex = 1.3, bg = slide_bg)
})

# Pravděpodobnostní výběr a náhodné přiřazení: two steps in which chance can decide.
slide_diagram('vyber-prideleni', 13.4, 5.4, pointsize = 21, code = {
  box_at <- function(x0, y0, x1, y1, s) {
    rect(x0, y0, x1, y1, border = ink, col = '#EEF4F5', lwd = 1.6)
    label((x0 + x1) / 2, y1 + 5.5, s, TRUE, 1.05)
  }
  step <- function(x, y, number) {
    symbols(x, y, circles = 1.7, inches = FALSE, add = TRUE, bg = 'white', fg = ink, lwd = 1.6)
    label(x, y, number, TRUE, .95)
  }
  # Population: 8 x 6 people, 12 of them end up in the sample (as in the chapter).
  box_at(2, 34, 30, 88, 'Populace')
  pop <- expand.grid(x = seq(5, 27, length.out = 8), y = seq(39, 83, length.out = 6))
  chosen <- c(3, 8, 11, 16, 20, 23, 27, 30, 34, 39, 43, 46)
  points(pop$x, pop$y, pch = 21, cex = 1.9, col = 'white', bg = ifelse(seq_len(nrow(pop)) %in% chosen, ink, grey))
  box_at(42, 42, 56, 80, 'Výběr')
  smp <- expand.grid(x = seq(45, 53, length.out = 3), y = seq(47, 75, length.out = 4))
  points(smp$x, smp$y, pch = 21, cex = 1.9, col = 'white', bg = ink)
  box_at(72, 64, 96, 86, 'Ticho'); box_at(72, 30, 96, 52, 'Rušivé zvuky')
  cond <- expand.grid(x = seq(77, 91, length.out = 3), y = c(-5, 5))
  points(cond$x, 75 + cond$y, pch = 21, cex = 1.9, col = 'white', bg = blue)
  points(cond$x, 41 + cond$y, pch = 21, cex = 1.9, col = 'white', bg = orange)
  arrows(31.5, 61, 40.5, 61, length = .14, lwd = 2.6, col = ink)
  arrows(57.5, 66, 70.5, 74, length = .14, lwd = 2.6, col = ink)
  arrows(57.5, 56, 70.5, 44, length = .14, lwd = 2.6, col = ink)
  step(36, 70, '1'); step(64, 61, '2')
  # Questions answered by each step.
  questions <- c('Výběr z populace: na koho lze závěr zobecnit?', 'Přiřazení k podmínkám: lze rozdíl připsat podmínce?')
  validity <- c('externí validita', 'interní validita')
  for (i in 1:2) {
    y <- c(19, 6)[i]
    step(2, y, as.character(i))
    label(4.5, y, questions[i], TRUE, .95, adj = 0)
    label(4.5 + strwidth(questions[i], cex = .95, font = 2) + 1.2, y, paste('→', validity[i]), cex = .95, adj = 0)
  }
})

# Konstrukt a operacionalizace: from the construct to the value recorded for P01.
slide_diagram('od-konstruktu-k-zaznamu', 13.6, 5.7, pointsize = 21, code = {
  ys <- c(86, 61, 36, 11)
  titles <- c('Konstrukt', 'Operacionalizace', 'Zaznamenaná proměnná', 'Hodnota u P01')
  bodies <- c('Určitá stránka paměti',
    '12 slov; 1 minuta na čtení, 1 minuta na vybavení\nKaždé správné slovo započítáme jednou',
    'Počet různých správně vybavených slov\nMožné hodnoty: celá čísla od 0 do 12',
    '5 správně vybavených slov')
  for (i in seq_along(ys)) {
    label(1, ys[i], titles[i], TRUE, 1, adj = 0)
    panel(30, ys[i] - 10, 98, ys[i] + 10, bodies[i])
    if (i < 4) link(64, ys[i] - 10.5, 64, ys[i + 1] + 10.5)
  }
})

# Co ukazatel zachytí a co ne: nested regions after Billiet (2016, fig. 14.1); areas are not measured shares.
slide_diagram('rozsah-konstruktu', 9.2, 6.7, pointsize = 21, code = {
  outer <- c(41, 48, 39, 47); middle <- c(52, 39, 27, 31); inner <- c(66, 28, 23, 17)
  e <- ellipse_xy(outer[1], outer[2], outer[3], outer[4]); polygon(e$x, e$y, col = '#EEF3F4', border = grey, lwd = 1.8)
  e <- ellipse_xy(middle[1], middle[2], middle[3], middle[4]); polygon(e$x, e$y, col = '#DCE9EB', border = grey, lwd = 1.8)
  e <- ellipse_xy(inner[1], inner[2], inner[3], inner[4]); polygon(e$x, e$y, col = '#BFD8DC', border = blue, lwd = 2.4)
  # Part of the recorded variable lying outside the construct.
  t <- seq(-pi, pi, length.out = 2001)
  inside_outer <- function(x, y) ((x - outer[1]) / outer[3])^2 + ((y - outer[2]) / outer[4])^2 <= 1
  inside_inner <- function(x, y) ((x - inner[1]) / inner[3])^2 + ((y - inner[2]) / inner[4])^2 <= 1
  a <- ellipse_xy(inner[1], inner[2], inner[3], inner[4], t); keep <- !inside_outer(a$x, a$y)
  b <- ellipse_xy(outer[1], outer[2], outer[3], outer[4], rev(t)); keepb <- inside_inner(b$x, b$y)
  polygon(c(a$x[keep], b$x[keepb]), c(a$y[keep], b$y[keepb]), col = adjustcolor(orange, .45), border = orange, lwd = 2.4)
  label(41, 80, 'Konstrukt: určitá stránka paměti', TRUE, .95)
  label(14.5, 52, 'Nezachyceno:\nrozpoznávání\nviděného,\nosobní\nvzpomínky', cex = .88)
  label(50, 58, 'Operacionalizace:\nbezprostřední\nvybavení slov', cex = .88)
  label(62, 27, 'Zaznamenaná\nproměnná: počet\nslov z jednoho\nseznamu', cex = .86)
  label(86.5, 77, 'Vlivy mimo\nkonstrukt:\nznalost\nčeštiny,\núnava,\nsnaha', cex = .88, col = orange)
  link(90, 57, 86, 40, orange)
})

# Co se zachová při změně zápisu: permissible changes of codes and units.
slide_diagram('zmena-zapisu', 13.6, 6.0, pointsize = 22, code = {
  ys <- c(85, 61, 37, 13)
  for (y in c(73, 49, 25)) segments(1, y, 99, y, col = grey, lwd = 1.3)
  levels <- c('Nominální', 'Ordinální', 'Intervalová', 'Poměrová')
  codes <- c('Ticho: 1 → 7     Rušivé zvuky: 2 → 9',
    'vůbec < trochu < dost < zcela\n1, 2, 3, 4   →   1, 2, 5, 10',
    '10 °C → 50 °F     20 °C → 68 °F\n15 °C → 59 °F     25 °C → 77 °F',
    '4 h → 240 min     8 h → 480 min')
  kept <- c('Stejné kategorie,\njiné kódy', 'Stejné pořadí,\njiné rozestupy kódů',
    'Oba rozdíly 5 °C odpovídají 9 °F;\npoměr 20/10 = 2, ale 68/50 = 1,36', 'Stejný poměr 2 : 1;\nnula zůstává nulou')
  for (i in 1:4) {
    label(1, ys[i], levels[i], TRUE, 1.02, adj = 0)
    label(42, ys[i], codes[i])
    label(80, ys[i], kept[i], cex = .95, col = blue)
  }
})

# Diskrétnost, spojitost a přesnost záznamu.
slide_diagram('diskretnost-a-zaznam', 9.2, 6.7, pointsize = 21, code = {
  label(50, 93, 'Počet slov: pouze celá čísla od 0 do 12', TRUE)
  xs <- seq(6, 94, length.out = 13)
  segments(6, 80, 94, 80, col = grey, lwd = 1.5)
  points(xs, rep(80, 13), pch = 19, col = blue, cex = 1.5)
  text(xs, rep(72, 13), 0:12, cex = .95, col = ink)
  label(50, 62, 'Mezi 5 a 6 slovy není přípustný počet 5,5.', cex = .95)
  segments(1, 54, 99, 54, col = grey, lwd = 1.3)
  label(50, 46, 'Doba: spojitá veličina, zaokrouhlený záznam', TRUE)
  segments(6, 35, 94, 35, col = blue, lwd = 2.6)
  tx <- c(6, 28, 50, 72, 94)
  segments(tx, 32.5, tx, 37.5, col = blue, lwd = 1.6)
  text(tx, rep(28, 5), c('6,6 h', '6,8 h', '7,0 h', '7,2 h', '7,4 h'), cex = .95, col = ink)
  link(28, 23, 44, 14); link(72, 23, 56, 14)
  label(50, 9, 'Záznam na celé hodiny: 7 h', TRUE)
})

# Výběrová variabilita a zkreslení v důsledku neúčasti (schematic, no simulation).
slide_diagram('variabilita-a-neucast', 9.2, 6.7, pointsize = 21, code = {
  label(50, 94, 'A. Stejná populace, stejný postup vybírání', TRUE, .95)
  groups <- list(c(1, 1, 0, 0, 0, 0), c(1, 1, 1, 0, 0, 0), c(1, 1, 1, 1, 0, 0))
  for (i in 1:3) {
    xx <- (i - 1) * 32 + c(9, 18, 27, 9, 18, 27)
    yy <- c(82, 82, 82, 72, 72, 72)
    points(xx, yy, pch = ifelse(groups[[i]] == 1, 16, 17), col = ifelse(groups[[i]] == 1, blue, orange), cex = 2.2)
    label((i - 1) * 32 + 18, 62, paste('Výběr', i), cex = .95)
  }
  label(50, 53, 'Složení výběrů se může náhodně lišit.', cex = .95)
  segments(1, 46, 99, 46, col = grey, lwd = 1.3)
  label(50, 38, 'B. Po oslovení častěji chybějí odpovědi jedné skupiny', TRUE, .95)
  points(4, 26, pch = 16, col = blue, cex = 2); label(7, 26, 'Podporovatelé', col = blue, adj = 0)
  points(4, 15, pch = 17, col = orange, cex = 2); label(7, 15, 'Ostatní', col = orange, adj = 0)
  link(38, 26, 52, 26); link(38, 15, 52, 15)
  label(54, 26, 'častěji odmítají rozhovor', cex = .95, adj = 0)
  label(54, 15, 'častěji odpovídají', cex = .95, adj = 0)
  label(50, 4, 'Mezi odpovídajícími může být podpora strany podhodnocena.', cex = .92)
})

# Reliabilita a soustavný posun na čtyřech terčích; same seed and order of draws as the chapter figure.
slide_diagram('terc-reliabilita-validita', 8.4, 6.8, pointsize = 20, code = {
  set.seed(20261031)
  asp <- 8.4 / 6.8  # y units per x unit for round targets
  r <- 15; xs <- c(37, 78); ys <- c(62, 21)
  label(xs[1], 93, 'Vysoká reliabilita\n(body blízko sebe)', TRUE, .95)
  label(xs[2], 93, 'Nízká reliabilita\n(body rozptýlené)', TRUE, .95)
  text(5, ys[1], 'Bez soustavného\nposunu', srt = 90, font = 2, cex = .95, col = ink)
  text(5, ys[2], 'Soustavný\nposun', srt = 90, font = 2, cex = .95, col = ink)
  for (i in 1:2) for (j in 1:2) {
    cx <- xs[j]; cy <- ys[i]
    for (k in 3:1) {
      e <- ellipse_xy(cx, cy, r * k / 3, r * k / 3 * asp)
      polygon(e$x, e$y, col = if (k == 1) '#EEF4F5' else 'white', border = grey, lwd = 1.6)
    }
    points(cx, cy, pch = 19, col = orange, cex = 1.5)
    sd <- if (j == 1) 1.1 else 4.6
    shift <- if (i == 1) c(0, 0) else c(6.5, 4.5)
    px <- cx + shift[1] * r / 14 + rnorm(12, 0, sd) * r / 14
    py <- cy + (shift[2] * r / 14 + rnorm(12, 0, sd) * r / 14) * asp
    points(px, py, pch = 21, bg = blue, col = 'white', cex = 1.5)
  }
})
cat('Grafy uloženy do', out_dir, '\n')
