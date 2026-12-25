// Student inputs, transcribed from the chapter sources. No exercise solutions.
// A row in a frequency/parameter table is not an invented participant.
import fs from 'node:fs/promises';
const col = v => v.map(x=>[x]);
const item = (name, use, headers, rows, note='Autorské ilustrační údaje. Nejde o skutečný výzkum.') => ({name,use,headers,rows,note});
const vector = (name,use,label,v,note) => item(name,use,[label],col(v),note);
const shared = (await fs.readFile('data/kapitola_02.csv','utf8')).trim().split(/\r?\n/).slice(1).map(l=>l.split(',').map((v,i)=>[1,2,4].includes(i)?(v===''?null:+v):v));
export const inputs = {
  1: [
    item('Data','Datová matice; kontrola v Excelu',['id','spanek_h','slova','cast_dne','odpocatost'],shared.slice(0,6),'Autorská matice. Jeden řádek = jedna návštěva účastníka. P05 spánek neuvedl; nula u P06 je platný výkon.'),
    item('Promenne','Přehled proměnných',['Název','Význam','Hodnoty a jednotky','Chybění'],[
      ['id','Stálý identifikátor účastníka','P01 až P06; jedinečný','Nepřípustné'],
      ['spanek_h','Skutečný spánek před návštěvou bez bdění','0 až 24 hodin','Prázdná buňka'],
      ['slova','Různá správně vybavená slova; minuta čtení a minuta vybavování','Celá čísla 0 až 12','Prázdná buňka'],
      ['cast_dne','Začátek měření','dopoledne před 12:00, odpoledne od 12:00','Prázdná buňka'],
      ['odpocatost','Jak odpočatě se právě cítíte?','1 vůbec, 2 trochu, 3 dost, 4 zcela','Prázdná buňka']]),
    item('Chybeni','Nula a chybějící údaj',['Účastník','slova','Okolnost'],[['A',0,'Úloha dokončena, žádné správné slovo'],['B',null,'Úloha neproběhla, selhal počítač']]),
    item('Oprava_zaznamu','Oprava s oporou v podkladu',['id','Přepis spánku (h)','Původní formulář (h)'],[['P04',50,5]]),
    item('U08_podklady','Cvičení 8: původní formuláře',['id','Záznam o spánku','Záznam o paměťové úloze'],[['K01','6 hodin','Dokončena, 0 správných slov'],['K02','Neuvedeno','8 správných slov'],['K03','7 hodin','Neproběhla pro poruchu počítače']]),
    item('U08_prepis','Cvičení 8: chybná tabulka k opravě',['id','spanek','slova'],[['K01','6 hodin',0],['K01',-99,8],['K03',7,0]],'Záměrně chybný přepis ze zadání. Opravujte podle listu U08_podklady, původní tabulku zachovejte.')
  ],
  2: [
    item('Sest_osob','Úvodní příklad, jmenovatel procent',['id','spanek_h','slova','cast_dne','odpocatost'],shared.slice(0,6)),
    item('Strategie','Výsečový a sloupcový graf',['Strategie','Četnost'],[['Procvičování',14],['Čtení',12],['Vysvětlování',10]]),
    item('Tvary','Obrázek: šest tvarů rozdělení',['Hodnota','Souměrnost','Šikmost doprava','Šikmost doleva','Dva vrcholy','Rovnoměrnost','Odlehlost'],Array.from({length:9},(_,i)=>[i+1,...[[1,2,4,7,10,7,4,2,1],[1,3,10,8,5,3,2,1,1],[1,1,2,3,5,8,10,3,1],[1,6,10,4,1,4,10,6,1],[4,4,4,4,4,4,4,4,4],[1,3,8,9,4,1,0,0,1]].map(v=>v[i])]),'Autorské schematické četnosti. Sloupce představují šest různých rozdělení, nikoli spárovaná měření lidí.'),
    item('Podlaha_strop','Obrázek: meze nástroje',['Počet správných odpovědí','Podlaha: četnost','Strop: četnost'],Array.from({length:13},(_,i)=>[i,[15,7,4,3,2,1,1,1,1,1,0,0,0][i],[0,0,0,1,1,1,1,1,2,3,4,7,15][i]])),
    vector('Stonek','Výklad: stonek a list','Doba (s)',[12,14,14,18,21,23,27,31]),
    vector('U01_odpocatost','Cvičení 1 a 2','Odpočatost (kód 1–4)',[2,3,2,1,4,3,2,3,4,2,3,2],'Autorské údaje. 1 vůbec, 2 trochu, 3 dost, 4 zcela.'),
    item('U03_chybeni','Cvičení 3a',['Odpověď','Četnost'],[['Ano',9],['Ne',11],['Chybí',5]],'Zadáno 25 oslovených; 20 odpovědělo. Četnosti, nikoli jednotliví lidé.'),
    item('U03_ruseni','Cvičení 3b',['Možnost','Počet označení','Počet odpovídajících'],[['Hluk',12,20],['Telefon',14,20],['Únava',6,20]],'Bylo možné označit více možností. Překryvy mezi lidmi nejsou zadány.'),
    vector('U04_chyby','Cvičení 4','Počet chyb',[0,1,1,2,2,2,3,4,4,5]),
    vector('U05_spanek','Cvičení 5','Spánek (h)',[5,5.5,6,6,6.5,7,7.5,8],'Intervaly: více než 4 až 5 včetně, více než 5 až 6 včetně, více než 6 až 7 včetně, více než 7 až 8 včetně.'),
    item('U08_stonek','Cvičení 8: zadání k rekonstrukci',['Stonek','Listy'],[[2,'1 3 3 8'],[3,'0 5'],[4,'2']],'Klíč: 2 | 3 znamená 23 sekund. Sloupec Listy je záměrně textový zápis zadání, nikoli hotové řešení.'),
    item('Podpora','Zavádějící graf; cvičení 9',['Skupina','Ano','Celkem'],[['A',30,40],['B',32,80]])
  ],
  3: [
    vector('Zaklad_data','Střed, odchylky, percentilové pořadí','Doba (min)',[4,5,5,6,10],'Samostatné vstupy k procvičení. Hotové výpočty jsou na listu Priklad a na změny zde nereagují. Variantu s hodnotou 30 místo 10 vyzkoušejte přímo na listu Priklad v buňce A6; potom obnovte 10.'),
    item('Stejny_prumer','Obrázek: stejný průměr, různá variabilita',['Soubor A (min)','Soubor B (min)'],[5,6,6,6,7].map((v,i)=>[v,[2,4,6,8,10][i]])),
    vector('Dva_mody','Výklad modu','Hodnota',[4,4,6,6,9]),
    vector('Sudy_median','Výklad mediánu','Doba (min)',[4,5,6,10]),
    vector('Percentil_ctyri','Výklad: 30. percentil a podíl pozorování','Hodnota',[1,2,3,4]),
    vector('Transformace','Výklad a obrázek: lineární a nelineární převod','Původní skór',[2,3,8,9],'Porovnejte pravidla y = 2 + 3x a y = x². Další příklad obrácení škály 0–10 používá y = 10 − x.'),
    item('Ordinalni_kvantily','Výklad: kvantil odpočatosti',['Kategorie','Četnost','Běžný kód','Alternativní kód'],[['Vůbec',1,1,1],['Trochu',2,2,2],['Dost',2,3,10],['Zcela',1,4,100]],'Stejných šest odpovědí při dvou kódováních. Kódy zachovávají pořadí, nikoli měřené vzdálenosti.'),
    item('Vazeny_prumer','Výklad: spojení skupin',['Skupina','Počet lidí','Průměrná doba (min)'],[['A',10,4],['B',30,8]],'Zadány jsou pouze velikosti skupin a průměry. Jednotlivé časy nejsou známy.'),
    item('Vyjimky_stredu','Obrázek: výjimky z pořadí ukazatelů středu',['Počet pokusů (A)','Četnost A','Počet chyb (B)','Četnost B'],[[1,38,0,8],[2,49,1,7],[3,8,2,3],[4,3,3,1],[5,2,4,1]],'Autorské modelové četnosti: A 100 lidí, B 20 lidí. Řádek je hodnota s četností, nikoli jeden účastník.'),
    vector('Kvantily','Výklad interpolace; cvičení 3 (druhá část)','Doba (min)',[4,5,7,8,9,10,12,13,15,18,22]),
    vector('Orezani','Výklad: 10 %; cvičení 8: 20 % na každém konci','Doba (min)',[2,3,4,5,5,6,7,8,9,31]),
    vector('Boxplot','Výklad: krabicový graf','Skór (body)',[2,5,15,25,30,32,34,36,38,40,40,42,44,44,46,46,48,48,49,50,50,50,51,52,52,54,54,56,56,58,60,60,62,64,66,68,70,75,85,95,98]),
    vector('Populace','Simulace korekce rozptylu','Doba (min)',[2,4,6,8,10],'Známá modelová populace. Nezávislé výběry s vracením: velikosti 5, 20 a 100; po 20 000 opakováních. Graf shrnuje simulaci, nikoli další měření lidí.'),
    item('Spicatost','Obrázek: stejný vrchol; nepovinné cvičení 15',['Skór','Četnost vlevo','Četnost vpravo'],[[-3,0,1],[-1,10,9],[0,80,80],[1,10,9],[3,0,1]]),
    vector('U01_stred','Cvičení 1','Doba (min)',[3,4,4,5,6,20]),
    item('U02_skupiny','Cvičení 2',['Skupina','Počet lidí','Průměr (slova)'],[['A',8,6],['B',12,9]],'Alternativní otázka: co kdyby údaje 6 a 9 byly pouze mediány? Individuální výkony nejsou zadány.'),
    vector('U03_kvantily','Cvičení 3 (první část)','Skór (body)',[1,1,1,3,4,8]),
    item('U04_kategorie','Cvičení 4',['Odpočatost','Kód'],[['Vůbec',1],['Trochu',2],['Dost',3],['Zcela',4]]),
    vector('U05_variabilita','Cvičení 5','Doba (min)',[2,4,6]),
    item('U06_simulace','Cvičení 6: zadané souhrny',['Veličina','Hodnota','Jednotka'],[['Rozptyl populace',8,'min²'],['Velikost výběru',5,'pozorování'],['Průměr rozptylů s dělením n',6.41,'min²'],['Průměr rozptylů s dělením n−1',8.01,'min²']], 'Zaokrouhlené souhrny simulace ze zadání. Nejde o jednotlivá pozorování.'),
    vector('U07_MedAD','Cvičení 7','Doba (min)',[2,3,4,5,16],'Autorské údaje. Ve druhé části nahraďte poslední hodnotu 100 minutami.'),
    vector('U09_boxplot','Cvičení 9','Doba (min)',[1,2,2,3,4,5,6,15]),
    item('U10_transformace','Cvičení 10',['Vstup','Hodnota','Jednotka'],[['Průměr',4,'min'],['Směrodatná odchylka',1.5,'min'],['Medián',3.5,'min'],['Přičítaný čas',2,'min'],['Sekund za minutu',60,'s/min']], 'Zadány jsou souhrny, nikoli jednotlivé doby.'),
    item('U11_strategie','Cvičení 11',['Strategie','Skupina A','Skupina B'],[['A',20,5],['B',0,5],['C',0,5],['D',0,5]]),
    item('Entropie_data','Výklad; nepovinné cvičení 14',['Kategorie','Četnost'],[['A',4],['B',2],['C',2],['D',0]],'Výchozí tři kategorie A–C; D je rozšíření s nulovou četností. Další varianta: 8, 0, 0, 0.'),
    item('U15_sikmost','Nepovinné cvičení 15',['Skór (body)','Četnost'],[[-2,4],[-1,5],[1,10],[3,1]]),
    vector('Dve_hodnoty','Nepovinné rozšíření: všechny výběry dvou hodnot','Doba (min)',[4,8],'Známá modelová populace se dvěma stejně zastoupenými hodnotami. Všechny čtyři výběry dvou hodnot s vracením vypisuje tabulka v kapitole; nejde o měření lidí.'),
    vector('U16_populace','Nepovinné cvičení 16','Doba (min)',[3,9],'Známá modelová populace se dvěma stejně zastoupenými hodnotami. Výběry dvou hodnot s vracením sestavte sami.')
  ],
  4: [
    item('Z_skory','Výklad: dvě různé referenční skupiny',['Test','Skór (body)','Průměr (body)','Směrodatná odchylka (body)'],[['A',60,50,10],['B',42,30,6]]),
    vector('Standardizace','Výklad: standardizace pěti časů','Doba (min)',[4,5,5,6,10]),
    vector('Normalizace','Výklad: normalizace rozdělení přes pořadí','Doba řešení (s)',[11,12,12,13,14,14,14,16,17,19,22,26,31,39,52],'Patnáct seřazených dob; převod přes kompromisní percentilové pořadí a NORM.S.INV ukazuje tabulka ve výkladu.'),
    item('Modely','Výklad: poloha a šířka normálního modelu',['Model','Průměr (body)','Směrodatná odchylka (body)'],[['Základní',50,10],['Posunutý',65,10],['Širší',50,15]]),
    item('Skaly','Výklad a cvičení 7: lineární převody',['Škála','Průměr','Směrodatná odchylka'],[['z',0,1],['T',50,10],['IQ',100,15],['Subtest',10,3]]),
    item('U01_reference','Cvičení 1',['Skupina','Skór (body)','Průměr (body)','Směrodatná odchylka (body)','Z pro zpětný převod'],[['A',62,50,8,-.75],['B',62,65,6,null]]),
    vector('U02_standardizace','Cvičení 2','Doba (min)',[2,2,2,2,12]),
    item('U03_model','Cvičení 3',['Vstup','Hodnota'],[['Průměr (body)',80],['Směrodatná odchylka (body)',5],['Posuzovaná hustota (na bod)',.08],['Hranice (body)',85],['Druhý údaj v alternativním zápisu',25]]),
    item('U04_plochy','Cvičení 4',['Vstup','Hodnota'],[['Průměr (body)',50],['Směrodatná odchylka (body)',10],['Dolní mez (body)',45],['Horní mez (body)',65],['Počet lidí ve skutečné skupině',20],['Nejvýše 45 bodů ve skutečné skupině',8]]),
    item('U05_percentily','Cvičení 5',['Vstup','Hodnota'],[['Průměr (body)',50],['Směrodatná odchylka (body)',10],['Podíl vlevo',.2],['Podíl vpravo',.1],['Prostřední podíl',.9]]),
    item('U06_zaokrouhleni','Cvičení 6',['Vstup','Hodnota'],[['Průměr (body)',50],['Směrodatná odchylka (body)',10],['Zaznamenaný skór (body)',50],['Krok zaokrouhlení (body)',1]]),
    vector('U07_prevody','Cvičení 7','T-skór',[38,50,60,70],'První skór slouží k lineárnímu převodu; ostatní tři k porovnání modelových percentilových pořadí. Parametry škál jsou na listu Skaly.'),
    vector('U08_pasmo','Cvičení 8','Z-skór',[1.2,-.6,0]),
  ],
  5: [
    item('Karticky','Výklad: výsledek, jev, opačný jev, výběr bez vracení',['Slovní druh','Počet kartiček'],[['Podstatné jméno',40],['Sloveso',35],['Přídavné jméno',25]],'Autorská modelová krabice 100 kartiček. Četnosti, nikoli záznamy o lidech.'),
    item('Tabulka_zavislost','Výklad: průnik, sjednocení, podmíněná pravděpodobnost, závislost',['Pohlaví','Zvýšený stres','Nízký stres'],[['Žena',40,60],['Muž',30,70]],'Autorský modelový soubor 200 studentů. Četnosti kombinací, nikoli jednotliví lidé ani skutečný výzkum.'),
    item('Tabulka_nezavislost','Výklad: nezávislé jevy',['Pohlaví','Zvýšený stres','Nízký stres'],[['Žena',30,70],['Muž',30,70]],'Druhý autorský modelový soubor 200 studentů se stejným podílem zvýšeného stresu v obou řádcích.'),
    item('Screening','Výklad: přirozené četnosti, úplná pravděpodobnost, Bayesova věta, dvě prevalence',['Vstup','Hodnota'],[['Počet osob',1000],['Prevalence v poradně',.1],['Senzitivita',.95],['Specificita',.9],['Prevalence při plošném použití',.01],['Počet osob pro srovnání prevalencí',10000]],'Modelové hodnoty zvolené pro výklad. Nejde o vlastnosti skutečného dotazníku ani o skutečný výskyt poruchy. Při srovnání skupin předpokládáme stejnou senzitivitu a specificitu. Hotový výpočet je na listu Bayes.'),
    item('Test_hadani','Výklad: rozdělení pravděpodobnosti, kombinace, binomické rozdělení',['Vstup','Hodnota'],[['Počet otázek krátkého testu',5],['Počet možností u otázky',4],['Pravděpodobnost správného tipu',.25],['Počet otázek delšího testu',20],['Hodnota pro právě a nejvýše',5],['Hranice pro alespoň',10]],'Model zcela náhodného a nezávislého tipování; každá otázka má jedinou správnou možnost. Hotové výpočty jsou na listech Binom a Binom_20.'),
    item('Rozpoznavani','Výklad: normální aproximace a převod na podíl',['Vstup','Hodnota'],[['Počet pokusů',200],['Pravděpodobnost správné odpovědi',.6],['Hranice počtu správných odpovědí',135]],'Autorský model rozpoznávací úlohy s nezávislými pokusy. Hotový výpočet je na listu Aproximace.'),
    item('Losovani','Nepovinné rozšíření: variace bez opakování',['Vstup','Hodnota'],[['Počet studentů',100],['Počet cen',3]],'Autorský příklad losování; při různých cenách záleží na pořadí, při stejných nikoli.'),
    item('U01_emoce','Cvičení 1',['Emoce','Počet fotografií'],[['Radost',24],['Smutek',18],['Strach',12],['Překvapení',6]],'Autorská modelová sada 60 fotografií. Četnosti, nikoli odpovědi lidí.'),
    item('U03_tabulka','Cvičení 3',['Sport','Dobrý spánek','Špatný spánek'],[['Sportuje',54,26],['Nesportuje',27,43]],'Autorský modelový soubor 150 studentů. Četnosti kombinací, nikoli jednotliví lidé.'),
    item('U04_vstupy','Cvičení 4',['Vstup','Hodnota'],[['Počet možností u otázky',4],['Počet tipovaných otázek',2],['Počet kartiček v sadě',10],['Počet cílových slov v sadě',4]]),
    item('U06_screening','Cvičení 6',['Vstup','Hodnota'],[['Počet osob',1000],['Senzitivita',.8],['Specificita',.9],['Prevalence v první skupině',.05],['Prevalence ve druhé skupině',.2]],'Modelové hodnoty. Nejde o vlastnosti skutečného dotazníku. Při obou prevalencích předpokládáme stejnou senzitivitu a specificitu.'),
    item('U07_taxi','Cvičení 7',['Vstup','Hodnota'],[['Podíl zelených taxíků',.85],['Podíl modrých taxíků',.15],['Pravděpodobnost správného určení barvy',.8]],'Čísla podle Howella (2013, s. 122–123), který uvádí úlohu Tverského a Kahnemana; znění zadání je upraveno. Předpokládáme stejnou pravděpodobnost účasti na nehodě pro každý taxík.'),
    item('U08_rozdeleni','Cvičení 8',['Počet vybavených slov','Pravděpodobnost v modelu','Četnost ve výběru 20 lidí'],[[0,.1,3],[1,.4,7],[2,.35,8],[3,.15,2]],'Autorský model a autorské ilustrační četnosti. Řádek je hodnota proměnné, nikoli účastník.'),
    item('U09_test','Cvičení 9',['Vstup','Hodnota'],[['Počet otázek',4],['Pravděpodobnost správného tipu',.5],['Počet správných odpovědí v části a) a b)',3]]),
    item('U10_test','Cvičení 10',['Vstup','Hodnota'],[['Počet otázek',15],['Počet možností u otázky',5],['Hodnota pro právě a nejvýše',3],['Hranice pro alespoň',7]]),
    item('U11_aproximace','Cvičení 11',['Vstup','Hodnota'],[['Počet otázek',100],['Pravděpodobnost správného tipu',.5],['Hranice počtu správných odpovědí',65]],'Upraveno podle starší autorovy úlohy k normálnímu rozdělení.'),
  ],
  6: [
    item('Parkovani','Výklad: průběžný příklad; studie a výukový model',['Vstup','Hodnota'],[['Studie: počet řidičů v každé skupině',100],['Studie: průměrná doba bez čekajícího auta (s)',32.15],['Studie: průměrná doba s čekajícím autem (s)',39.03],['Studie: směrodatná odchylka v každé skupině (s)',14.6],['Výukový model: populační průměr (s)',35],['Výukový model: populační směrodatná odchylka (s)',15],['Výukový model: směrodatná chyba rozdílu průměrů (s)',2.1213]],'Souhrny studie uvádí Howell (2013, s. 86) podle Rubacka a Juienga (1997); jednotlivé doby řidičů nejsou známy. Průměr 35 a směrodatnou odchylku 15 zvolil pro simulaci Howell (s. 87). Tvar populace zešikmený doprava a shodné rozdělení obou skupin jsou autorské předpoklady výukového modelu.'),
    item('Tipovani','Výklad: výběrové rozdělení podílu a binomický test',['Vstup','Hodnota'],[['Počet otázek',20],['Počet možností u otázky',4],['Pravděpodobnost správného tipu',.25],['Počet správných odpovědí studenta',10],['Počet otázek delšího testu',80]],'Model zcela náhodného a nezávislého tipování z kapitoly 5. Hotový test je na listu Binom_test.'),
    item('Devet_vyberu','Výklad: všech devět výběrů dvou dob',['Výběr','První doba (s)','Druhá doba (s)'],[[1,20,20],[2,20,35],[3,20,50],[4,35,20],[5,35,35],[6,35,50],[7,50,20],[8,50,35],[9,50,50]],'Autorská modelová populace tří stejně pravděpodobných dob 20, 35 a 50 s; výběr dvou dob s vracením. Řádek je možný výběr, nikoli pozorovaný řidič. Průměry a jejich rozdělení dopočítejte sami.'),
    item('Pozornost','Výklad: z-test průměru',['Vstup','Hodnota'],[['Průměr podle norem (body)',50],['Směrodatná odchylka podle norem (body)',10],['Velikost výběru',25],['Výběrový průměr (body)',46],['Hladina významnosti',.05]],'Autorský ilustrační model skóru pozornosti z kapitoly 4; nejde o normy skutečného testu ani o skutečný výzkum. Hotový test je na listu Z_test.'),
    vector('U02_body','Cvičení 2','Výsledek úlohy (body)',[1,2,6],'Autorská modelová populace tří stejně pravděpodobných výsledků. Řádek je možná hodnota, nikoli účastník.'),
    item('U03_podil','Cvičení 3',['Vstup','Hodnota'],[['Podíl v populaci',.4],['Velikost menšího výběru',25],['Velikost většího výběru',100],['Hranice výběrového podílu',.52]]),
    item('U04_vybery','Cvičení 4: dva výběry z téže populace',['Výběr A (s)','Výběr B (s)'],[22,25,28,30,31,33,36,40,43].map((v,i)=>[v,[20,26,29,33,35,38,41,47,55][i]]),'Autorské ilustrační doby řešení. Sloupce jsou dva různé výběry devíti studentů, nikoli spárovaná měření týchž lidí.'),
    item('U04_model','Cvičení 4: modelová populace',['Vstup','Hodnota'],[['Populační průměr (s)',34],['Populační směrodatná odchylka (s)',9]]),
    item('U05_IQ','Cvičení 5',['Vstup','Hodnota'],[['Populační průměr',100],['Populační směrodatná odchylka',15],['Velikost výběru',9],['Hranice',105],['Druhá velikost výběru',36]],'Upraveno podle starší úlohy kurzu k výběrovému rozdělení průměru.'),
    item('U08_pokus','Cvičení 8',['Vstup','Hodnota'],[['Počet pokusů',8],['Hraniční pravděpodobnost správné odpovědi',.5],['Pozorovaný počet správných odpovědí',7],['Počet správných odpovědí v části e)',6],['Hladina významnosti',.05]],'Čísla podle Howella (2013, s. 129–130); znění zadání je upraveno.'),
    item('U09_pamet','Cvičení 9',['Vstup','Hodnota'],[['Hodnota podle nulové hypotézy (body)',100],['Populační směrodatná odchylka (body)',15],['Velikost výběru',36],['Výběrový průměr (body)',104.5],['Hladina významnosti',.05]]),
    item('U10_sila','Cvičení 10: zadaná statistická síla',['Velikost výběru','Síla při skutečném rozdílu 2 body','Síla při skutečném rozdílu 5 bodů'],[[25,.17,.71],[100,.52,1]],'Zaokrouhlené hodnoty z normálního modelu: oboustranný test, hladina 0,05, směrodatná odchylka 10 bodů. Nejde o jednotlivá pozorování.'),
    item('U11_vysledky','Cvičení 11: výsledky k interpretaci',['Situace','Test','P-hodnota','Pozorovaný rozdíl: trénink minus kontrola (body)'],[[1,'oboustranný',.003,4],[2,'oboustranný',.21,3],[3,'oboustranný',.01,-5],[4,'jednostranný, alternativa „trénink více“',.98,-5],[5,'oboustranný',.049,2],[6,'oboustranný',.051,2]],'Autorské modelové výsledky šesti smyšlených studií; hladina významnosti 0,05. V situaci 1 jde o padesátibodovou škálu, v situaci 2 je ve skupině 12 lidí.'),
    item('U12_studie','Cvičení 12',['Vstup','Hodnota'],[['Populační směrodatná odchylka (body)',10],['Hodnota podle nulové hypotézy (body)',50],['Výběrový průměr v obou studiích (body)',51],['Velikost výběru první studie',25],['Velikost výběru druhé studie',2500],['Počet testů v části c)',20],['Hladina významnosti',.05]]),
    item('U13_sila','Nepovinné cvičení 13',['Vstup','Hodnota'],[['Hraniční hodnota podle nulové hypotézy (body)',50],['Populační směrodatná odchylka (body)',10],['Velikost výběru',25],['Hladina významnosti',.05],['První uvažovaný populační průměr (body)',45],['Druhý uvažovaný populační průměr (body)',47]],'V části c) zvětšete výběr na 100 studentů.'),
    item('U14_screening','Nepovinné cvičení 14',['Vstup','Hodnota'],[['Počet výzkumů',1000],['Podíl výzkumů se skutečným rozdílem',.2],['Statistická síla',.6],['Hladina významnosti',.05],['Síla v části c)',.9]],'Smyšlené hodnoty. Podíl výzkumů se skutečným rozdílem v praxi neznáme.'),
    item('U15_vyroky','Nepovinné cvičení 15',['Vstup','Hodnota'],[['Průměr podle norem (body)',50],['Směrodatná odchylka podle norem (body)',10],['Velikost výběru',64],['Výběrový průměr absolventů kurzu (body)',52.6],['Hladina významnosti',.05]],'Autorský ilustrační model skóru pozornosti; nejde o skutečný výzkum. Výroky k posouzení jsou v zadání úlohy v kapitole. V části c) počítejte sílu na listu Sila.'),
    item('U16_rozdeleni_p','Nepovinné cvičení 16',['Vstup','Hodnota'],[['Hodnota podle nulové hypotézy (body)',50],['Populační směrodatná odchylka (body)',10],['Velikost výběru',100],['První uvažovaný skutečný rozdíl (body)',2],['Druhý uvažovaný skutečný rozdíl (body)',5],['Pozorovaná p-hodnota v části c)',.045],['Hladina významnosti',.05],['Přísnější hladina v části d)',.01]],'Model školy z cvičení 10; smyšlené hodnoty. Pravděpodobnosti počítejte na listu Sila.'),
  ],
  7: [
    item('Pozornost','Výklad: interval spolehlivosti a jednovýběrový t-test',['Vstup','Hodnota'],[['Hodnota normy (body)',50],['Směrodatná odchylka podle norem: modelový předpoklad σ (body)',10],['Velikost výběru',25],['Výběrový průměr (body)',46],['Výběrová směrodatná odchylka s (body)',11],['Hladina spolehlivosti',.95],['Hladina významnosti',.05]],'Autorský ilustrační model skóru pozornosti z kapitol 4 a 6; nejde o normy skutečného testu ani o skutečný výzkum. σ = 10 je modelový předpoklad, s = 11 údaj z výběru. Hotové výpočty jsou na listech Interval_z, Interval_t a T_test.'),
    item('PDI','Výklad: t-test a interval pro index psychomotorického vývoje',['Vstup','Hodnota'],[['Populační průměr podle norem',100],['Počet dětí',56],['Výběrový průměr',104.125],['Výběrová směrodatná odchylka',12.584]],'Souhrny uvádí Howell (2013, s. 186–188) podle studie Nurcomba et al. (1984); jednotlivé hodnoty dětí sešit neobsahuje.'),
    item('Studie_ekv','Výklad: devět studií online verze testu a test ekvivalence',['Studie','Výběrový průměr (body)','Výběrová směrodatná odchylka (body)','Velikost výběru'],[['A',46,10,25],['B',48.5,10,400],['C',50.4,10,400],['D',44,10,100],['E',47,10,100],['F',50,10,16],['G',51.5,10,400],['H',56,10,100],['I',53,10,100]],'Smyšlené studie. Norma 50 bodů, hranice ekvivalence 47 a 53 bodů stanovené předem. Řádek je jedna studie, nikoli účastník. Hotový výpočet pro jednu studii je na listu Ekvivalence.'),
    item('U01_IQ','Cvičení 1',['Vstup','Hodnota'],[['Populační směrodatná odchylka podle norem',15],['Velikost výběru',36],['Výběrový průměr',104.5]],'Čísla jako v úloze 9 kapitoly 6.'),
    item('U03_sirka','Cvičení 3',['Vstup','Hodnota'],[['Směrodatná odchylka (body)',10],['Velikost výběru ve výchozím plánu',25],['Druhá velikost výběru',100]]),
    vector('U05_slova','Cvičení 5','Počet vybavených slov z 20',[12,15,9,14,11,13,16,10,12,14],'Autorské ilustrační údaje; řádek je jeden dobrovolník.'),
    item('U06_pohoda','Cvičení 6',['Vstup','Hodnota'],[['Populační průměr podle norem (body)',30],['Velikost výběru',16],['Výběrový průměr (body)',32.4],['Výběrová směrodatná odchylka (body)',4.8]]),
    vector('U07_uzkost','Cvičení 7','Skór zkouškové úzkosti (body)',[18,22,25,19,24,21,27,17,23,20,26,22,19,28,21,24,18,25,23,22],'Autorské ilustrační údaje; řádek je jeden student. Norma pro studenty je 20 bodů.'),
    item('U08_intervaly','Cvičení 8: intervaly k posouzení',['Studie','Interval','Dolní mez (ms)','Horní mez (ms)'],[['a','95%',480,495],['b','95%',490,515],['c','95%',500,520],['d','95%',505,540],['e','90%',492,498]],'Autorské modelové výsledky pěti smyšlených studií; testovaná hodnota 500 ms. Řádek je studie.'),
    item('U09_deprese','Cvičení 9',['Vstup','Hodnota'],[['Průměr podle norem (body)',15],['Směrodatná odchylka podle norem (body)',6],['Hranice pro pozvání: více než (body)',25],['Nejvyšší přípustná změna podílu pozvaných (procentní body)',2]],'Smyšlený screeningový dotazník; normální model.'),
    item('U10_spokojenost','Cvičení 10 a 13',['Vstup','Hodnota'],[['Průměr podle norem (body)',25],['Hranice ekvivalence Δ (body)',2],['Výběrový průměr (body)',25.6],['Výběrová směrodatná odchylka (body)',6],['Velikost výběru',150]],'Pořadí vstupů odpovídá buňkám B2:B6 listu Ekvivalence, který na změny zde nereaguje. Ke kontrole výpočtu přepište hodnoty tam; v části d) změňte na listu Ekvivalence B6 na 30.'),
    item('U11_studie','Cvičení 11: intervaly pěti studií',['Studie','95% interval: dolní mez (ms)','95% interval: horní mez (ms)','90% interval: dolní mez (ms)','90% interval: horní mez (ms)'],[['P',473.6,511.4,476.6,508.4],['Q',503,512,503.7,511.3],['R',488,506,489.4,504.6],['S',525,560,527.8,557.2],['T',505,535,507.4,532.6]],'Autorské modelové výsledky; norma 500 ms, hranice ekvivalence 480 a 520 ms. Řádek je studie.'),
    item('U14_noninferiorita','Nepovinné cvičení 14',['Vstup','Hodnota'],[['Referenční průměr po osmitýdenním tréninku (body)',55],['Mez noninferiority Δ (body)',3],['Výběrový průměr po kratším tréninku (body)',53.2],['Výběrová směrodatná odchylka (body)',10],['Velikost výběru',200]],'Smyšlená studie. Referenční hodnota 55 je pevná hodnota z dřívějších studií. Vyšší skór znamená lepší pozornost.'),
  ],
  8: [
    item('Spanek_par','Výklad: párová data, neúplná dvojice a párový t-test',['Student (ID)','Skór po běžném spánku (body)','Skór po krátkém spánku (body)'],[[1,58,53],[2,44,42],[3,51,45],[4,39,38],[5,62,55],[6,47,44],[7,55,51],[8,42,43],[9,53,null],[10,49,44],[11,60,58],[12,45,39],[13,52,50]],'Autorský ilustrační model skóru pozornosti; řádek je jeden student a obě hodnoty téhož studenta jsou ve stejném řádku. Student 9 se druhého měření nezúčastnil (prázdná buňka). Neúplnou dvojici vyřazujte celou; nemažte prázdnou buňku samostatně. Hotový výpočet je na listu Parovy_test.'),
    item('Spanek_skupiny','Výklad: dvě nezávislé skupiny, klasický a Welchův t-test',['Skupina po běžném spánku (body)','Skupina po krátkém spánku (body)'],[[67,52],[55,55],[54,23],[46,59],[43,36],[41,51],[57,24],[41,56],[54,28],[44,34],[40,56],[47,30],[41,null],[51,null],[45,null],[47,null],[62,null],[44,null],[49,null],[54,null],[69,null],[36,null],[56,null],[49,null],[51,null],[53,null],[58,null],[53,null],[52,null],[41,null]],'Autorský ilustrační model; každá hodnota je jiný student. Hodnoty ve stejném řádku k sobě nepatří, skupiny jsou nezávislé (30 a 12 studentů). Hotový výpočet je na listu Welch.'),
    item('Parkovani','Výklad: klasický t-test, interval a Cohenovo d',['Vstup','Řidiči s čekajícím autem','Řidiči bez čekajícího auta'],[['Průměr doby odjezdu (s)',39.03,32.15],['Výběrová směrodatná odchylka (s)',14.6,14.6],['Počet řidičů',100,100]],'Souhrny podle Howella (2013, s. 86) ze studie Rubacka a Juienga (1997); jednotlivé hodnoty sešit neobsahuje. Hotový výpočet je na listu Klasicky_test.'),
    item('Anorexie','Párová analýza skupiny s terapií; porovnání s kontrolou není součástí výpočtu.',['Vstup','Hodnota'],[['Počet dívek',17],['Průměrná hmotnost před terapií (kg)',37.752],['Průměrná hmotnost po terapii (kg)',41.047],['Průměrná změna po − před (kg)',3.295],['Směrodatná odchylka změn (kg)',3.247],['Směrodatná odchylka hmotnosti před terapií (kg)',2.276]],'Skutečná data: Everitt podle Howella (2013, tab. 7.3, s. 198–199). Howell uvádí libry; souhrny byly spočítány z hodnot převedených na kilogramy (1 lb = 0,45359237 kg) a zaokrouhleny na tři desetinná místa. Jednotlivé hodnoty sešit neobsahuje.'),
    item('Vedle_sebe','Výklad: intervaly dvou skupin a interval rozdílu',['Vstup','Krátký spánek','Běžný spánek'],[['Průměr (body)',46,52],['Výběrová směrodatná odchylka (body)',10,10],['Počet studentů',25,25]],'Autorský ilustrační model dvou nezávislých skupin. Interval rozdílu lze spočítat na listu Klasicky_test po přepsání vstupů.'),
    item('Trenink','Výklad: změna ve dvou skupinách',['Student (ID)','Skupina','Skór před (body)','Skór po (body)'],[[1,'trénink',46,58],[2,'trénink',52,49],[3,'trénink',41,49],[4,'trénink',55,51],[5,'trénink',48,62],[6,'trénink',44,49],[7,'trénink',50,59],[8,'trénink',57,55],[9,'trénink',43,46],[10,'trénink',49,59],[11,'trénink',53,47],[12,'trénink',47,54],[13,'trénink',45,49],[14,'trénink',51,64],[15,'trénink',58,58],[16,'trénink',42,36],[17,'kontrola',47,53],[18,'kontrola',50,43],[19,'kontrola',44,53],[20,'kontrola',53,50],[21,'kontrola',49,59],[22,'kontrola',41,42],[23,'kontrola',55,49],[24,'kontrola',46,51],[25,'kontrola',52,54],[26,'kontrola',48,59],[27,'kontrola',43,39],[28,'kontrola',56,59],[29,'kontrola',45,44],[30,'kontrola',51,59],[31,'kontrola',50,50],[32,'kontrola',47,45]],'Autorský ilustrační model; řádek je jeden student, studenti byli do skupin náhodně přiřazeni. Kontrolní skupina je aktivní: stejně dlouho cvičila bez tréninku pozornosti. Hotový výpočet je na listu Zmeny.'),
    item('Ekv_studie','Výklad: ekvivalence online a papírové verze testu',['Studie','Průměr online (body)','Průměr papír (body)','Výběrová směrodatná odchylka v obou skupinách (body)','Počet studentů v každé skupině'],[['velká',49.2,50.1,10,200],['malá',49.2,50.1,10,30]],'Smyšlené studie s náhodným přiřazením k verzím. Hranice ekvivalence pro rozdíl online − papír jsou −3 a 3 body, stanovené předem. Řádek je studie. Hotový výpočet je na listu Ekvivalence_skupin.'),
    item('U02_relaxace','Cvičení 2',['Vstup','Hodnota'],[['Počet studentů',20],['Průměrný pokles skóru úzkosti před − po (body)',2.5],['Směrodatná odchylka poklesů (body)',4]]),
    item('U03_stroop','Cvičení 3',['Student (ID)','Kongruentní verze (ms)','Nekongruentní verze (ms)'],[[1,612,689],[2,685,742],[3,590,671],[4,731,790],[5,648,702],[6,577,660],[7,702,null],[8,659,731],[9,null,698],[10,624,701],[11,690,768],[12,605,672],[13,668,735],[14,641,699],[15,720,805]],'Autorské ilustrační údaje; průměrná reakční doba studenta v milisekundách. Řádek je jeden student; prázdná buňka znamená chybějící měření.'),
    item('U05_hrozba','Cvičení 5, 13 a 14',['Vstup','Kontrolní skupina','Skupina s hrozbou stereotypu'],[['Průměrný počet vyřešených úloh',9.64,6.58],['Výběrová směrodatná odchylka',3.17,3.03],['Počet studentů',11,12]],'Souhrny podle Howella (2013, s. 215–217), který zkonstruoval data podle studie Aronsona et al. (1998); nejde o původní data studie.'),
    item('U06_hudba','Cvičení 6',['Hudba v pozadí: doba řešení (s)','Ticho: doba řešení (s)'],[[78,52],[41,48],[95,61],[62,44],[54,57],[88,50],[47,46],[71,55],[39,49],[66,63],[null,51],[null,45],[null,58],[null,53],[null,47],[null,60],[null,50],[null,54],[null,42],[null,56],[null,49],[null,52],[null,59],[null,48],[null,51]],'Autorské ilustrační údaje; každá hodnota je jiný student, hodnoty ve stejném řádku k sobě nepatří (10 a 25 studentů).'),
    item('U07_standardizace','Cvičení 7 a 14',['Vstup','Hodnota'],[['Počet lidí',25],['Směrodatná odchylka skóru před kurzem (body)',6],['Směrodatná odchylka skóru po kurzu (body)',6],['Průměrná změna po − před (body)',3],['Směrodatná odchylka změn (body)',3]]),
    item('U09_zmeny','Cvičení 9',['Vstup','Paměťová skupina','Kontrolní skupina'],[['Počet seniorů',20,20],['Průměrná změna po − před (body)',3.1,1.2],['Směrodatná odchylka změn (body)',5,5.2]]),
    item('U10_verze','Cvičení 10',['Vstup','Hodnota'],[['Hranice ekvivalence Δ (body)',2],['Průměr tabletové verze (body)',30.6],['Směrodatná odchylka, tablet (body)',8],['Počet lidí, tablet',250],['Průměr papírové verze (body)',30],['Směrodatná odchylka, papír (body)',8],['Počet lidí, papír',250]],'Pořadí vstupů odpovídá buňkám B2:B8 listu Ekvivalence_skupin, který na změny zde nereaguje. Přepište hodnoty tam; v části c) změňte na listu Ekvivalence_skupin B5 a B8 na 40.'),
  ],
  9: [
    item('Stres','Výklad: dva podíly a test nezávislosti; tabulka 9.1',['Pohlaví','Zvýšený stres','Nízký stres'],[['ženy',40,60],['muži',30,70]],'Autorský soubor 200 studentů z kapitoly 5, nyní chápaný jako náhodný výběr. Řádek tabulky četností není jeden student.'),
    item('Test_20','Výklad: interval pro podíl a skórový test',['Vstup','Hodnota'],[['Počet správných odpovědí',10],['Počet otázek',20],['Pravděpodobnost správné odpovědi při hádání',.25],['Kontrast: počet osob se závratí',0],['Kontrast: počet osob',15]],'Autorský modelový příklad; test s 20 otázkami navazuje na binomický test v kapitole 6.'),
    item('Pozice','Výklad: test dobré shody',['Pozice vzorku','Počet lidí, kteří vzorek zvolili'],[['1. zleva',12],['2. zleva',16],['3. zleva',21],['4. zleva (vpravo)',31]],'Autorský modelový pokus: 80 lidí, každý jednou volí jeden ze čtyř stejných vzorků čaje. Četnosti, nikoli jednotlivé osoby.'),
    item('Zvladani','Výklad: test nezávislosti, řádkové podíly a rezidua',['Věková skupina','Řešení problému','Vyhýbání','Sociální opora'],[['mladí (18–30)',25,18,12],['dospělí (31–60)',30,22,28],['senioři (60+)',10,20,25]],'Autorský ilustrační příklad, 190 dospělých; každý uvedl jednu nejčastější strategii.'),
    item('Pilot','Výklad: Fisherův exaktní test',['Skupina','Zlepšení','Bez zlepšení'],[['intervence',8,2],['kontrola',3,7]],'Autorská malá pilotní studie; dvě očekávané četnosti jsou menší než 5.'),
    item('Daniels','Výklad: míry velikosti souvislosti',['Typ fotografií','Téma sebeobjektivizace přítomno','Téma nepřítomno'],[['sexualizované',56,84],['sportovní výkon',20,97]],'Skutečné údaje Danielsové podle Field et al. (2025, s. 638), tab. 16.3. Původní studie nebyla čtena.'),
    item('Aspirin','Výklad: vzácný jev, poměr rizik a poměr šancí',['Skupina','Infarkt','Bez infarktu'],[['placebo',189,10845],['aspirin',104,10933]],'Skutečné údaje rozsáhlé studie o aspirinu podle Howella (2013, s. 161), tab. 6.11.'),
    item('Pomoc','Výklad: McNemarův test',['Podzim: vyhledalo pomoc','Jaro: ano','Jaro: ne'],[['ano',38,4],['ne',12,18]],'Smyšlené údaje podle Howella (2013, s. 155), tab. 6.7. Tabulka párových dat: každé ze 72 dětí je v ní jednou jako dvojice měření.'),
    item('Spanek_rozdily','Výklad: znaménkový test',['Student','Po běžném spánku','Po krátkém spánku','Rozdíl: běžný − krátký'],[[1,58,53,5],[2,44,42,2],[3,51,45,6],[4,39,38,1],[5,62,55,7],[6,47,44,3],[7,55,51,4],[8,42,43,-1],[10,49,44,5],[11,60,58,2],[12,45,39,6],[13,52,50,2]],'Autorské skóry pozornosti z kapitoly 8 (bodů): dvanáct úplných dvojic. Student 9 druhé měření nemá, proto v listu není.'),
    item('U02_podil','Cvičení 2',['Vstup','Hodnota'],[['Menší průzkum: počet studentů, kteří se před zkouškou nevyspí',18],['Menší průzkum: počet studentů',60],['Větší průzkum: počet studentů, kteří se před zkouškou nevyspí',72],['Větší průzkum: počet studentů',240]]),
    item('U04_prozac','Cvičení 4',['Skupina','Váha udržena','Váha neudržena'],[['antidepresivum',13,36],['placebo',14,30]],'Skutečné údaje studie Walshe a kolegů podle Howella (2013, s. 146), tab. 6.5. Původní studie nebyla čtena.'),
    item('U05_knp','Cvičení 5',['Tah','Počet dětí'],[['kámen',30],['papír',21],['nůžky',24]],'Smyšlený příklad podle Howella (2013, s. 143), tab. 6.3. Každé dítě přispívá jedním tahem.'),
    item('U06_poradna','Cvičení 6',['Důvod návštěvy','Letos: počet klientů','Podíl podle dlouhodobé evidence'],[['studijní problémy',52,.4],['vztahy',50,.3],['úzkost',31,.2],['jiné obtíže',17,.1]]),
    item('U07_uceni','Cvičení 7 a 14',['Ročník','Opakované čtení','Procvičování úloh','Vysvětlování druhým'],[['1. ročník',28,14,18],['2. ročník',22,25,13],['3. ročník',12,30,18]],'Autorské údaje; 60 studentů z každého ročníku, každý jedna strategie.'),
    item('U10_add','Cvičení 10 a 15',['Skupina','Vyrovnávací angličtina','Bez vyrovnávací angličtiny'],[['projevy poruchy pozornosti',19,74],['bez projevů',22,187]],'Údaje Howella a Huessyho podle Howella (2013, s. 169), cvičení 6.8.'),
    item('U11_nazor','Cvičení 11',['Před kurzem: statistika užitečná','Po kurzu: ano','Po kurzu: ne'],[['ano',25,3],['ne',11,21]],'Autorské údaje, 60 úplných dvojic. Další 4 studenti vyplnili jen první dotazník a v tabulce nejsou.'),
    item('U13_uzkost','Cvičení 13',['Klient','Úzkost před programem','Úzkost po programu'],[[1,4,3],[2,5,3],[3,3,3],[4,4,2],[5,2,3],[6,5,4],[7,4,4],[8,3,2],[9,4,3],[10,5,2],[11,3,4],[12,4,3],[13,2,2],[14,5,3],[15,3,2]],'Autorské údaje; hodnocení úzkosti na škále od 1 (žádná) do 5 (velmi silná).')
  ]
};

