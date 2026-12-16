# Structural checks of chapter 12 (practice questions, R94): numbering, half open and half closed questions,
# five options with five explanations, the pre-drawn answer key, folded hints and solutions, link targets and
# superficial cues (option lengths). With no argument it checks the whole chapter, including the recomputed
# numeric answers; with a path it checks one section draft (file with a single "## Kapitola N:" heading).
# Usage: Rscript --vanilla quarto/_verification/check-chapter-12.R [draft.qmd]
if (.Platform$OS.type=='windows') Sys.setlocale('LC_CTYPE','.UTF-8')
arg <- commandArgs(TRUE)
soubor <- if (length(arg)) arg[1] else 'quarto/kapitola_12.qmd'
x <- readLines(soubor,encoding='UTF-8',warn=FALSE)
potize <- character(); potiz <- function(...) potize <<- c(potize,paste0(...))
# Answer key drawn in advance (A 11, B 11, C 11, D 12, E 12); six closed questions added 2026-12-15 were drawn
# the same way (A 13, B 12, C 13, D 13, E 12 in all). Half of each section is closed.
klic <- strsplit(c('DADDCA','DBEAD','ADAEEAB','CBAEC','CAEBCAEC','DACACDCCB','CEBBCB','BEEBDE','AEADDBDBA','DBEECBDCE'),'')
pocty <- 2*lengths(klic); konce <- cumsum(pocty); zacatky <- konce-pocty+1
stopifnot(sum(pocty)==140, all(table(unlist(klic))==14))
# Keep the original question anchors when the displayed numbers change.
id_otazky <- c(1:16,131,17:20,132,21:50,133:134,51:56,135:136,57:64,127,65:72,128,73:103,137:138,104:110,139:140,111:118,129,119:126,130)
# Questions 131-140: set.seed(20261217); sample(LETTERS[1:5]) gives D E C B A.
# New key positions drawn without replacement from B and E (set.seed(20261216)).

oddily <- grep('^## Kapitola [0-9]+: .+ \\{#sec-procvicovani-[0-9]{2}\\}$',x)
cisla <- as.integer(sub('^## Kapitola ([0-9]+):.*','\\1',x[oddily]))
if (!length(arg) && !identical(cisla,1:10)) potiz('Kapitola nemá deset oddílů v pořadí 1-10.')
if (length(arg) && length(cisla)!=1) stop('Soubor musí mít právě jeden oddíl "## Kapitola N: ... {#sec-procvicovani-NN}".')

