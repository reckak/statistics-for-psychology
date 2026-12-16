# Independent known-value checks for chapter 11 (JASP): numbers quoted in the text, tables and exercise
# solutions that check-jasp.R does not already compare (base R only). The data come from the JASP files
# exported by scripts/jasp-datasety.py --csv; values read from JASP screenshots are recomputed here with
# the methods JASP uses (Clopper-Pearson, Wald, Katz, Woolf, mean- and median-based Levene test).
if (.Platform$OS.type=='windows') Sys.setlocale('LC_CTYPE','.UTF-8')
slozka <- 'tmp/jasp/csv'
python <- if (.Platform$OS.type=='windows') c('py','-I') else 'python3'
stopifnot(system2(python[1],c(python[-1],'scripts/jasp-datasety.py','--csv',slozka),stdout=FALSE)==0)
cti <- function(x) read.csv(file.path(slozka,paste0(x,'.csv')),fileEncoding='UTF-8',stringsAsFactors=FALSE)
rq <- function(actual,expected,d) stopifnot(all(abs(as.numeric(actual)-as.numeric(expected))<=.5*10^(-d)+1e-9))
txt <- paste(readLines('quarto/kapitola_11.qmd',encoding='UTF-8',warn=FALSE),collapse='\n')
v_textu <- function(...) for (s in c(...)) if (!grepl(s,txt,fixed=TRUE)) stop('Text kapitoly neobsahuje: ',s)
skew <- function(x) { n <- length(x); z <- (x-mean(x))/sd(x); n/((n-1)*(n-2))*sum(z^3) }
kurt <- function(x) { n <- length(x); z <- (x-mean(x))/sd(x); n*(n+1)/((n-1)*(n-2)*(n-3))*sum(z^4)-3*(n-1)^2/((n-2)*(n-3)) }
cp <- function(f,n) binom.test(f,n)$conf.int
wilson <- function(f,n,z=qnorm(.975)) { p <- f/n; ((p+z^2/(2*n))+c(-1,1)*z*sqrt(p*(1-p)/n+z^2/(4*n^2)))/(1+z^2/n) }
newcombe <- function(f1,n1,f2,n2) { a <- wilson(f1,n1); b <- wilson(f2,n2); p <- f1/n1; q <- f2/n2
  p-q+c(-1,1)*sqrt(c((p-a[1])^2+(b[2]-q)^2,(a[2]-p)^2+(q-b[1])^2)) }
wald <- function(f1,n1,f2,n2) { p <- f1/n1; q <- f2/n2; p-q+c(-1,1)*qnorm(.975)*sqrt(p*(1-p)/n1+q*(1-q)/n2) }
rr <- function(a,n1,c,n2) exp(log((a/n1)/(c/n2))+c(0,-1,1)*qnorm(.975)*sqrt(1/a-1/n1+1/c-1/n2))
or <- function(a,b,c,d) exp(log(a*d/(b*c))+c(0,-1,1)*qnorm(.975)*sqrt(1/a+1/b+1/c+1/d))
levene <- function(y,g,stred=mean) { g <- factor(g); z <- abs(y-ave(y,g,FUN=stred)); a <- anova(lm(z~g)); c(a$`F value`[1],a$`Pr(>F)`[1]) }