export const existing = {
  1: [],
  2: [['Data','A2:E37','36 osob; výklad a cvičení 10'],['Cetnosti','A4:H8','Hotové výpočty a graf odpočatosti'],['Histogram','A4:E10','Hotové intervalové četnosti a histogram']],
  3: [['Data','A2:E37','Spánek a paměť; cvičení 12'],['Priklad','A1:J21','Hotové výpočty pro pět časů'],['Souhrn','A1:D16','Hotový souhrn spánku a paměti'],['Rozsireni','A1:J14','Hotové nepovinné výpočty'],['Kontrola_prikladu','A1:H42','Kontrolní výpočty; vstupy na Kvantily, Orezani, Boxplot']],
  4: [['Model','A1:D25','Hotové převody modelu N(50, 10)'],['QQ','A1:N44','Hotový Q–Q graf, nepovinný P–P graf a mezivýpočty']],
  5: [['Bayes','A1:B20','Hotové přirozené četnosti, úplná pravděpodobnost a Bayesova věta'],['Binom','A1:D19','Hotové binomické rozdělení pro pět otázek'],['Binom_20','A1:E22','Hotové výpočty právě, nejvýše a alespoň pro dvacet otázek'],['Aproximace','A1:B16','Hotová normální aproximace, přesná hodnota a převod na podíl']],
  6: [['Chyba','A1:B13','Hotový výpočet pravděpodobnosti výběrového průměru'],['Test_rozdilu','A1:B11','Hotový test rozdílu dvou průměrů ve výukovém modelu'],['Binom_test','A1:E22','Hotový binomický test a pravděpodobnosti alespoň k úspěchů'],['Z_test','A1:B16','Hotový z-test průměru při známé směrodatné odchylce'],['Sila','A1:B8','Hotový výpočet statistické síly; nepovinné rozšíření']],
  7: [['Interval_z','A1:B11','Hotový interval spolehlivosti při známé σ'],['Interval_t','A1:B12','Hotový interval spolehlivosti s t-kvantilem'],['T_test','A1:B14','Hotový jednovýběrový t-test'],['Ekvivalence','A1:B26','Hotový test rozdílu a test ekvivalence pro jednu studii; B22:B26 nepovinně']],
  9: [['Interval_podilu','A1:G402','Hotový Waldův a Wilsonův interval, skórový test, přesný binomický test a test chí-kvadrát jednoho podílu; F:G pravděpodobnosti počtů'],['Dva_podily','A1:B24','Hotové Wilsonovy a Newcombův interval a test se společným podílem'],['Dobra_shoda','A1:E13','Hotový test dobré shody'],['Tabulka','A1:E65','Hotový test nezávislosti, řádkové podíly, rezidua; A36:D50 nepovinně Holmova korekce; A52:D65 sloupcové podíly, rozdíly f − e a jejich čtverce'],['Mira_souvislosti','A1:B25','Hotové míry souvislosti; B20:B25 nepovinně intervaly pro poměry'],['McNemar','A1:B12','Hotový McNemarův test přesně i přibližně'],['Znamenkovy','A1:F21','Hotový znaménkový test pro až 20 dvojic; cvičení 13'],['Znamenkovy','A1:F21','Hotový znaménkový test pro až 20 dvojic; cvičení 13'],['Fisher','A1:E22','Nepovinně: Fisherův exaktní test přes HYPGEOM.DIST']],
  10: [['Kovariance','A1:L12','Hotová kovariance a Pearsonovo r ručně (až 10 lidí); cvičení 3 a 4'],['Pearson','A1:B17','Hotový test nulové korelace a Fisherův interval; cvičení 9 a 10'],['Spearman','A1:H41','Hotová průměrná pořadí a Spearmanův koeficient (až 40 lidí); cvičení 6 a 16'],['Kendall','A1:N16','Hotový výpis 15 dvojic, τa a τb (až 6 lidí); cvičení 7 a 8'],['Prevzorkovani_data','A1:E31','Vstupy pro permutace a bootstrap (30 lidí); cvičení 12 a 13'],['Permutace','A1:C2011','Hotový permutační test (1 999 přeskupení); pomocné listy Perm_indexy, Perm_Y, Perm_poradi_Y'],['Bootstrap','A1:I2011','Hotové percentilové intervaly (1 999 výběrů) a pevné výsledky 9 999 opakování; pomocné listy Boot_*'],['Perm_presna','A1:T730','Hotový přesný permutační test pro 6 lidí (720 přiřazení)'],['Parova_korelace','A1:D13','Hotová korelace párových měření z kapitoly 8 a rozptyl rozdílů'],['Rpb','A1:B10','Hotová bodově biseriální korelace a t-test; B7:B10 nepovinně převod na d'],['BCa','A1:I31','Nepovinně: interval BCa pro τb; cvičení 17'],['Dve_korelace','A1:B11','Nepovinně: porovnání dvou nezávislých korelací; cvičení 18']],
  8: [['Parovy_test','A1:I14','Hotový párový t-test s výběrem úplných dvojic'],['Klasicky_test','A1:B20','Hotový klasický t-test, interval a Cohenovo d ze souhrnů'],['Welch','A1:B20','Hotový Welchův t-test a interval; B19:B20 pro srovnání'],['Zmeny','A1:G33','Hotové změny jednotlivců a test rozdílu změn'],['Ekvivalence_skupin','A1:B27','Hotový test rozdílu a test ekvivalence dvou skupin; B23:B27 nepovinně']]
};