ciste <- function(s) { s <- gsub('\\[([^]]*)\\]\\([^)]*\\)','\\1',s); gsub('[$*~{}\\\\]|mathrm|text','',s) }
seznam <- function(blok) {
  i <- grep('^[A-E]\\.  \\S',blok)
  list(pismena=sub('^([A-E])\\..*','\\1',blok[i]), text=sub('^[A-E]\\.  ','',blok[i]))
}
# Content of the first fenced div opened by a line matching `vzor`.
blok <- function(t,vzor) {
  z <- grep(vzor,t)[1]; if (is.na(z)) return(NULL)
  h <- 0; for (i in z:length(t)) {
    if (grepl('^:::+ *\\{',t[i])) h <- h+1 else if (grepl('^:::+ *$',t[i])) h <- h-1
    if (h==0) return(t[(z+1):(i-1)])
  }
  NULL
}
cile <- list(); ma_cil <- function(f,id) {
  if (is.null(cile[[f]])) cile[[f]] <<- paste(readLines(file.path('quarto',f),encoding='UTF-8',warn=FALSE),collapse='\n')
  grepl(paste0('#',id,'[ }"]'),cile[[f]])
}
delky <- data.frame()
for (k in seq_along(cisla)) {
  n <- cisla[k]; od <- oddily[k]; do <- if (k<length(oddily)) oddily[k+1]-1 else length(x)
  t <- x[od:do]; o <- grep('^### ',t)
  o_cisla <- as.integer(sub('^### ([0-9]+)\\..*','\\1',t[o]))
  if (!identical(o_cisla,zacatky[n]:konce[n])) { potiz('Kapitola ',n,': očekávám otázky ',zacatky[n],'-',konce[n],', jsou ',paste(o_cisla,collapse=',')); next }
  pulka <- pocty[n]/2
  for (j in seq_along(o)) {
    c0 <- o_cisla[j]; uz <- j<=pulka; druh <- if (uz) 'Uzavřená' else 'Otevřená'
    q <- t[o[j]:(if (j<length(o)) o[j+1]-1 else length(t))]; p <- function(...) potiz('Otázka ',c0,': ',...)
    if (q[1]!=sprintf('### %d. %s otázka {#otazka-12-%03d .unnumbered}',c0,druh,id_otazky[c0])) p('nadpis má být "',sprintf('### %d. %s otázka {#otazka-12-%03d .unnumbered}',c0,druh,id_otazky[c0]),'"')
    res <- blok(q,'^::: \\{\\.callout-note collapse="true" title="Ukázat řešení"\\}$')
    if (is.null(res)) { p('chybí blok Ukázat řešení'); next }
    if (sum(grepl('title="Ukázat řešení"',q))!=1) p('má mít právě jedno řešení')
    if (!any(grepl('^Výklad: \\[',res))) p('řešení nemá odkaz na výklad')
    od2 <- regmatches(q,gregexpr('\\]\\((kapitola_[0-9]{2}\\.qmd)#([^)]+)\\)',q))
    for (u in unlist(od2)) { f <- sub('.*\\((kapitola_[0-9]{2}\\.qmd)#.*','\\1',u); id <- sub('.*#([^)]+)\\)','\\1',u)
      if (!ma_cil(f,id)) p('odkaz na neexistující cíl ',f,'#',id) }
    if (any(grepl('rozložení|callout-(note|tip|warning)(?! collapse="true")',q,perl=TRUE))) p('slovo "rozložení" nebo blok, který není sbalený')
    if (uz) {
      pis <- klic[[n]][j]
      moz <- blok(q,paste0('^::: \\{\\.uzavrena-otazka data-spravne="',pis,'"\\}$'))
      if (is.null(moz)) { p('chybí možnosti nebo data-spravne není podle klíče (',pis,')'); next }
      a <- seznam(moz); b <- seznam(res)
      if (!identical(a$pismena,LETTERS[1:5])) p('možnosti nejsou A-E ve tvaru "A.  text"')
      if (!identical(b$pismena,LETTERS[1:5])) p('vysvětlení nejsou A-E ve tvaru "A.  text"')
      if (!any(res==paste0('Správně je **',pis,'**.'))) p('řešení nezačíná větou "Správně je **',pis,'**."')
      if (any(duplicated(a$text))) p('dvě stejné možnosti')
      if (any(grepl('všechny uvedené|žádná z uveden|žádné z uveden|obojí uvedené',a$text,ignore.case=TRUE))) p('zakázaná souhrnná možnost')
      chybna <- b$text[b$pismena!=pis]
      if (any(grepl('^(Správně|Nesprávně)|správná odpověď|správná možnost|možnost[iu]? [A-E]\\b',chybna))) p('vysvětlení chybné možnosti prozrazuje odpověď nebo odkazuje na jinou')
      if (length(a$text)==5) { d <- nchar(ciste(a$text)); s <- match(pis,LETTERS)
        delky <- rbind(delky,data.frame(otazka=c0,min=min(d),max=max(d),spravna=d[s],pomer=round(max(d)/min(d),2),
          nejdelsi=d[s]==max(d)&&sum(d==max(d))==1, nejkratsi=d[s]==min(d)&&sum(d==min(d))==1)) }
    } else {
      nap <- blok(q,'^::: \\{\\.callout-tip collapse="true" title="Ukázat nápovědu"\\}$')
      if (is.null(nap)) p('chybí blok Ukázat nápovědu')
      if (!any(grepl('^\\*\\*Nesmí chybět:\\*\\* ',res))) p('řešení nemá odstavec "**Nesmí chybět:** ..."')
    }
  }
}
if (nrow(delky)) {
  cat('Délky možností (znaky):\n'); print(delky,row.names=FALSE)
  siroke <- delky$otazka[delky$pomer>1.5 & delky$max>=25]
  if (length(siroke)) potiz('Možnosti se délkou příliš liší (poměr nad 1,5) u otázek ',paste(siroke,collapse=', '))
  slovni <- delky[delky$max>=25,]
  cat(sprintf('Správná je jediná nejdelší u %d a jediná nejkratší u %d z %d slovních otázek.\n',sum(slovni$nejdelsi),sum(slovni$nejkratsi),nrow(slovni)))
  mez <- if (length(arg)) 2 else ceiling(.25*nrow(slovni))
  if (sum(slovni$nejdelsi)>mez) potiz('Správná možnost je příliš často nejdelší.')
  if (sum(slovni$nejkratsi)>mez) potiz('Správná možnost je příliš často nejkratší.')
}
# Recomputed numeric answers (whole chapter only): `vyjde` is computed here from the data in the question,
# `text` is how the chapter prints it. Closed questions compare the correct option, open ones the solution.
if (!length(arg)) {
  hlavy <- grep('^### [0-9]+\\. ',x); prepoctu <- 0
  cast <- function(q) { i <- grep(sprintf('^### %d\\. ',q),x); t <- x[i:(min(c(hlavy[hlavy>i],length(x)+1))-1)]
    r <- grep('title="Ukázat řešení"',t); m <- grep('\\.uzavrena-otazka',t)
    if (length(m)) { p <- sub('.*data-spravne="(.)".*','\\1',t[m]); v <- t[m:r]; grep(paste0('^',p,'\\.  '),v,value=TRUE) } else paste(t[r:length(t)],collapse=' ') }
  over <- function(q,vyjde,ocekavano,text,tol=1e-9) {
    prepoctu <<- prepoctu+length(vyjde)
    if (length(vyjde)!=length(ocekavano) || any(abs(vyjde-ocekavano)>tol)) potiz('Otázka ',q,': přepočet dává ',paste(signif(vyjde,6),collapse='; '),', v textu má být ',paste(ocekavano,collapse='; '))
    for (s in text) if (!grepl(s,cast(q),fixed=TRUE)) potiz('Otázka ',q,': v odpovědi chybí "',s,'"')
  }
  q7 <- function(v,p) unname(quantile(v,p,type=7))
  over(11,12*14,168,'=168$')
  over(13,c(30/40,10/50)*100,c(75,20),c('75 %','20 %'))
  kum <- c(1,3,7,13,21,26,30); over(14,30-kum[5],9,'9')
  probuzeni <- c(6.5,7,7.5,8,8,8.5,9,10)
  over(18,as.vector(table(cut(probuzeni,6:10))),c(2,3,2,1),'jsou 2 (6,5 a 7,0), 3')
  over(18,as.vector(table(cut(probuzeni,6:10,right=FALSE))),c(1,2,3,1),'1, 2, 3 a 1')
  over(19,16/sum(c(1,1,2,3,5,12,16))*100,40,'40 %')
  over(20,c(2*2,40/20),c(4,2),c('=4$krát','=2$krát'))
  over(46,100*3/400,.75,'0{,}75')
  a <- c(2,3,3,5,6,11); b <- replace(a,6,29); over(23,c(mean(b)-mean(a),median(b)-median(a)),c(3,0),'o 3 nápady, medián a modus se nezmění')
  over(24,(25*8-20*7)/5,12,'12 dní')
  over(25,q7(c(6,3,20,2,9,3,12,4,7),.75),9,'9 nápadů')
  over(26,var(c(3,9,6,3,9)),9,'9')
  over(27,10+1.5*(10-6),16,'končí na 15')
  g <- c(1,2,3,3,4,5,5,5,8,11); over(30,c(mean(g<=5)*100,q7(g,.8)),c(80,5.6),c('=80$','5{,}6'))
  d <- c(2,3,4,6,25); d2 <- replace(d,5,60); over(32,c(mad(d,constant=1),mad(d2,constant=1),diff(range(d)),diff(range(d2))),c(2,2,23,58),c('MedAD = 2 dny','z 23 na 58'))
  over(32,as.numeric(sd(d2)>sd(d)),1,'vzroste')
  over(33,c(1.5*60,1.2*60,.5*60,(.5*60)^2,90-6,72-6),c(90,72,30,900,84,66),c('=90$','=72$','=30$','=900$','84 min','66 min'))
  over(37,c((42-36)/6,(42-48)/3),c(1,-2),c('$z=1$','$z=-2$'))
  over(40,68/2+95/2,81.5,'81,5 %'); over(40,100*(pnorm(2)-pnorm(-1)),81.9,character(),.05)
  over(42,c((130-100)/15,50+10*2),c(2,70),c('=2$','=70$')); over(42,100*pnorm(-2),2.3,'2,3 %',.05)
  over(43,c(60-2*8,60+8),c(44,68),c('=44$','=68$'))
  over(44,ceiling(c(.6,.95,1.05)*2+5),c(7,7,8),'sten 7, třetí sten 8')
  over(47,1-.8^2,.36,'0,36'); over(48,12/30*100,40,'40 %')
  over(51,(.1*.9)/(.1*.9+.9*.1),.5,'0,50')
  over(55,c(.2*.5,.2+.25-.1),c(.1,.35),c('0{,}10$','0{,}35$'))
  over(57,c(90/(90+990),(.5*.9)/(.5*.9+.5*.1)),c(1/12,.9),c('1/12','0{,}083'))
  over(58,c(choose(4,2),dbinom(2,4,.5)),c(6,.375),c('=6$','0{,}375'))
  over(59,c(400*.2,sqrt(400*.2*.8)),c(80,8),c('=80$','=8$'))
  over(65,sqrt(.2*.8/400),.02,'0,02')
  over(72,c(5/sqrt(25),(22-20)/(5/sqrt(25))),c(1,2),c('=1$ bod','2,5 %')); over(72,100*pnorm(-2),2.3,'2,3 %',.05)
  over(73,50*(6/3)^2,200,'200$ lidí'); over(73,6/sqrt(2),4.2,'4,2 s',.05)
  over(74,c(12/sqrt(36),(54-60)/(12/sqrt(36))),c(2,-3),c('=2$ body','=-3$')); over(74,2*pnorm(-3),.0027,'0,0027',5e-5)
  over(77,12*.05,.6,'0{,}6$'); over(77,1-.95^12,.46,'0,46',.005)
  over(85,30+c(-2,2)*8/sqrt(64),c(28,32),'(28; 32)')
  over(87,c(5/sqrt(25),25-1,(43-40)/(5/sqrt(25))),c(1,24,3),c('=24$','=3$')); over(87,qt(.975,24:26),c(2.064,2.060,2.056),'2,064',5e-4)
  over(88,c(4/sqrt(100/25),4*2),c(2,8),c('2 vůně','8 vůní')); over(88,4*qnorm(.995)/qnorm(.975),5.3,'5,3',.05)
  over(89,24+c(-2,2)*1.5,c(21,27),'(21;\\ 27)')
  over(94,6/(8/sqrt(16)),3,'3,00')
  over(97,2*sqrt(1.2^2+1.6^2),4,'4,0 bodu')
  over(98,c(2/4,(2/(4*sqrt(2/80)))/(2/(4*sqrt(2/20)))),c(.5,2),'*t* vzroste přibližně dvakrát'); over(98,2/(4*sqrt(2/20)),1.58,character(),.005)
  pred <- c(14,9,17,18,8,12); po <- c(10,8,12,NA,6,9); r <- na.omit(po-pred); over(99,c(length(r),mean(r),length(r)-1,mean(po,na.rm=TRUE)-mean(pred)),c(5,-3,4,-4),c('=-3$','=4$','=-4$'))
  over(100,c(sqrt(9/30+9/30),1/sqrt(30)),c(.77,.18),c('0{,}77','0{,}18'),.005)
  over(101,c(1.5/.6,25+25-2,1.5-2*.6,1.5+2*.6),c(2.5,48,.3,2.7),c('=2{,}5$','=48$','(0{,}3;\\ 2{,}7)'))
  over(106,80*48/120,32,'32'); f <- c(6,8,10,10,12,14); over(107,c(unname(chisq.test(f)$statistic),5),c(4,5),c('=4$','s 5 stupni'))
  over(108,(30/30)/(20/60),3,'Šance abstinence je s aplikací trojnásobná'); over(110,c(15+5,(15-5)/100),c(20,.1),c('20 dvojic','0,10'))
  over(111,sqrt(25/10000),.05,'0,05')
  wil <- function(k,n) as.numeric(prop.test(k,n,correct=FALSE)$conf.int)
  over(114,wil(120,800),c(.127,.176),c('0,127','0,176'),5e-4); over(114,c(diff(wil(30,200)),diff(wil(120,800))),c(.10,.05),c('0,10','0,05'),.005)
  t97 <- chisq.test(matrix(c(30,20,20,30),2),correct=FALSE); over(115,c(unname(t97$statistic),t97$expected),c(4,rep(25,4)),c('=25$','=4$')); over(115,t97$p.value,.046,'0,046',5e-4); over(115,qchisq(.95,1:3),c(3.84,5.99,7.81),'3,84',.006)
  t99 <- chisq.test(matrix(c(35,25,15,15,25,35),3),correct=FALSE); over(117,c(unname(t99$statistic),35/50*100,50,15/50*100),c(16,70,50,30),c('70 %','50 %','30 %')); over(117,t99$stdres[,1],c(3.46,0,-3.46),character(),.005)
  t100 <- suppressWarnings(chisq.test(matrix(c(2,6,8,4),2),correct=FALSE)); over(118,as.vector(t100$expected),c(4,4,6,6),c('=4$','=6$')); over(118,unname(t100$statistic),3.33,'3,33',.005)
  over(119,c(100*(.01-.02),.01/.02),c(-1,.5),c('−1 procentní bod','=0{,}5$')); over(119,(10/990)/(20/980),.49,'0,49',.006)
  over(120,binom.test(6,6)$p.value,.031,'0{,}031',5e-4)
  over(124,3/(3*5),.2,'$0{,}20$')
  over(132,unname(cor(c(2,5,6,8,11),c(6,3,4,10,9),method='kendall')),.4,'0{,}4$')
  tr <- function(r,n) r*sqrt(n-2)/sqrt(1-r^2); over(133,c(tr(.6,18),tr(.6,6)),c(3,1.5),c('=3$','=1{,}5$')); over(133,qt(.975,c(16,4)),c(2.12,2.78),c('2,12','2,78'),.005)
  # Questions added 2026-12-15 (inspired by C10 and the author's requests). For closed questions `over` checks
  # the correct option; `cele` checks the explanation anywhere in the question.
  cele <- function(q,texty) { i <- grep(sprintf('^### %d\\. ',q),x); t <- paste(x[i:(min(c(hlavy[hlavy>i],length(x)+1))-1)],collapse=' ')
    for (s in texty) if (!grepl(s,t,fixed=TRUE)) potiz('Otázka ',q,': v řešení chybí "',s,'"') }
  v <- rep(0:4,c(40,45,5,5,5)); over(29,c(mean(v),median(v)),c(.9,1),c('0,9','medián 1')); cele(29,'90/100=0{,}9')
  h1 <- c(8,3,13,6,9,5); h2 <- c(12,17,9,7,13,10); over(36,c(q7(h1,c(.25,.5,.75)),q7(h2,c(.25,.5,.75)),IQR(h1),IQR(h2)),c(5.25,7,8.75,9.25,11,12.75,3.5,3.5),c('5{,}25','8{,}75','9,25 a 12,75','=3{,}5$'))
  over(52,c(12/60,28/140,40/200,12/200,.2*.3),c(.2,.2,.2,.06,.06),character()); cele(52,c('12/60=0{,}20','28/140=0{,}20','0{,}20\\times0{,}30'))
  over(60,c(40/200,5/50,5/200,.25*.2),c(.2,.1,.025,.05),c('5/50=0{,}10','5/200=0{,}025','0{,}25\\times0{,}20=0{,}05'))
  over(70,1-.7,.3,'0,30'); cele(70,'1-0{,}70=0{,}30')
  over(79,c(.05*180,(1-.8)*20,.8*20+.05*180,9/25*100),c(9,4,25,36),c('=9$','=4$','=25$','=36$'))
  Sys.setenv(CH12_NOFIG='1'); source('scripts/kapitola_12.R',encoding='UTF-8'); Sys.unsetenv('CH12_NOFIG')
  over(129,round(unname(ch12_vztah),2),c(-.85,-.91),character()); cele(129,c('r=-0{,}85','r_s=-0{,}91'))
  fi <- function(r,n) tanh(atanh(r)+c(-1,1)*qnorm(.975)/sqrt(n-3))
  over(130,round(c(fi(.62,10),fi(.02,2000),fi(.35,200),fi(.48,12),fi(.12,100)),2),c(-.02,.90,-.02,.06,.22,.47,-.13,.83,-.08,.31),'(0{,}22;\\ 0{,}47)')
  q130 <- paste(x[grep('^### 130\\. ',x)+0:12],collapse=' ')
  for (s in c('(-0{,}02;\\ 0{,}90)','(-0{,}02;\\ 0{,}06)','(-0{,}13;\\ 0{,}83)','(-0{,}08;\\ 0{,}31)')) if (!grepl(s,q130,fixed=TRUE)) potiz('Otázka 130: v možnostech chybí interval ',s)
  over(138,round(unname(ch12_odhad),2),c(.8,-.4,0,0),c('r=0{,}80','r=-0{,}40','r=0{,}00'))
  over(131,round(c(ch12_s_bodem,ch12_bez_bodu),2),c(.20,-.60,.97,.72),character())
  cele(131,c('0,20 na 0,72','−0,60 na +0,72','0,97 na 0,72'))
  stopifnot(identical(as.numeric(ch12_hist$counts),c(4,10,6,3,1,0,1)))
  over(17,sum(ch12_skory>=15),5,'pět studentů')
  kresby <- as.numeric(table(c(2,1,3,2,0,1,2,3,2,2)))
  over(22,c(kresby,kresby/10),c(1,2,5,2,.1,.2,.5,.2),c('| 0 | 1 | 0,1 |','| 1 | 2 | 0,2 |','| 2 | 5 | 0,5 |','| 3 | 2 | 0,2 |'))
  navrhy <- rbind(c(.2,.4,.8),c(.1,.6,.2),c(.2,.5,.3),c(-.1,.7,.4),c(.2,.7,1))
  over(54,which(rowSums(navrhy<0)==0 & abs(rowSums(navrhy)-1)<1e-8),3,'Řádek III')
  over(61,70/100,.70,'70/100=0{,}70')
  over(62,100*c(.5,1-.5,.02,1-.02),c(50,50,2,98),c('50 bez','98 bez'))
  over(112,20*.1,2,'dvě přiznání')
  over(113,sqrt(c(18,20)/(c(100,1000)*2)),c(.30,.10),'třikrát vyšší')
  over(121,100*c(-.04,.20),c(-4,20),c('4 procentní body nižší','20 procentních bodů vyšší'))
  over(122,c((40+5)/(100+50),mean(c(40/100,5/50))),c(.30,.25),c('45/150=0{,}30','0,25'))
  # Power comparisons for the two-sided normal test in questions 71 and 80.
  sila <- function(n,rozdil,sigma,alfa=.05) {
    z <- qnorm(1-alfa/2)
    d <- rozdil*sqrt(n)/sigma
    pnorm(-z-d)+pnorm(d-z)
  }
  puvodni <- sila(50,2,10)
  stopifnot(sila(100,2,10)>puvodni,sila(50,4,10)>puvodni,sila(50,2,15)<puvodni,
            sila(50,3,10,.01)<sila(50,3,10),sila(100,3,10,.01)>sila(50,3,10))
  cele(71,'B.  V prvním případě vzroste, ve druhém vzroste a ve třetím klesne.')
  cele(80,c('z 5 % na 1 %','pravděpodobnost chyby II. druhu vzroste'))
  # Intervals and p-values given in the questions have to be mutually consistent.
  over(86,diff(c(12.25,12.75))/diff(c(12.20,12.80)),qt(.95,399)/qt(.975,399),character(),.02)
  over(90,c(40.1-40.1+diff(c(38.69,41.51))/diff(c(38.41,41.79))),qt(.95,99)/qt(.975,99),character(),.005)
  over(103,diff(c(-2.4,1.4))/diff(c(-2.8,1.8)),qt(.95,78)/qt(.975,78),character(),.02)
  over(84,pt((22-20)/(diff(c(19.73,24.27))/2/qt(.975,24)),24,lower.tail=FALSE),.041,character(),.001)
  cat('Přepočítáno',prepoctu,'hodnot.\n')
}
if (length(potize)) { cat('\nPOTÍŽE:\n- ',paste(potize,collapse='\n- '),'\n',sep=''); quit(status=1) }
cat('Struktura v pořádku: ',soubor,' (',sum(pocty[cisla]),' otázek, polovina uzavřených)\n',sep='')
