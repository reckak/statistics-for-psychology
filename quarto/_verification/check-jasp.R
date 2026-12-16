# Independent checks of the JASP datasets for chapter 11 (base R only).
# scripts/jasp-datasety.py --csv exports the data, computed-column formulas and JASP result tables;
# everything below is recomputed from the exported data and compared with the numbers in chapters 7-10
# and with the results saved by JASP in data/kapitola_11/jasp/reseni/.
if (.Platform$OS.type=='windows') Sys.setlocale('LC_CTYPE','.UTF-8')
slozka <- 'tmp/jasp/csv'
python <- if (.Platform$OS.type=='windows') c('py','-I') else 'python3'
stopifnot(system2(python[1],c(python[-1],'scripts/jasp-datasety.py','--csv',slozka))==0)
eq <- function(actual,expected,tol=1e-6) stopifnot(isTRUE(all.equal(as.numeric(actual),as.numeric(expected),tolerance=tol)))
rq <- function(actual,expected,d) stopifnot(all(abs(as.numeric(actual)-as.numeric(expected))<=.5*10^(-d)+1e-9))
cti <- function(x) read.csv(file.path(slozka,paste0(x,'.csv')),fileEncoding='UTF-8',stringsAsFactors=FALSE)
vysledky <- cti('vysledky')
# Value saved by JASP: file, analysis number, table, row (from 1), key.
jasp <- function(soubor,analyza,tabulka,radek,klic) {
  x <- vysledky[vysledky$soubor==soubor & vysledky$analyza==analyza & vysledky$tabulka==tabulka & vysledky$radek==radek-1,]
  i <- match(klic,x$klic); stopifnot(!anyNA(i)); x$hodnota[i]
}
# Agreement is checked only where the solution file exists.
shoda <- function(soubor,analyza,tabulka,radek,klic,ocekavane,tol=1e-6) if (soubor %in% vysledky$soubor) eq(jasp(soubor,analyza,tabulka,radek,klic),ocekavane,tol)
wilson <- function(f,n,z=qnorm(.975)) { p <- f/n; ((p+z^2/(2*n))+c(-1,1)*z*sqrt(p*(1-p)/n+z^2/(4*n^2)))/(1+z^2/n) }
newcombe <- function(f1,n1,f2,n2) { a <- wilson(f1,n1); b <- wilson(f2,n2); p <- f1/n1; q <- f2/n2
  p-q+c(-1,1)*sqrt(c((p-a[1])^2+(b[2]-q)^2,(a[2]-p)^2+(q-b[1])^2)) }

# Computed columns: JASP formulas re-evaluated in R (the suffix .scale means the numeric codes).
vzorce <- cti('vzorce')
for (i in seq_len(nrow(vzorce))) {
  d <- cti(paste0(vzorce$soubor[i],'_reseni'))
  r <- eval(parse(text=gsub('.scale','',vzorce$vzorec[i],fixed=TRUE)),d)
  stopifnot(identical(is.na(r),is.na(d[[vzorce$sloupec[i]]])),all(r==d[[vzorce$sloupec[i]]],na.rm=TRUE))
}
stopifnot(nrow(vzorce)==6)

# Tea tasting: one proportion and goodness of fit (chapter 9).
d <- cti('05_ochutnavka_caje'); stopifnot(nrow(d)==80,identical(as.integer(table(d$volba)),c(12L,16L,21L,31L)),sum(d$poznal)==30)
b <- binom.test(30,80,.25); rq(b$p.value,.0136,4)
shoda('05_ochutnavka_caje',1,'binomialTable',1,c('counts','p','lowerCI','upperCI'),c(30,b$p.value,b$conf.int))
g <- chisq.test(table(d$volba)); rq(g$statistic,10.10,2); rq(g$p.value,.018,3)
shoda('05_ochutnavka_caje',2,'chisqTable',1,c('chisquare','df','p'),c(g$statistic,3,g$p.value))
stopifnot(suppressWarnings(chisq.test(table(d$volba,d$poznal)))$p.value>.4)

# Student questionnaire: two proportions, independence and homogeneity (chapter 9).
d <- cti('06_dotaznik_studentu'); stopifnot(nrow(d)==200,sum(is.na(d$strategie))==20,identical(as.integer(table(d$rocnik)),c(67L,67L,66L)))
t1 <- table(d$pohlavi,factor(d$stres,c(1,0))); stopifnot(identical(as.integer(t1),c(40L,30L,60L,70L)))
x <- chisq.test(t1,correct=FALSE); rq(x$statistic,2.198,3); rq(x$p.value,.138,3); rq(newcombe(40,100,30,100),c(-.032,.227),3)
w <- prop.test(c(40,30),c(100,100),correct=FALSE)$conf.int
shoda('06_dotaznik_studentu',0,'mainTable',1,c('statistic','p'),c(x$statistic,x$p.value))
shoda('06_dotaznik_studentu',0,'effectSizeTable',1,c('estimate','lower','upper'),c(.1,w))
shoda('06_dotaznik_studentu',1,'container_pohlavi_stres_crossTabChisq',1,c('value[chiSquared]','p[chiSquared]'),c(x$statistic,x$p.value))
t2 <- table(d$rocnik,d$strategie); x <- chisq.test(t2); rq(x$statistic,13.17,2); rq(x$p.value,.010,3); rq(sqrt(x$statistic/180/2),.19,2)
shoda('06_dotaznik_studentu',2,'container_rocnik_strategie_crossTabChisq',1,c('value[chiSquared]','p[chiSquared]'),c(x$statistic,x$p.value))
shoda('06_dotaznik_studentu',2,'container_rocnik_strategie_crossTabMain',1,
      paste0(c('opakované čtení','procvičování úloh','vysvětlování druhým'),'[standardized.residuals]'),x$stdres[1,])