export async function addStudentInputs(wb,chapter,out) {
  if(chapter===1){
    const readSim=async name=>(await fs.readFile(`tmp/chapter-01-build/${name}.csv`,'utf8')).trim().split(/\r?\n/).slice(1).map(line=>line.split(','));
    inputs[1]=inputs[1].filter(s=>!['Podpora_ucitele','Jednickari'].includes(s.name));
    inputs[1].push(
      item('Podpora_ucitele','Nepovinné rozšíření: společná příčina',['Podpora vyučujícího','Studijní motivace (body)','Školní úspěšnost (body)'],(await readSim('support')).map(r=>[r[0],+r[1],+r[2]]),'Vlastní simulace, 300 studentů, bez chybění. Podpora: nízká, střední, vysoká. Vyšší body = více motivace či úspěšnosti. Nejde o skutečné testy ani známky.'),
      item('Jednickari','Nepovinné rozšíření: společný následek',['Inteligence (ilustrační skór)','Studijní motivace (body)','Skupina'],(await readSim('selection')).map(r=>[+r[0],+r[1],r[2]]),'Vlastní simulace, 600 studentů, bez chybění; inspirace: Griffith et al. (2020), obr. 1, doi:10.1038/s41467-020-19478-2. Skór inteligence podobný IQ, motivace v bodech. Jedničkáři = výborný výsledek ovlivněný oběma vlastnostmi a dalšími vlivy.'));
  }
  const specs=[...inputs[chapter]];
  if(chapter===4){
    const q=(await fs.readFile('data/kapitola_04.csv','utf8')).trim().split(/\r?\n/).slice(1).map(l=>+l.split(',')[1]);
    specs.push(vector('QQ_data','Výklad Q–Q; cvičení 9','Skór (body)',q,'Seřazené autorské skóry. Zkopírujte je na nový list a sestavte vlastní graf. Hotový graf na listu QQ na změny zde nereaguje; chcete-li v úloze 9 sledovat změnu na něm, přepište 65 na 90 na listu QQ v buňce B13 a poté obnovte 65.'));
    const sim=JSON.parse(await fs.readFile('tmp/sesity-simulace.json','utf8'));
    for(const [key,values] of Object.entries(sim))specs.push(vector(`Sim_${key}`,'Obrázky histogramů a Q–Q grafů; šikmost a exces','Simulovaný skór (body)',values,'Simulovaná data z obrázků kapitoly, 200 hodnot. Nejde o skutečný test ani o nezadaná individuální data cvičení 10.'));
  }
  await populateStudentInputs(wb,chapter,out,specs);
}

