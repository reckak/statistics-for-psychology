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
# Answer key drawn in advance (A 11, B 11, C 11, D 12, E 12); half of each section is closed.
klic <- strsplit(c('DADDC','DBEA','ADAEEA','CBAEC','CAEBC','DACACDC','CEBBCB','BEEBDE','AEADDBD','DBEECB'),'')
pocty <- 2*lengths(klic); konce <- cumsum(pocty); zacatky <- konce-pocty+1
stopifnot(sum(pocty)==114, sum(lengths(klic))==57)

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
    if (q[1]!=sprintf('### %d. %s otázka {#otazka-12-%03d .unnumbered}',c0,druh,c0)) p('nadpis má být "',sprintf('### %d. %s otázka {#otazka-12-%03d .unnumbered}',c0,druh,c0),'"')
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
  over(10,12*14,168,'=168$')
  over(11,c(30/40,10/50)*100,c(75,20),c('75 %','20 %'))
  kum <- c(1,3,7,13,21,26,30); over(12,30-kum[5],9,'9')
  probuzeni <- c(6.5,7,7.5,8,8,8.5,9,10)
  over(15,as.vector(table(cut(probuzeni,6:10))),c(2,3,2,1),'jsou 2 (6,5 a 7,0), 3')
  over(15,as.vector(table(cut(probuzeni,6:10,right=FALSE))),c(1,2,3,1),'1, 2, 3 a 1')
  over(16,16/sum(c(1,1,2,3,5,12,16))*100,40,'40 %')
  over(17,c(2*2,40/20,40/160*100,20/50*100),c(4,2,25,40),c('=4$krát','=25$ %','=40$ %'))
  a <- c(2,3,3,5,6,11); b <- replace(a,6,29); over(19,c(mean(b)-mean(a),median(b)-median(a)),c(3,0),'o 3 nápady, medián a modus se nezmění')
  over(20,(25*8-20*7)/5,12,'12 dní')
  over(21,q7(c(6,3,20,2,9,3,12,4,7),.75),9,'9 nápadů')
  over(22,var(c(3,9,6,3,9)),9,'9')
  over(23,10+1.5*(10-6),16,'končí na 15')
  g <- c(1,2,3,3,4,5,5,5,8,11); over(25,c(mean(g<=5)*100,q7(g,.8)),c(80,5.6),c('=80$','5{,}6'))
  d <- c(2,3,4,6,25); d2 <- replace(d,5,60); over(27,c(mad(d,constant=1),mad(d2,constant=1),diff(range(d)),diff(range(d2))),c(2,2,23,58),c('MedAD = 2 dny','z 23 na 58'))
  over(27,as.numeric(sd(d2)>sd(d)),1,'vzroste')
  over(28,c(1.5*60,1.2*60,.5*60,(.5*60)^2,90-6,72-6),c(90,72,30,900,84,66),c('=90$','=72$','=30$','=900$','84 min','66 min'))
  over(31,c((42-36)/6,(42-48)/3),c(1,-2),c('$z=1$','$z=-2$'))
  over(34,68/2+95/2,81.5,'81,5 %'); over(34,100*(pnorm(2)-pnorm(-1)),81.9,character(),.05)
  over(36,c((130-100)/15,50+10*2),c(2,70),c('=2$','=70$')); over(36,100*pnorm(-2),2.3,'2,3 %',.05)
  over(37,c(60-2*8,60+8),c(44,68),c('=44$','=68$'))
  over(38,ceiling(c(.6,.95,1.05)*2+5),c(7,7,8),'sten 7, třetí sten 8')
  over(41,1-.8^2,.36,'0,36'); over(42,12/30*100,40,'40 %')
  over(45,(.1*.9)/(.1*.9+.9*.1),.5,'0,50')
  over(46,c(.2*.5,.2+.25-.1),c(.1,.35),c('0{,}10$','0{,}35$'))
  over(48,c(90/(90+990),(.5*.9)/(.5*.9+.5*.1)),c(1/12,.9),c('1/12','0{,}083'))
  over(49,c(choose(4,2),dbinom(2,4,.5)),c(6,.375),c('=6$','0{,}375'))
  over(50,c(400*.2,sqrt(400*.2*.8)),c(80,8),c('=80$','=8$'))
  over(53,sqrt(.2*.8/400),.02,'0,02')
  over(58,c(5/sqrt(25),(22-20)/(5/sqrt(25))),c(1,2),c('=1$ bod','2,5 %')); over(58,100*pnorm(-2),2.3,'2,3 %',.05)
  over(59,50*(6/3)^2,200,'200$ lidí'); over(59,6/sqrt(2),4.2,'4,2 s',.05)
  over(60,c(12/sqrt(36),(54-60)/(12/sqrt(36))),c(2,-3),c('=2$ body','=-3$')); over(60,2*pnorm(-3),.0027,'0,0027',5e-5)
  over(63,12*.05,.6,'0{,}6$'); over(63,1-.95^12,.46,'0,46',.005)
  over(69,30+c(-2,2)*8/sqrt(64),c(28,32),'(28; 32)')
  over(71,c(5/sqrt(25),25-1,(43-40)/(5/sqrt(25))),c(1,24,3),c('=24$','=3$')); over(71,qt(.975,24:26),c(2.064,2.060,2.056),'2,064',5e-4)
  over(72,c(4/sqrt(100/25),4*2),c(2,8),c('2 vůně','8 vůní')); over(72,4*qnorm(.995)/qnorm(.975),5.3,'5,3',.05)
  over(73,24+c(-2,2)*1.5,c(21,27),'(21;\\ 27)')
  over(78,6/(8/sqrt(16)),3,'3,00')
  over(81,2*sqrt(1.2^2+1.6^2),4,'4,0 bodu')
  over(82,c(2/4,(2/(4*sqrt(2/80)))/(2/(4*sqrt(2/20)))),c(.5,2),'*t* vzroste přibližně dvakrát'); over(82,2/(4*sqrt(2/20)),1.58,character(),.005)
  pred <- c(14,9,17,18,8,12); po <- c(10,8,12,NA,6,9); r <- na.omit(po-pred); over(83,c(length(r),mean(r),length(r)-1,mean(po,na.rm=TRUE)-mean(pred)),c(5,-3,4,-4),c('=-3$','=4$','=-4$'))
  over(84,c(sqrt(9/30+9/30),1/sqrt(30)),c(.77,.18),c('0{,}77','0{,}18'),.005)
  over(85,c(1.5/.6,25+25-2,1.5-2*.6,1.5+2*.6),c(2.5,48,.3,2.7),c('=2{,}5$','=48$','(0{,}3;\\ 2{,}7)'))
  over(90,80*48/120,32,'32'); f <- c(6,8,10,10,12,14); over(91,c(unname(chisq.test(f)$statistic),5),c(4,5),c('=4$','s 5 stupni'))
  over(92,(30/30)/(20/60),3,'Šance abstinence je s aplikací trojnásobná'); over(94,c(15+5,(15-5)/100),c(20,.1),c('20 dvojic','0,10'))
  over(95,sqrt(25/10000),.05,'0,05')
  wil <- function(k,n) as.numeric(prop.test(k,n,correct=FALSE)$conf.int)
  over(96,wil(120,800),c(.127,.176),c('0,127','0,176'),5e-4); over(96,c(diff(wil(30,200)),diff(wil(120,800))),c(.10,.05),c('0,10','0,05'),.005)
  t97 <- chisq.test(matrix(c(30,20,20,30),2),correct=FALSE); over(97,c(unname(t97$statistic),t97$expected),c(4,rep(25,4)),c('=25$','=4$')); over(97,t97$p.value,.046,'0,046',5e-4); over(97,qchisq(.95,1:3),c(3.84,5.99,7.81),'3,84',.006)
  t99 <- chisq.test(matrix(c(35,25,15,15,25,35),3),correct=FALSE); over(99,c(unname(t99$statistic),35/50*100,50,15/50*100),c(16,70,50,30),c('70 %','50 %','30 %')); over(99,t99$stdres[,1],c(3.46,0,-3.46),character(),.005)
  t100 <- suppressWarnings(chisq.test(matrix(c(2,6,8,4),2),correct=FALSE)); over(100,as.vector(t100$expected),c(4,4,6,6),c('=4$','=6$')); over(100,unname(t100$statistic),3.33,'3,33',.005)
  over(101,c(100*(.01-.02),.01/.02),c(-1,.5),c('−1 procentní bod','=0{,}5$')); over(101,(10/990)/(20/980),.49,'0,49',.006)
  over(102,binom.test(6,6)$p.value,.031,'0{,}031',5e-4)
  over(104,3/(3*5),.2,'$0{,}20$')
  over(109,unname(cor(c(2,5,6,8,11),c(6,3,4,10,9),method='kendall')),.4,'0{,}4$')
  tr <- function(r,n) r*sqrt(n-2)/sqrt(1-r^2); over(110,c(tr(.6,18),tr(.6,6)),c(3,1.5),c('=3$','=1{,}5$')); over(110,qt(.975,c(16,4)),c(2.12,2.78),c('2,12','2,78'),.005)
  # Intervals and p-values given in the questions have to be mutually consistent.
  over(70,diff(c(12.25,12.75))/diff(c(12.20,12.80)),qt(.95,399)/qt(.975,399),character(),.02)
  over(74,c(40.1-40.1+diff(c(38.69,41.51))/diff(c(38.41,41.79))),qt(.95,99)/qt(.975,99),character(),.005)
  over(87,diff(c(-2.4,1.4))/diff(c(-2.8,1.8)),qt(.95,78)/qt(.975,78),character(),.02)
  over(68,pt((22-20)/(diff(c(19.73,24.27))/2/qt(.975,24)),24,lower.tail=FALSE),.041,character(),.001)
  cat('Přepočítáno',prepoctu,'hodnot.\n')
}
if (length(potize)) { cat('\nPOTÍŽE:\n- ',paste(potize,collapse='\n- '),'\n',sep=''); quit(status=1) }
cat('Struktura v pořádku: ',soubor,' (',sum(pocty[cisla]),' otázek, polovina uzavřených)\n',sep='')