# Descriptive statistics of the pilot study (table 11.2, figures 11.x).
d <- cti('01_pilotni_studie'); u <- split(d$uzkost_pred,d$skupina)
rq(sapply(u,median),c(22.5,21.5),1); rq(sapply(u,mean),c(22.2,22.2),1); rq(sapply(u,sd),c(3.120,3.293),3)
rq(sapply(u,function(x) diff(quantile(x,c(.25,.75),type=7))),c(3.5,5.0),1)
rq(sapply(u,skew),c(-.369,.503),3); rq(sapply(u,kurt),c(-.470,-.763),3)
sw <- lapply(u,shapiro.test); rq(sapply(sw,`[[`,'statistic'),c(.963,.947),3); rq(sapply(sw,`[[`,'p.value'),c(.816,.628),3)
rq(sapply(u,range),c(17,27,18,28),0); stopifnot(sum(d$zlepseni)==11); rq((27-22.2)/3.12,1.54,2)
# One-sample t-test: default test value 0, assumption check, exercise 1 (one-sided) and exercise 2.
x <- d$uzkost_pred; rq(t.test(x)$statistic,31.8,1); rq(sd(x)/sqrt(20),.698,3)
sw <- shapiro.test(x); rq(sw$statistic,.974,3); rq(sw$p.value,.843,3)
j <- t.test(x,mu=20,alternative='greater'); rq(j$statistic,3.151,3); rq(j$p.value,.0026,4); rq(j$p.value,.003,3)
rq(j$conf.int[1]-20,.993,3); stopifnot(is.infinite(j$conf.int[2])); rq(t.test(x,mu=20,conf.level=.9)$conf.int[1],j$conf.int[1],10)
rq(mean(d$skupina),1.5,1); rq(sd(d$skupina),.513,3)
v_textu('dolní mez 0,993','[20,99; ∞)','průměr 1,500 a směrodatnou odchylku 0,513')
# Fisher's test: conditional estimate of the odds ratio; exercise 3 (Two Proportions on the pilot data).
t1 <- table(factor(d$skupina,1:2),factor(d$zlepseni,c(1,0))); f <- fisher.test(t1)
rq(f$estimate,8.153,3); rq(f$conf.int,c(.882,127.056),3); rq(or(8,2,3,7),c(9.333,1.193,72.991),3)
x2 <- suppressWarnings(chisq.test(t1,correct=FALSE)); rq(x2$statistic,5.051,3); rq(x2$p.value,.025,3); rq(f$p.value,.070,3)
rq(cp(8,10),c(.444,.975),3); rq(cp(3,10),c(.067,.652),3); rq(wald(8,10,3,10),c(.123,.877),3)
rq(newcombe(8,10,3,10),c(.07,.74),2); rq(rr(8,10,3,10),c(2.667,.985,7.221),3); rq(log(28/3),2.23,2)
v_textu('jeho logaritmus 2,23')
v_textu('(0,123; 0,877)','(0,07; 0,74)','2,667 (0,985; 7,221)','9,333 (1,193; 72,991)','8,153 (0,882; 127,056)')

# Paired data (02): d to the root of the mean variance (the report), d_z and its exact interval in JASP,
# whose width implies a standard error of about 0.42 (JASP prints 0.134, see table 11.8).
d <- cti('02_spanek_tiz_studenti'); u <- na.omit(d[,c('bezny','kratky')]); r <- u$bezny-u$kratky
rq(mean(r)/sqrt((sd(u$bezny)^2+sd(u$kratky)^2)/2),.51,2); rq(mean(r)/sd(r),1.462,3)
nc <- function(p) uniroot(function(x) suppressWarnings(pt(t.test(r)$statistic,11,x))-p,c(-10,40))$root
rq(c(nc(.975),nc(.025))/sqrt(12),c(.620,2.274),3); rq((2.274-.620)/3.92,.42,2)
v_textu('*d* = 0,51. Nižší skór','by vyšla asi 0,42')
# Sign test: the categories of znamenko name the direction; JASP lists them alphabetically ("<" before ">").
stopifnot(sum(r>0)==11,sum(r<0)==1,sort(c('běžný > krátký','běžný < krátký'),method='radix')[1]=='běžný < krátký')
rq(cp(11,12),c(.615,.998),3); rq(cp(1,12),c(.002,.385),3); rq(binom.test(11,12)$p.value,.006,3)
v_textu('"běžný > krátký", ifelse(bezny < kratky, "běžný < krátký", NA)','vyšší skór po běžném spánku, tedy kladný rozdíl, mělo 11 z 12 studentů')