shoda('06_dotaznik_studentu',2,'container_rocnik_strategie_crossTabNominal',1,'value[CramerV]',sqrt(x$statistic/180/2))
for (v in c('pohlavi','stres')) for (u in c('rocnik','strategie')) stopifnot(chisq.test(table(d[[v]],d[[u]]))$p.value>.4)
# Students without a strategy (chapter 11): counts of missing answers and chi-squared tests.
ch <- factor(ifelse(is.na(d$strategie),'chybí','vyplněno'))
stopifnot(identical(as.integer(table(d$pohlavi,ch)[,1]),c(9L,11L)),identical(as.integer(table(d$rocnik,ch)[,1]),c(7L,7L,6L)),
          identical(as.integer(table(factor(d$stres,c(0,1)),ch)[,1]),c(15L,5L)))
p <- sapply(c('pohlavi','rocnik','stres'),function(v) suppressWarnings(chisq.test(table(d[[v]],ch),correct=FALSE))$p.value); rq(p,c(.637,.956,.323),3)
for (v in c('pohlavi','rocnik','stres')) shoda('06_dotaznik_studentu',12,paste0('container_',v,'_chybi_strategie_crossTabChisq'),1,'p[chiSquared]',p[[v]])
shoda('06_dotaznik_studentu',12,'container_pohlavi_chybi_strategie_crossTabMain',1,c('chybí[counts]','chybí[row.proportions]'),c(9,.09))
# Exercise 5 of chapter 11: sex and learning strategy.
x <- chisq.test(table(d$pohlavi,d$strategie)); rq(x$statistic,.356,3); rq(x$p.value,.837,3); rq(sqrt(x$statistic/180),.045,3); rq(min(x$expected),24.2,1)

# Pilot study: Fisher's exact test (chapter 9) and one-sample t-test (chapter 7, exercise 7).
d <- cti('01_pilotni_studie'); t1 <- table(d$skupina,factor(d$zlepseni,c(1,0))); stopifnot(identical(as.integer(t1),c(8L,3L,2L,7L)))
f <- fisher.test(t1); rq(f$p.value,.070,3); x <- t.test(d$uzkost_pred,mu=20); rq(x$estimate,22.2,1); rq(x$statistic,3.15,2); rq(sd(d$uzkost_pred),3.122,3)
shoda('01_pilotni_studie',0,'container_skupina_zlepseni_crossTabLogOdds',1,c('p[FisherTest]','value[oddsRatio]'),c(f$p.value,8*7/(2*3)))
shoda('01_pilotni_studie',1,'mainTable',1,'p',f$p.value)
shoda('01_pilotni_studie',2,'ttest',1,c('t','df','p','m','lowerCIlocationParameter','upperCIlocationParameter','d'),
      c(x$statistic,19,x$p.value,2.2,x$conf.int-20,2.2/sd(d$uzkost_pred)))
stopifnot(abs(diff(tapply(d$uzkost_pred,d$skupina,mean)))<.5)

# Opinion about statistics: dependent proportions, McNemar's exact test (chapter 9, exercise 11).
d <- cti('07_nazor_na_statistiku'); stopifnot(nrow(d)==64,sum(is.na(d$po))==4,sum(d$pred)==32)
t1 <- table(factor(d$pred,c(1,0)),factor(d$po,c(1,0))); stopifnot(identical(as.integer(t1),c(25L,11L,3L,21L)))
b <- binom.test(11,14); rq(b$p.value,.057,3)
shoda('07_nazor_na_statistiku',1,'binomialTable',2,c('counts','total','p'),c(11,14,b$p.value))

# Sleep, same students: paired t-test and sign test (chapter 8), correlation of the pairs (chapter 10).
d <- cti('02_spanek_tiz_studenti'); D <- na.omit(d$bezny-d$kratky); stopifnot(nrow(d)==13,length(D)==12)
x <- t.test(D); rq(x$statistic,5.07,2); rq(x$conf.int,c(1.98,5.02),2); rq(x$p.value,.0004,4); b <- binom.test(sum(D>0),sum(D!=0)); rq(b$p.value,.006,3)
shoda('02_spanek_tiz_studenti',1,'ttest',1,c('t','df','p','md','lowerCIlocationParameter','upperCIlocationParameter','d'),
      c(x$statistic,11,x$p.value,3.5,x$conf.int,3.5/sd(D)))