export async function populateStudentInputs(wb,chapter,out,specs) {
  const overview=wb.worksheets.getItem('Prehled');
  const catalog=[];
  for(const spec of specs){
    const sh=wb.worksheets.add(spec.name),end=String.fromCharCode(64+spec.headers.length),last=spec.rows.length+1;
    sh.showGridLines=true;
    sh.getRange(`A1:${end}${last}`).format={font:{name:'Arial',size:11,color:'#223744'},columnWidth:22,rowHeight:25,verticalAlignment:'center'};
    sh.getRange(`A1:${end}1`).values=[spec.headers];
    sh.getRange(`A1:${end}1`).format={fill:'#234F62',font:{bold:true,color:'#FFFFFF'},wrapText:true,rowHeight:46};
    sh.getRange(`A2:${end}${last}`).values=spec.rows;
    sh.getRange(`A2:${end}${last}`).format.fill='#FFF1CB';
    for(let j=0;j<spec.headers.length;j++){
      const c=String.fromCharCode(65+j);
      const width=Math.min(48,Math.max(22,...spec.rows.map(r=>typeof r[j]==='string'?r[j].length+2:0)));
      sh.getRange(`${c}1:${c}${last}`).format.columnWidth=width;
      sh.getRange(`${c}2:${c}${last}`).format.wrapText=true;
    }
    sh.getRange(`A2:${end}${last}`).setNumberFormat('General');
    if(spec.name.startsWith('Sim_'))sh.getRange(`A2:A${last}`).setNumberFormat('0.000000');
    if(spec.name==='Promenne'){
      sh.getRange('A1:A6').format.columnWidth=18;sh.getRange('B1:C6').format.columnWidth=48;sh.getRange('D1:D6').format.columnWidth=22;
      sh.getRange('A2:D6').format.wrapText=true;sh.getRange('A2:D6').format.rowHeight=40;
    }
    if(spec.name==='U08_podklady'){sh.getRange('B1:B4').format.columnWidth=26;sh.getRange('C1:C4').format.columnWidth=48;}
    const noteCol=String.fromCharCode(66+spec.headers.length);
    sh.getRange(`${noteCol}1`).values=[['Použití a původ']];
    sh.getRange(`${noteCol}1:${noteCol}7`).format={font:{name:'Arial',size:11,color:'#526775'},columnWidth:60,wrapText:true,verticalAlignment:'top'};
    sh.getRange(`${noteCol}2:${noteCol}3`).merge();sh.getRange(`${noteCol}2`).values=[[spec.use]];
    sh.getRange(`${noteCol}4:${noteCol}7`).merge();sh.getRange(`${noteCol}4`).values=[[spec.note]];
    sh.freezePanes.freezeRows(1);
    catalog.push([spec.name,`A2:${end}${last}`,spec.use]);
  }
  const list=[...catalog,...existing[chapter]];
  overview.showGridLines=false;
  overview.getRange(`A1:C${list.length+10}`).format={font:{name:'Arial',size:11,color:'#223744'},rowHeight:30,verticalAlignment:'center'};
  overview.getRange('A1:C1').merge();overview.getRange('A1').values=[[`Data ke kapitole ${chapter}`]];overview.getRange('A1').format.font={bold:true,size:16};
  overview.getRange('A3:C3').merge();overview.getRange('A3').values=[['Začněte vstupy. Žluté buňky obsahují data; modré buňky na výpočtových listech vzorce.']];
  overview.getRange('A4:C4').merge();overview.getRange('A4').values=[['Zadání a vysvětlení jsou v kapitole. Řešení otevírejte až po vlastním pokusu.']];
  overview.getRange('A5:C5').merge();overview.getRange('A5').values=[['Slovní úlohy bez konkrétních pozorování nevyžadují vlastní datový list.']];
  overview.getRange('A6:C6').merge();overview.getRange('A6').values=[['Hladké modelové křivky jsou modely, nikoli další soubory naměřených hodnot.']];
  overview.getRange('A7:C7').values=[['List','Oblast vstupů / tabulky','Příklad nebo cvičení']];
  overview.getRange('A7:C7').format={fill:'#234F62',font:{bold:true,color:'#FFFFFF'}};
  overview.getRange(`A8:C${list.length+7}`).values=list;
  overview.getRange(`A1:A${list.length+7}`).format.columnWidth=25;
  overview.getRange(`B1:B${list.length+7}`).format.columnWidth=25;
  overview.getRange(`C1:C${list.length+7}`).format.columnWidth=70;
  overview.freezePanes.freezeRows(7);
  await fs.writeFile(`${out}/inputs.json`,JSON.stringify(specs,null,2));
}