# Two groups (03): Levene's test (mean-based, as option Levene's) and Brown-Forsythe (median-based, the default).
d <- cti('03_spanek_dve_skupiny'); s <- tapply(d$pozornost,d$skupina,sd)
rq(levene(d$pozornost,d$skupina)[1],17.897,3); stopifnot(levene(d$pozornost,d$skupina)[2]<.001)
rq(levene(d$pozornost,d$skupina,median)[1],17.308,3); stopifnot(levene(d$pozornost,d$skupina,median)[2]<.001)
v_textu('($F=17{,}31$; $p<0{,}001$)')
rq(sqrt((29*s[1]^2+11*s[2]^2)/40),10.00,2); rq(sqrt(mean(s^2)),11.39,2); rq(8/s[2],.57,2); rq(8/s[1],1.00,2)
sw <- shapiro.test(residuals(lm(pozornost~factor(skupina),d))); rq(sw$statistic,.978,3); rq(sw$p.value,.575,3)
# Glass' delta in JASP (reference = the second group, here set to běžný spánek): 1.004 with the interval (0.279; 1.713).
# That is the noncentral-t interval with n_ref - 1 df and the factor sqrt(1/n1 + 1/n2), which assumes equal variances.
# With the Welch factor it is (-0.09; 2.08); the report takes Bonett's interval (-0.13; 2.13) from chapter 8 (R92).
nct <- function(t,v,p) suppressWarnings(uniroot(function(l) pt(t,v,ncp=l)-p,c(t-20,t+20),tol=1e-12)$root)
g <- unname(8/s[1]); k <- sqrt(1/30+1/12); rq(g,1.004,3); rq(c(nct(g/k,29,.975),nct(g/k,29,.025))*k,c(.279,1.713),3)
kw <- unname(sqrt(1/30+s[2]^2/(12*s[1]^2))); rq(c(nct(g/kw,29,.975),nct(g/kw,29,.025))*kw,c(-.09,2.08),2)
rq(g+c(-1,1)*qnorm(.975)*sqrt(1/29+s[2]^2/(s[1]^2*11)+g^2/58),c(-.13,2.13),2)
v_textu('*d* = 1,00 (95% CI [−0,13; 2,13])','(0,28; 1,71)','(−0,13; 2,13)')
# Changes (04): within-group paired tests, assumption check and exercise 8e (Levene's test of the changes).
d <- cti('04_trenink_pozornosti'); d$zmena <- d$po-d$pred; z <- split(d$zmena,d$skupina)
rq(sapply(z,function(v) t.test(v)$p.value),c(.033,.183),3); rq(sapply(z,sd),c(6.82,5.73),2)
rq(t.test(zmena~skupina,d)$parameter,29.127,3)
sw <- shapiro.test(residuals(lm(zmena~factor(skupina),d))); rq(sw$statistic,.950,3); rq(sw$p.value,.142,3)
rq(levene(d$zmena,d$skupina),c(.800,.378),3); rq(levene(d$zmena,d$skupina,median),c(.779,.384),3)
v_textu('*F*(1, 30) = 0,80, *p* = 0,378','6,82 a 5,73 bodu')

# Tea tasting (05): Clopper-Pearson intervals in JASP, Wilson intervals of chapter 9, exercise 4.
d <- cti('05_ochutnavka_caje'); f <- as.integer(table(d$volba))
rq(cp(30,80),c(.269,.490),3); rq(wilson(30,80),c(.277,.485),3)
rq(cp(31,80),c(.281,.503),3); rq(cp(12,80),c(.080,.247),3); rq(wilson(31,80),c(.29,.50),2); rq(wilson(12,80),c(.09,.24),2)
g <- chisq.test(f,p=c(.2,.2,.3,.3)); rq(g$expected,c(16,16,24,24),0); rq(g$statistic,3.417,3); rq(g$p.value,.332,3)
stopifnot(isTRUE(all.equal(chisq.test(f,p=c(2,2,3,3),rescale.p=TRUE)$statistic,g$statistic)))
v_textu('1+0+0{,}375+2{,}042=3{,}417','*p* = 0,332')

# Questionnaire (06): Two Proportions output (table 11.14), phi, table 11.16 and the reported Newcombe interval.
d <- cti('06_dotaznik_studentu')
rq(cp(40,100),c(.303,.503),3); rq(cp(30,100),c(.212,.400),3); rq(wilson(40,100),c(.309,.498),3); rq(wilson(30,100),c(.219,.396),3)
rq(wald(40,100,30,100),c(-.031,.231),3); rq(newcombe(40,100,30,100)*100,c(-3.2,22.7),1)
rq(rr(40,100,30,100),c(1.333,.908,1.957),3); rq(or(40,60,30,70),c(1.556,.866,2.794),3); rq(sqrt(2.198/200),.105,3)
rq(c(40*60,30*70)/200,c(12,10.5),1); stopifnot(min(chisq.test(table(d$pohlavi,d$stres))$expected)==35)
ch <- is.na(d$strategie)
rq(100*c(tapply(ch,d$pohlavi,mean),tapply(ch,d$rocnik,mean),tapply(ch,factor(d$stres,c(0,1)),mean),mean(ch)),
   c(9.0,11.0,10.4,10.4,9.1,11.5,7.1,10.0),1)
