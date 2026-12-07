# Chapter 11 draws no figures in R. All its figures are annotated JASP screenshots,
# assets/chapter-11/*.svg, produced by scripts/kapitola_11-snimky.py (see docs/PROVOZ.md#snimky-jasp).
# For the AI tutor (scripts/tutor/figure-data.R) they are registered as diagrams without data;
# their content is described by fig-alt in quarto/kapitola_11.qmd.
source('scripts/tutor/figure-data.R', encoding = 'UTF-8')
obrazky <- sub('\\.svg$', '', list.files('assets/chapter-11', pattern = '\\.svg$'))
stopifnot(length(obrazky) > 0)
poznamka <- paste('Snímek obrazovky programu JASP 0.99.0 s vyznačenými prvky (červené rámečky, číslované kroužky,',
                  'žluté šipky a textové poznámky); hodnoty a popis prvků uvádí textový popis obrázku.')
invisible(lapply(obrazky, function(name) tf_figure('kapitola_11', name, 'schema', note = poznamka)))