# Sign test: JASP lists the categories alphabetically, "běžný < krátký" (1 of 12) before "běžný > krátký" (11 of 12).
shoda('02_spanek_tiz_studenti',2,'binomialTable',1,c('counts','total','p'),c(1,12,b$p.value))
shoda('02_spanek_tiz_studenti',2,'binomialTable',2,c('counts','total','p'),c(11,12,b$p.value))
shoda('02_spanek_tiz_studenti',3,'mainTable',1,c('pearson_estimate','sample.size'),c(cor(d$bezny,d$kratky,use='complete'),12))
rq(cor(d$bezny,d$kratky,use='complete'),.95,2)

# Sleep, two groups: classical and Welch t-test (chapter 8).
d <- cti('03_spanek_dve_skupiny'); stopifnot(identical(as.integer(table(d$skupina)),c(30L,12L)))
x <- t.test(pozornost~skupina,d,var.equal=TRUE); y <- t.test(pozornost~skupina,d); s <- tapply(d$pozornost,d$skupina,sd)
rq(x$statistic,2.34,2); rq(x$p.value,.024,3); rq(y$statistic,1.86,2); rq(y$parameter,13.95,2); rq(y$p.value,.084,3)
k <- c('Statistic','df','p','md','lowerCIlocationParameter','upperCIlocationParameter','d')
shoda('03_spanek_dve_skupiny',0,'ttest',1,k,c(x$statistic,40,x$p.value,8,x$conf.int,8/sqrt((29*s[1]^2+11*s[2]^2)/40)))
shoda('03_spanek_dve_skupiny',0,'ttest',2,k,c(y$statistic,y$parameter,y$p.value,8,y$conf.int,8/sqrt(mean(s^2))))

# Training: difference of changes between groups (chapter 8).
d <- cti('04_trenink_pozornosti'); d$zmena <- d$po-d$pred; stopifnot(identical(as.integer(table(d$skupina)),c(16L,16L)))
x <- t.test(zmena~skupina,d,var.equal=TRUE); rq(x$statistic,.90,2); rq(x$p.value,.376,3); rq(x$conf.int,c(-2.55,6.55),2)
shoda('04_trenink_pozornosti',1,'ttest',1,k[1:6],c(x$statistic,30,x$p.value,2,x$conf.int))

# Anxiety, performance, stress and sleep: correlations (chapter 10).
d <- cti('08_uzkost_a_vykon'); stopifnot(nrow(d)==40,sum(is.na(d$stres))==10,identical(is.na(d$stres),is.na(d$spanek)))
x <- cor.test(d$uzkost,d$vykon); rq(x$estimate,-.523,3); rq(x$conf.int,c(-.72,-.25),2); rq(x$p.value,.0005,4)
shoda('08_uzkost_a_vykon',0,'mainTable',1,c('pearson_estimate','pearson_p.value','pearson_lower.ci','pearson_upper.ci','sample.size'),
      c(x$estimate,x$p.value,x$conf.int,40))
# Students without the second part (chapter 11): anxiety and performance by missingness, listwise correlation.
ch <- ifelse(is.na(d$stres),'chybí','vyplněno'); mu <- tapply(d$uzkost,ch,mean); mv <- tapply(d$vykon,ch,mean)
rq(mu,c(23.300,23.667),3); rq(mv,c(21.500,18.367),3); rq(t.test(vykon~ch,d)$p.value,.096,3)
shoda('08_uzkost_a_vykon',7,'stats',1,c('Valid','MeanArithmetic','Std. Deviation'),c(10,mu[['chybí']],sd(d$uzkost[ch=='chybí'])))
shoda('08_uzkost_a_vykon',7,'stats',4,c('Valid','MeanArithmetic','Std. Deviation'),c(30,mv[['vyplněno']],sd(d$vykon[ch=='vyplněno'])))
rq(cor(d$uzkost[ch=='vyplněno'],d$vykon[ch=='vyplněno']),-.598,3)
# Exercise 6 of chapter 11: rank coefficients of anxiety and performance.
rq(cor(d$uzkost,d$vykon,method='spearman'),-.555,3); rq(cor(d$uzkost,d$vykon,method='kendall'),-.417,3)
d <- na.omit(d); rs <- suppressWarnings(cor.test(d$stres,d$spanek,method='spearman',exact=FALSE)); tau <- suppressWarnings(cor.test(d$stres,d$spanek,method='kendall',exact=FALSE))
rq(rs$estimate,-.48,2); rq(tau$estimate,-.38,2)
shoda('08_uzkost_a_vykon',1,'mainTable',1,c('spearman_estimate','spearman_p.value','kendall_estimate','kendall_p.value','sample.size'),
      c(rs$estimate,rs$p.value,tau$estimate,tau$p.value,30))
stopifnot(cor(d$uzkost,d$stres)>.4,cor(d$uzkost,d$stres)<.48)
cat(sprintf('JASP: 8 datasetů odpovídá kapitolám 7–11; výsledky z JASP ověřeny u %d souborů.\n',length(unique(vysledky$soubor))))