rq(100*range(tapply(!ch,d$pohlavi,mean)),c(89,91),0)
t5 <- table(d$pohlavi,d$strategie); rq(100*prop.table(t5,1),c(35.2,33.7,36.3,40.4,28.6,25.8),1)
stopifnot(identical(as.integer(t5),c(32L,30L,33L,36L,26L,23L)))
v_textu('9 ze 100 | 9,0 %','6 ze 66 | 9,1 %','15 ze 130 | 11,5 %','5 ze 70 | 7,1 %')
# Bar chart of conditional proportions (rocnik x strategie) and exercise 5f (pohlavi x strategie).
t6 <- table(d$rocnik,d$strategie); stopifnot(all(rowSums(t6)==60))
rq(prop.table(t6,1),c(.47,.37,.20,.23,.42,.50,.30,.22,.30),2)
rq(prop.table(t5,1),c(.35,.34,.36,.40,.29,.26),2); stopifnot(identical(as.integer(rowSums(t5)),c(91L,89L)))
v_textu('(0,47; 0,37; 0,20)','(0,23; 0,42; 0,50)','0,35; 0,36 a 0,29, sloupce mužů 0,34; 0,40 a 0,26','91 žen a 89 mužů')

# Opinion (07): proportions before and after in the paired table.
d <- cti('07_nazor_na_statistiku'); d <- d[!is.na(d$po),]
rq(100*c(mean(d$pred),mean(d$po),mean(d$po)-mean(d$pred)),c(46.7,60.0,13.3),1); rq((11-3)/60,.133,3)
rq(cp(11,14),c(.492,.953),3); rq(cp(3,14),c(.047,.508),3)

# Correlations (08): listwise matrix, missingness of the second part, exercise 6 (bootstrap is random:
# the quoted bounds are checked against the range of three bootstrap runs with 1 999 resamples).
d <- cti('08_uzkost_a_vykon'); u <- na.omit(d)
rq(cor(u$uzkost,u$vykon),-.598,3); rq(cor(u[,c('uzkost','vykon','stres','spanek')])[c(3,7,4,8,12)],c(.446,-.240,-.232,.232,-.561),3)
ch <- is.na(d$stres); rq(diff(tapply(d$vykon,ch,mean)),21.5-18.367,3); stopifnot(abs((21.5-18.367)/sd(d$vykon)-2/3)<.03)  # "zhruba dvě třetiny směrodatné odchylky výkonu"
meze <- sapply(1:3,function(seed) { set.seed(seed); b <- replicate(1999,{i <- sample(40,replace=TRUE)
  c(cor(d$uzkost[i],d$vykon[i],method='spearman'),cor(d$uzkost[i],d$vykon[i],method='kendall'))})
  apply(b,1,quantile,c(.025,.975)) })
stopifnot(all(abs(meze-c(-.75,-.28,-.60,-.22))<.02))
v_textu('(−0,75; −0,28) pro $r_s$ a (−0,60; −0,22)','(−0,754; −0,283) a (−0,596; −0,220)')
# Scatter plots: points visible without jitter (38 of 40, 26 of 30), the duplicated pairs of exercise 7a,
# the line read as a conditional mean and its band (geom_smooth method lm, 95% confidence band) in Plot Builder.
stopifnot(nrow(unique(d[,c('uzkost','vykon')]))==38)
k <- na.omit(d[,c('stres','spanek')]); stopifnot(nrow(k)==30,nrow(unique(k))==26,all(k$spanek%%1==0),all(range(k$spanek)==c(1,7)))
dup <- unique(k[duplicated(k),]); stopifnot(identical(paste(dup$stres[order(dup$stres)],dup$spanek[order(dup$stres)]),c('6 5','7 4','9 5','10 3')))
m <- lm(vykon~uzkost,d); p <- predict(m,data.frame(uzkost=c(11,15,25,37)),interval='confidence')
rq(p[,'fit'],c(25,23,18.5,13),0); rq(p[2:3,'fit'],c(23,18.5),1); rq(p[3,c('lwr','upr')],c(17,20),0)
v_textu('38 bodů místo 40','jen 26 bodů','stres 6 a spánek 5, stres 7 a spánek 4, stres 9 a spánek 5, stres 10 a spánek 3',
        'při úzkosti 15 bodů leží přímka u výkonu asi 23 bodů, při úzkosti 25 bodů asi u 18,5 bodu','zhruba od 17 do 20 bodů výkonu')
cat('Kapitola 11: čísla výkladu, tabulek a cvičení souhlasí s nezávislým výpočtem.\n')
