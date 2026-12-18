<a id="mapa-kapitola-06"></a>

# 6. Výběrové rozdělení a testování hypotéz

**Pracovní PDF 2026-10-30:** přidán a ověřen ruční export podle
[provozního návodu](../PROVOZ.md#ruční-pdf-vybrané-kapitoly), včetně všech
14 zadání a samostatného oddílu řešení s obousměrnými odkazy. Zkontrolována
sazba celé kapitoly v PDF; nejde o novou obsahovou revizi této mapy.

[Mapa celé knihy](../OSNOVA.md) · [Rozcestník zdrojů](../ZDROJE.md)

**Doplnění 2026-11-01 ([R57](../rozhodnuti/kapitola-06.md#r57-rozdeleni-p-omyly)):** dvě nová nepovinná rozšíření (rozdělení *p*-hodnot a volba hladiny; mylné představy o *p*-hodnotě), obrázek, dvě tabulky, nepovinná cvičení 15 a 16 a dva vstupní listy sešitu. Soulad této karty s textem zkontrolován 2026-11-01 pro dotčené oddíly, cvičení, sešit a vazby; ostatní řádky beze změny. Pracovní PDF z 2026-10-30 nové části neobsahuje.

**Podklad a stav:** existující [kapitola 6](../../quarto/kapitola_06.qmd#sec-kapitola-06), karta
sestavena podle výkladu, zadání a řešení 2026-10-12. Schválený plán z téhož
dne byl nahrazen touto mapou skutečného textu; dohodu dokládají
[R28](../rozhodnuti/kapitola-06.md#r28-rozsah-kapitoly-6),
[R29](../rozhodnuti/kapitola-06.md#r29-znaceni-kapitoly-6),
[R30](../rozhodnuti/kapitola-06.md#r30-terminologie-kapitoly-6) a
[historie](../historie/2026-10.md#dohoda-kapitola-06). Vznik textu, odchylky
od plánu a rozsah ověření eviduje
[záznam o vytvoření](../historie/2026-10.md#vytvoreni-kapitoly-6).
Dne 2026-10-17 byly tři zmínky o „další kapitole“ (odhad směrodatné chyby,
rozmezí průměrů versus interval spolehlivosti, z-test) převedeny na křížové
odkazy do [kapitoly 7](07-interval-t-test-ekvivalence.md#mapa-kapitola-07);
jiný obsah kapitoly 6 se nezměnil.

**Revize 2026-10-31:** zapracovány autorovy připomínky a jeho stylistické
úpravy (záznam v [historii](../historie/2026-10.md#revize-kapitola-06-2026-10-31)).
Nově vysvětleno: proč stačí 10 000 opakování simulace, platnost čísel jen pro
výukový model, odhad (ne znalost) směrodatné chyby, proč má medián větší
směrodatnou chybu a proč je rozdělení výběrové směrodatné odchylky zešikmené,
obě hypotézy jako statistické hypotézy, oboustranný test i při směrové
hypotéze, *p*-hodnota jako nejnižší hladina významnosti a Cohenova pásma
v nepovinném bloku. Zápis *p*-hodnoty podle
[R56](../rozhodnuti/kapitola-06.md#r56-p-hodnota-cohen). Zadání a řešení
cvičení se obsahově nezměnila. Soulad karty s textem zkontrolován 2026-10-31.

**Vstup:** populace, výběr, výběrová variabilita, systematické zkreslení,
souvislost a příčina (kap. 1); statistika a parametr, m a s, simulace
opakovaných výběrů (kap. 3); normální model, z-skór, plochy, kvantily
a Q–Q graf (kap. 4); podmíněná pravděpodobnost a obrácení podmínky, náhodná
proměnná, rozdělení pravděpodobnosti, střední hodnota, binomické rozdělení,
normální aproximace a směrodatná odchylka podílu (kap. 5). Nepovinné části
kapitol 3 a 5 se nepředpokládají.

**Cíle:** vysvětlit kolísání výsledků výběrů a rozlišit populaci, jeden výběr
a výběrové rozdělení statistiky; sestavit výběrové rozdělení průměru z malého
příkladu a popsat výběrové rozdělení podílu a průměru; vysvětlit směrodatnou
chybu, odlišit ji od směrodatné odchylky, výběrové chyby a systematického
zkreslení a odhadnout ji z dat; odlišit zákon velkých čísel od centrální
limitní věty a uvést její podmínky; spočítat pravděpodobnost výběrového
průměru ve známém modelu; před výpočtem stanovit hypotézy a směr testu
a určit extrémnější výsledky; vysvětlit p-hodnotu a odlišit ji od hladiny
významnosti a kritického oboru; rozlišit chyby I. a II. druhu a určit, na čem
závisí statistická síla; provést binomický test a z-test; zformulovat
rozhodnutí testu i věcnou interpretaci, vyjádřit velikost účinku v původních
jednotkách a odlišit statistickou, věcnou a praktickou významnost.

**Čitelnost ([R38](../rozhodnuti/postupy-a-dokumentace.md#r38-citelnost-textu)):** 2026-10-15 doplněny úvodní věty hlavních oddílů, závěrečné [Shrnutí](../../quarto/kapitola_06.qmd#sec-shrnuti-06) (osm myšlenek s odkazy na oddíly), dva bloky „Častý omyl“ (`.callout-warning`: větší výběr „neznormální“ data v [mezích věty](../../quarto/kapitola_06.qmd#sec-clv-meze), nezamítnutí není důkazem, že rozdíl není, v [nezamítnutí](../../quarto/kapitola_06.qmd#sec-nezamitnuti)) a jedno „Připomenutí“ (`.callout-tip`: co zákon velkých čísel neslibuje, se zpětným odkazem do kapitoly 5); rozděleny vybrané věty nad zhruba 35 slov. Oddíl cvičení se jmenuje „Cvičení“ místo „Samostatná cvičení“ (ID beze změny). Odborný obsah, terminologie, data ani zadání a řešení cvičení se nezměnily. Soulad karty s textem zkontrolován 2026-10-15.

<a id="skutečný-obsah-oddílů-5"></a>

### Skutečný obsah oddílů

Všechny části jsou **vysvětleny**, pokud není uvedeno „nepovinné“; poslední
sloupec určuje konkrétní **procvičení**. Dvanáct hlavních oddílů odpovídá
pořadí schválenému v R28; řádky tabulky sledují jejich pododdíly.

| Oddíl / lokátor | Obsah a hloubka výkladu | Procvičení |
|---|---|---|
| [Rozdíl necelých sedmi sekund](../../quarto/kapitola_06.qmd#sec-parkovaci-studie) | Parkovací studie: dvě skupiny po 100 řidičích, 32,15 s a 39,03 s, rozdíl 6,88 s, směrodatná odchylka 14,6 s (čísla podle Howella, s. 86). Dvě vysvětlení rozdílu; výběrová variabilita z kapitoly 1; tři kroky kapitoly: výběrové rozdělení → směrodatná chyba → test. | Průběžně. |
| [Studie, výukový model a simulovaná data](../../quarto/kapitola_06.qmd#sec-tri-vrstvy) | Tři vrstvy příkladu s původem každého údaje. Zásada: každá vypočtená pravděpodobnost je výsledkem výukového modelu, ne reprodukcí původní analýzy. Co lze říci popisem, co vyžaduje zobecnění a co uspořádání studie. | Průběžně. |
| [Binomické rozdělení jako rozdělení statistiky](../../quarto/kapitola_06.qmd#sec-statistika-jako-promenna) | Test s 20 otázkami a π = 0,25 z kapitoly 5: odpovědi studenta jako výběr, počet správných jako statistika. Definice výběrového rozdělení statistiky; statistika jako náhodná proměnná, dokud výběr nemáme. | 1, 3a. |
| [Od počtu k podílu a první směrodatná chyba](../../quarto/kapitola_06.qmd#sec-chyba-podilu) | Výběrové rozdělení podílu: střední hodnota π, směrodatná chyba 0,097 (n = 20) a 0,048 (n = 80). Definice směrodatné chyby s alternativními názvy. Co je jedna hodnota na ose; „mezi výběry“ versus „uvnitř výběru“. Podíl 0,15–0,35 s pravděpodobností 0,807 a 0,973. Závislost na binomických předpokladech. | 3. |
| [Všech devět výběrů](../../quarto/kapitola_06.qmd#sec-devet-vyberu) | Modelová populace 20, 35 a 50 s (μ = 35 s, σ = 12,25 s); devět uspořádaných dvojic při výběru s vracením; rozdělení průměru s pravděpodobnostmi 1/9 až 3/9. Řetězec výběr → statistika → rozdělení statistiky. Střed 35 s, směrodatná chyba 8,66 s; proč průměry kolísají méně než jednotlivé hodnoty. | 2. |
| [Populace, jeden výběr a výběrové rozdělení](../../quarto/kapitola_06.qmd#sec-tri-urovne) | Srovnávací tabulka tří rozdělení: co popisuje, co je jedna hodnota, čísla z příkladu. Ve výzkumu máme jen jeden výběr; výběrové rozdělení přímo nepozorujeme. | 1a. |
| [Když výběry nelze vypsat: simulace](../../quarto/kapitola_06.qmd#sec-simulace-prumeru) | Výukový model (μ = 35 s, σ = 15 s, zešikmený doprava). Osm vypsaných průměrů výběrů po 30 řidičích; 10 000 opakování. Tři úrovně na společné ose; velikost výběru versus počet opakování a proč stačí 10 000 opakování (přesnost roste s odmocninou počtu opakování; výjimkou malé pravděpodobnosti). Histogramy pro n = 5, 30 a 100 (směrodatné odchylky průměrů 6,77; 2,74; 1,51 s). Konečná přesnost simulace. | 1b–c. |
| [Směrodatná chyba průměru](../../quarto/kapitola_06.qmd#sec-chyba-prumeru) | σ s indexem m = σ/√n s vysvětlením symbolů; ověření na devíti výběrech (přesně) a simulacích (přibližně). Proč odmocnina: čtyřnásobný výběr půlí chybu (3,0; 1,5; 0,75 s). Podmínky: náhodné nezávislé výběry; na tvaru populace nezáleží. Směrodatná odchylka 15 s versus směrodatná chyba 1,5 s na řidiči a na výběru s hodnotou 50 s; obě hodnocení platí jen pro výukový model. | 1b, 2e, 5. |
| [Zákon velkých čísel](../../quarto/kapitola_06.qmd#sec-zakon-velkych-cisel) | Do 3 s od populačního průměru leží 34 %, 73 % a 95 % průměrů (n = 5, 30, 100). Pojmenování zákona a vazba na relativní četnost z kapitoly 5. Neslibuje „vyrovnání“; velký zkreslený výběr se blíží nesprávné hodnotě. | 6a. |
| [Směrodatnou chybu obvykle odhadujeme](../../quarto/kapitola_06.qmd#sec-odhad-chyby) | s s indexem m = s/√n; 2,72 s pro zobrazený výběr; odhady 2,18–3,20 s u osmi výběrů; 1,25–1,77 s u výběrů po 100. Omezení: normální model platí se známou směrodatnou chybou, s odhadem jde o jiný postup (odkaz do [kapitoly 7](07-interval-t-test-ekvivalence.md#mapa-kapitola-07)). Odhad 1,46 s ze studie. | 4a–b. |
| [Pět pojmů, které se pletou](../../quarto/kapitola_06.qmd#sec-pet-pojmu) | Tabulka: směrodatná odchylka, výběrová variabilita, směrodatná chyba, výběrová chyba, systematické zkreslení — otázka, příklad, vliv většího výběru. Výběrovou chybu ve výzkumu neznáme a směrodatnou chybu jen odhadujeme. Různá šíře termínu výběrová chyba v literatuře. | 4c–e. |
| [Malé skupiny mívají extrémnější průměry](../../quarto/kapitola_06.qmd#sec-male-skupiny) | Simulace 150 skupin (10–397 lidí) z jediné populace: 17 z 20 nejvzdálenějších průměrů patří skupinám do 50 lidí, kterých je 56 ze 150. Wainerův příklad malých škol na obou koncích žebříčku. Výskyt mezi nejlepšími sám vliv velikosti nedokládá. | 6c. |
| [Dvě změny, které probíhají současně](../../quarto/kapitola_06.qmd#sec-dve-zmeny) | Standardizace průměrů odděluje šířku od tvaru. Histogramy pro n = 2, 5, 30 a 100 v sekundách a po standardizaci; podíly za hranicemi ±2 (od 3,6 % a 0,5 % po 2,4 % a 2,2 %); normální Q–Q grafy. | 6a–b. |
| [Co centrální limitní věta říká](../../quarto/kapitola_06.qmd#sec-clv-zneni) | Slovní znění; normální model průměru se směrodatnou chybou místo směrodatné odchylky, pro sto řidičů se střední hodnotou 35 s a směrodatnou odchylkou 1,5 s. Proč má normální model místo v inferenci. Podmínky: nezávislost a táž populace, konečná variabilita, žádná univerzální hranice (číslo 30 jako orientační zkušenost; Howell, s. 179). Normální aproximace binomického rozdělení jako zvláštní případ. | 5b, 6a–b. |
| [Obě zákonitosti vedle sebe](../../quarto/kapitola_06.qmd#sec-zvc-a-clv) a [co věta netvrdí](../../quarto/kapitola_06.qmd#sec-clv-meze) | Srovnávací tabulka: otázka, odpověď, řada obrázku, účel. Větší výběr nemění rozdělení jednotlivých hodnot na normální. Výběrová rozdělení mediánu (směrodatná chyba 3,24 s; proč větší než u průměru a kdy může být pořadí opačné) a směrodatné odchylky (2,37 s; proč zešikmené doprava) dvěma odstavci a obrázkem. | 6a. |
| [Průměr sta řidičů](../../quarto/kapitola_06.qmd#sec-pravdepodobnost-prumeru) | Řešený výpočet v pěti krocích: průměr nad 38 s s pravděpodobností 0,0228 (simulace 2,4 %); pro jednotlivce 37 %. List `Chyba`; NORM.DIST se směrodatnou chybou. Prostředních 95 % průměrů 32,06–37,94 s; odlišení od rozmezí jednotlivců (12–70 s) a od intervalu spolehlivosti. | 5. |
| [Rozdíl dvou průměrů](../../quarto/kapitola_06.qmd#sec-rozdil-dvou-prumeru) | Rozdíl výběrových průměrů jako statistika. Simulace 10 000 dvojic výběrů po 100 z téže populace: průměr 0,02 s, směrodatná odchylka 2,12 s. Rozdíl větší než 3 s kterýmkoli směrem: 0,157 (simulace 16,0 %). Model „žádného rozdílu“ předpokládá víc než rovnost průměrů. | Bez samostatné úlohy; východisko oddílů o testu. |
| [Nepovinné: odkud se bere odmocnina](../../quarto/kapitola_06.qmd#rozsireni-odvozeni-chyby) | Rozptyl součtu nezávislých proměnných; průměr jako součet dělený n; ověření na součtech devíti výběrů. Směrodatná chyba rozdílu dvou průměrů, 2,1213 s. Kontrola mincí (Wainer, s. 250). | Bez cvičení. |
| [Výzkumná a statistická hypotéza](../../quarto/kapitola_06.qmd#sec-vyzkumna-statisticka) | Pojmenování testování hypotéz. Výzkumná hypotéza (směrově podle Howella, s. 89), statistická hypotéza, nulová a alternativní hypotéza pro rozdíl populačních průměrů. Proč se data porovnávají s nulovou hypotézou. Obě hypotézy jsou statistické hypotézy s různou rolí. Hypotézy se týkají populací; test se týká statistické hypotézy (s odkazem na reliabilitu a validitu z kapitoly 1). | 7a–b. |
| [Směr testu a extrémnější výsledky](../../quarto/kapitola_06.qmd#sec-smer-testu) | Extrémnější výsledky určuje alternativa. Oboustranný a jednostranný test; smyšlený rozdíl 4 s při třech alternativách (0,059; 0,030; 0,970). Celá nulová hypotéza versus hraniční hodnota, značka μ s indexem 0. Směr se volí před sběrem dat; pro parkování oboustranný test. Oboustranný test i při směrové hypotéze (intervence, která by mohla škodit). | 7, 9d. |
| [Jak neobvyklý je náš výsledek](../../quarto/kapitola_06.qmd#sec-p-hodnota-vypocet) | Testová statistika 6,88 s, z = 3,24. Definice *p*-hodnoty; oboustranně 2 × 0,0006 = 0,0012. Zápis kurzivním *p*, při možné záměně s podílem celé označení ([R56](../rozhodnuti/kapitola-06.md#r56-p-hodnota-cohen)). List `Test_rozdilu`. | 9b, 11. |
| [Hladina významnosti a kritický obor](../../quarto/kapitola_06.qmd#sec-hladina-kriticky-obor) | Hladina významnosti jako předem zvolená hranice pro p-hodnotu; obě rozhodovací formulace; statisticky významný výsledek. Kritický obor (oblast zamítnutí) a kritická hodnota: ±1,96, tedy ±4,16 s. Obě cesty vedou ke stejnému rozhodnutí. *p*-hodnota jako nejnižší hladina, při které by výsledek byl statisticky významný (dosažená hladina významnosti). Tabulka „stanoveno předem / vypočteno z dat“. | 8c, 9c, 11. |
| [Co ukáže simulace a kde jsou její meze](../../quarto/kapitola_06.qmd#sec-simulace-presnost) | 497 z 10 000 rozdílů v kritickém oboru (261 + 236) při platné nulové hypotéze. Jedenáct rozdílů alespoň 6,88 s (7 + 4) proti dvanácti očekávaným; malou pravděpodobnost simulace neurčí (i Howellova hodnota 0,0006 je šest případů). Ověření funkcí COUNTIFS na listu `Sim_rozdily`. | Bez samostatné úlohy. |
| [Rozhodnutí testu a věcná interpretace](../../quarto/kapitola_06.qmd#sec-zaver-parkovani) | Dva kroky závěru na parkovacím příkladu: rozhodnutí; směr, velikost, nejistota a uspořádání studie (pozorování bez náhodného přiřazení). P-hodnota není pravděpodobnost hypotézy; obrácení podmínky z kapitoly 5. | 8d, 9e, 11. |
| [Chyba I. a II. druhu](../../quarto/kapitola_06.qmd#sec-dve-chyby) | Tabulka 2 × 2; značky α a β; obdoba falešně pozitivního a negativního výsledku screeningu. Hladina je podmíněná pravděpodobnost, ne podíl chybných zamítnutí. | 10a. |
| [Statistická síla pro konkrétní alternativy](../../quarto/kapitola_06.qmd#sec-statisticka-sila) | β závisí na skutečné velikosti rozdílu. Stejné kritické hodnoty ±4,16 s při skutečném rozdílu 0, 3, 5 a 8 s: 0,05; 0,29; 0,65; 0,96. Pět okolností: velikost rozdílu, velikost výběru (400 řidičů: 0,81), variabilita, hladina, směr (jednostranně 0,41). | 10b–c, 10e. |
| [Když nulovou hypotézu nezamítneme](../../quarto/kapitola_06.qmd#sec-nezamitnuti) | Smyšlená varianta 2,9 s (z = 1,37, p-hodnota 0,17): oba kroky a vzorová formulace. Co závěr neříká (Uttsová, s. 75–76). Váha nezamítnutí závisí na síle; u rozdílu 3 s (síla 0,29) nezamítnutí mezi nulovým a skutečným rozdílem nerozhodne. | 8e, 10d, 11. |
| [Nepovinné: výpočet statistické síly](../../quarto/kapitola_06.qmd#rozsireni-vypocet-sily) | Síla jako plocha pod křivkou alternativy; 0,654 pro rozdíl 5 s; list `Sila`. Využití při plánování, bez výkladu plánování velikosti výběru. | 13. |
| [Nepovinné: jak se rozdělují *p*-hodnoty](../../quarto/kapitola_06.qmd#rozsireni-rozdeleni-p) | *p*-hodnota jako statistika; rovnoměrné rozdělení za H0 (odkaz do kap. 2), u binomického testu jen přibližně; P(*p* ≤ *c*) je síla na hladině *c*; obrázek pro 0, 3, 5 a 8 s; tabulka pásem: (0,04; 0,05] má pravděpodobnost 0,010 za H0, 0,035 při 5 s a 0,008 při 8 s (Lindleyho paradox jen jménem podle Lakense); nejde o pravděpodobnost H0, závisí na alternativě; varianta 400 řidičů: α 0,01 sníží sílu pro 5 s z 0,997 na 0,984, pro 3 s z 0,81 na 0,60; hladina předem podle důsledků obou chyb; ověření na listu `Sila` změnou B5. | 16. |
| [Tři různé významnosti](../../quarto/kapitola_06.qmd#sec-tri-vyznamnosti) | Statistická, věcná a praktická významnost; upozornění na záměnu termínů v literatuře; parkovací příklad ve všech třech smyslech. | 12b. |
| [Velikost účinku v původních jednotkách](../../quarto/kapitola_06.qmd#sec-velikost-ucinku-jednotky) | 6,88 s, přibližně pětina doby. Slovo „účinek“ neznamená příčinu. Studie A (n = 25, p-hodnota 0,62) a B (n = 2 500, pod 0,001) se stejným rozdílem 1 bodu. Skutečný příklad branců a šesti milimetrů (Uttsová). | 12a–b. |
| [Nepovinné: standardizovaný rozdíl průměrů](../../quarto/kapitola_06.qmd#rozsireni-standardizovany-rozdil) | d = 6,88/14,6 ≈ 0,47 (Howell, s. 102); která směrodatná odchylka je ve jmenovateli; rozdíl od testové statistiky z. Cohenova pásma 0,2 / 0,5 / 0,8 s jeho výhradou (Howell, s. 214 a 235; [R56](../rozhodnuti/kapitola-06.md#r56-p-hodnota-cohen)). | Bez cvičení. |
| [Od rozhodnutí testu k odpovědi](../../quarto/kapitola_06.qmd#sec-zaver-testu) | Dva kroky obecně; statisticky významný rozdíl v opačném směru výzkumnou hypotézu nepodporuje. Tabulka přiměřených a nepřiměřených formulací. Příčinný výklad závisí na uspořádání studie. | 11. |
| [Binomický test](../../quarto/kapitola_06.qmd#sec-binomicky-test) | Šest kroků pro 10 z 20: nulová hypotéza π ≤ 0,25, p-hodnota 0,014, kritický obor 9–20 se skutečnou chybovostí 0,041. Věcná interpretace včetně modelu s vyloučením dvou možností. List `Binom_test`; BINOM.INV s přičtením jedničky. | 8. |
| [Z-test](../../quarto/kapitola_06.qmd#sec-z-test) | Ilustrační norma N(50, 10), n = 25, m = 46: nulová hypotéza μ ≥ 50, z = −2, p-hodnota 0,023, kritická hodnota 46,71. Věcná interpretace. List `Z_test` se třemi směry. Z-skór ještě není test; známá σ je předpoklad a s výběrovou s jde o jiný test (odkaz do [kapitoly 7](07-interval-t-test-ekvivalence.md#mapa-kapitola-07)). | 9, 13. |
| [Co mají testy společného](../../quarto/kapitola_06.qmd#sec-kroky-testu) | Tabulka tří testů: hypotéza, směr, statistika, její rozdělení, p-hodnota, spojitost. | 8–9. |
| [Na jakou otázku test odpovídá](../../quarto/kapitola_06.qmd#sec-otazka-testu) | Hladina 0,05 je zvyklost (0,049 versus 0,051); p-hodnota platí pro celý model včetně ostatních předpokladů; přesná nulová hypotéza může platit, ale nemusí. | 11a (situace 5–6), 12b. |
| [Více testů najednou](../../quarto/kapitola_06.qmd#sec-vice-testu) | Dvacet testů při platnosti všech nulových hypotéz a nezávislosti testů: 0,64. Význam obou podmínek; zpráva má uvádět všechny testy. Korekce se nevykládají. | 12c. |
| [Rozhodnutí učiněná až podle dat](../../quarto/kapitola_06.qmd#sec-volby-po-datech) | Dodatečný výběr analýzy a zastavování sběru podle průběžné p-hodnoty; čtyři zásady poctivého zacházení s testy. | 7c, 9d, 12d. |
| [Nepovinné: test jako screening](../../quarto/kapitola_06.qmd#rozsireni-test-screening) | Obdoba senzitivita–síla, falešně pozitivní výsledek–α, prevalence–podíl skutečných rozdílů. Tisíc výzkumů: 45 ze 125 zamítnutí při platné nulové hypotéze (0,36); závislost na základní četnosti a síle. | 14. |
| [Nepovinné: nejčastější mylné představy o *p*-hodnotě](../../quarto/kapitola_06.qmd#rozsireni-omyly-p) | Tabulka sedmi mylných výroků s důvodem a správnou formulací: pravděpodobnost H0, „náhoda“, 1 − *p* jako pravděpodobnost hypotézy, nezamítnutí jako důkaz, významné = důležité, 5 % chyby u jednoho rozhodnutí, 1 − *p* jako pravděpodobnost opakování (síla 0,65 pro 5 s). Odkazy na místa výkladu; zmínka o třídění výsledků na „skutečné“ a „náhodné“; obdoba u intervalů jen odkazem do kap. 7. Podle Lakense (§1.7) a Klina (s. 21–22), vlastní formulace. | 15. |
| [Nepovinné: dvě tradice testování](../../quarto/kapitola_06.qmd#rozsireni-dve-tradice) | Fisher; Neyman a Pearson; co z které tradice zůstalo v dnešní praxi. Návrh Jonese a Tukeyho jen zmínkou s jeho předpokladem. | Bez cvičení. |
| [Shrnutí](../../quarto/kapitola_06.qmd#sec-shrnuti-06) | Osm odkazovaných myšlenek: kolísání statistiky, výběrové rozdělení a jeho odlišení, směrodatná chyba a zákon velkých čísel, centrální limitní věta, hypotézy, p-hodnota, dvě chyby a nezamítnutí, dva kroky závěru. | Souhrnně 1–12. |

<a id="příklady-vizualizace-a-soubory-4"></a>

### Příklady, vizualizace a soubory

[Sešit kapitoly 6](../../data/kapitola_06.xlsx) má 28 listů: `Prehled`, pět
výpočtových listů (`Chyba`, `Test_rozdilu`, `Binom_test`, `Z_test`, `Sila`),
čtyři vstupní listy výkladu (`Parkovani`, `Tipovani`, `Devet_vyberu`,
`Pozornost`), čtyři listy simulovaných dat (`Sim_vyber` s 30 dobami
zobrazeného výběru, `Sim_prumery` s 10 000 průměry pro čtyři velikosti
výběru, `Sim_rozdily` s 10 000 rozdíly průměrů a `Skupiny` se 150 skupinami)
a čtrnáct vstupních listů cvičení (`U02_body`, `U03_podil`, `U04_vybery`,
`U04_model`, `U05_IQ`, `U08_pokus`, `U09_pamet`, `U10_sila`, `U11_vysledky`,
`U12_studie`, `U13_sila`, `U14_screening`, `U15_vyroky`, `U16_rozdeleni_p`). Úlohy 1 a 7 jsou slovní; úlohy 15 a 16 počítají sílu na listu `Sila`; úloha 6
používá list `Skupiny`. [Pokrytí cvičení](../DATA.md).

Průběžný příklad má tři vrstvy. Čísla parkovací studie jsou převzata
z Howella (s. 86), který je uvádí podle Rubacka a Juienga (1997); průměr 35 s
a směrodatná odchylka 15 s výukového modelu jsou Howellovy zvolené hodnoty
(s. 87). Zešikmený tvar modelové populace, shoda rozdělení obou skupin
za platnosti nulové hypotézy a všechna simulovaná data jsou autorské.
Autorské a modelové jsou také populace tří dob, ilustrační norma pozornosti
N(50, 10) z kapitoly 4, simulace 150 skupin a všechna cvičení kromě dvou:
úloha 5 je upravena podle starší úlohy kurzu a úloha 8 používá čísla
z Howella (s. 129–130). S uvedením zdroje jsou převzaty příklad malých škol
a kontroly mincí (Wainer) a příklad branců (Uttsová).

| Obrázek | Didaktický účel |
|---|---|
| [Tři vrstvy](../../quarto/kapitola_06.qmd#fig-tri-vrstvy) | Co je studie, co model a co simulace. |
| [Podíl pro 20 a 80 otázek](../../quarto/kapitola_06.qmd#fig-podil-rozdeleni) | Výběrové rozdělení podílu; čtyřnásobný výběr půlí směrodatnou chybu. |
| [Devět výběrů](../../quarto/kapitola_06.qmd#fig-devet-vyberu) | Výběr → statistika → rozdělení statistiky na vypsatelném příkladu. |
| [Tři úrovně](../../quarto/kapitola_06.qmd#fig-tri-urovne) | Populace, jeden výběr a 10 000 průměrů na společné ose; co je jedna hodnota. |
| [Průměry pro tři velikosti výběru](../../quarto/kapitola_06.qmd#fig-prumery-simulace) | Střed zůstává, šířka klesá, tvar se mění. |
| [Směrodatná odchylka a směrodatná chyba](../../quarto/kapitola_06.qmd#fig-smerodatna-chyba) | Jednotlivci versus průměry; chyba podle velikosti výběru. |
| [Trychtýř 150 skupin](../../quarto/kapitola_06.qmd#fig-trychtyr) | Malé skupiny na obou koncích bez skutečného rozdílu. |
| [Šířka a tvar](../../quarto/kapitola_06.qmd#fig-zvc-clv), [Q–Q grafy](../../quarto/kapitola_06.qmd#fig-clv-qq) | Oddělení zákona velkých čísel od centrální limitní věty. |
| [Jiné statistiky](../../quarto/kapitola_06.qmd#fig-jine-statistiky) | Medián a směrodatná odchylka mají vlastní výběrová rozdělení. |
| [Plocha průměru a rozdíl průměrů](../../quarto/kapitola_06.qmd#fig-plocha-prumeru) | Řešený výpočet; shoda simulace s normálním modelem. |
| [Extrémnější výsledky](../../quarto/kapitola_06.qmd#fig-extremnejsi) | Jak směr alternativy mění počítanou plochu. |
| [P-hodnota a kritický obor](../../quarto/kapitola_06.qmd#fig-p-hodnota) | Výsledek z dat a pravidlo stanovené předem na jedné křivce. |
| [Síla při čtyřech skutečných rozdílech](../../quarto/kapitola_06.qmd#fig-sila) | Kritické hodnoty zůstávají, posouvá se křivka. |
| [Rozdělení *p*-hodnot](../../quarto/kapitola_06.qmd#fig-rozdeleni-p) | Nepovinné: rovnoměrné rozdělení za H0 a hromadění u nuly s rostoucí silou; první sloupec je síla. |
| [Stejný rozdíl při dvou velikostech výběru](../../quarto/kapitola_06.qmd#fig-stejny-rozdil) | Velikost účinku versus statistická významnost. |
| [Dva testy](../../quarto/kapitola_06.qmd#fig-dva-testy) | Diskrétní a spojitá testová statistika se stejnou logikou. |

<a id="interaktivni-vizualizace-06"></a>

**Interaktivní vizualizace (2026-11-05, [R65](../rozhodnuti/vizualizace-a-aplikace.md#r65-interaktivni-vizualizace)):**
na konci oddílu [simulace průměrů](../../quarto/kapitola_06.qmd#sec-simulace-prumeru)
odkazuje blok „Vyzkoušejte si: výběrové rozdělení průměru“ na stránku
[Výběrové rozdělení průměru](../../quarto/viz_vyberove_rozdeleni_prumeru.qmd).
Výchozí populací je týž výukový model (gama, μ = 35 s, σ = 15 s, šikmost 0,86);
dále lze zvolit souměrnou, středně (šikmost 2), výrazně (šikmost 4)
a extrémně (šikmost 8) zešikmenou populaci se stejnými μ a σ. Student
losuje výběry s *n* 1–1000 po 1–10 000 výběrech najednou (nejvýše 100 000
opakování). Sleduje střed, šířku (simulovaná SD průměrů vedle σ/√*n*)
a tvar s volitelným normálním modelem, také v histogramu standardizovaných
průměrů *z* = (*m* − μ)/σ_m s podíly nad 2 a pod −2 jako v tabulce
krajních průměrů (rozšíření [2026-11-06](../rozhodnuti/vizualizace-a-aplikace.md#r65-upresneni-2026-11-06-vrp)).
Pomáhají mu odhad hustoty z posledního výběru (popisně jako
vyhlazený histogram, bez zavedení pojmu) a normální Q–Q grafy posledního
výběru a průměrů v konvenci kapitoly 4. Pět úkolů „Vyzkoušejte si“ míří
na šířku, čtyřnásobný výběr, rozdíl velikosti výběru a počtu opakování,
centrální limitní větu a závislost potřebného *n* na tvaru populace.
Vizualizace jen opakuje učivo oddílů 6.3–6.5 (simulace, směrodatná chyba,
standardizace průměrů, centrální limitní věta) a Q–Q grafů z kapitoly 4,
nezavádí pojmy a není samostatným cvičením. Kontrola souladu s textem
oddílů 6.3–6.5: 2026-11-06; ostatní části karty se nemění.

**Druhá vizualizace (2026-11-06, [upřesnění R65](../rozhodnuti/vizualizace-a-aplikace.md#r65-upresneni-2026-11-06-sila)):**
na konci oddílu [Statistická síla pro konkrétní alternativy](../../quarto/kapitola_06.qmd#sec-statisticka-sila)
(za výčtem pěti okolností) odkazuje blok „Vyzkoušejte si: statistická síla“
na stránku [Na čem závisí statistická síla](../../quarto/viz_statisticka_sila.qmd).
Model je test rozdílu dvou průměrů z výkladu se známou σ (výchozí 15 s,
společná pro obě situace) a směrodatnou chybou rozdílu σ√(2/*n*). Student
nastaví dvě situace A a B (skutečný rozdíl, *n* 1–1000 v každé skupině,
α 0–0,5, oboustranný nebo jednostranný test se zápisem alternativy;
výchozí A = výpočet oddílu, B = *n* 200) a porovná výběrová rozdělení
za H₀ a H₁ se šrafovanou α, β a silou na společných osách, výpočet krok
za krokem (směrodatná chyba, kvantil, kritické hodnoty, plochy, síla, β),
vzorce českého Excelu odpovídající listu `Sila` a křivku síly obou situací.
Čtyři úkoly „Vyzkoušejte si“ míří na kompromis α–β, rovnocennost
čtyřnásobného *n* a poloviční σ (hodnoty 0,29 a 0,81 z textu), sílu
jednostranného testu v obou směrech a rozdíl 0, kdy je zamítnutí
pravděpodobností chyby I. druhu. Stránka opakuje učivo oddílů o testování
hypotéz a o dvou chybách rozhodnutí a nepovinných rozšíření o směrodatné chybě rozdílu a výpočtu síly;
nezavádí pojmy, „levostranný/pravostranný test“ nepoužívá a není
samostatným cvičením. Kontrola souladu s textem oddílů o směru testu,
kritickém oboru, dvou chybách, síle a nezamítnutí: 2026-11-06; ostatní
části karty se nemění.

<a id="aplikace-06"></a>

**Statistická aplikace (2026-11-25, [R87](../rozhodnuti/vizualizace-a-aplikace.md#r87-statisticke-aplikace)):**
na konci pododdílu [binomický test](../../quarto/kapitola_06.qmd#sec-binomicky-test),
za komentářem k listu `Binom_test`, odkazuje blok „Spočítejte si: test jednoho
podílu“ na stránku [Test jednoho podílu](../../quarto/app_jeden_podil.qmd).
Stránka se otevírá s daty cvičení 8 (7 z 8) při π₀ = 0,50 a oboustranné
alternativě; předvolby nastaví tipujícího studenta (10 z 20, π₀ = 0,25,
alternativa „větší“, přesná *p*-hodnota 0,014 jako v kapitole) a cvičení 8
s alternativou „větší“ (přesná *p*-hodnota 0,035). Oproti kapitole aplikace počítá
binomický test i oboustranně, pravidlem funkce `binom.test` v R, a uvádí
skórový test a Wilsonův interval z kapitoly 9. Podrobnosti jsou v
[kartě kapitoly 9](09-podily-kategorialni-data.md#aplikace-09). Kontrola
souladu s textem pododdílu o binomickém testu: 2026-11-25; ostatní části
karty se nemění.

<a id="aplikace-06-prumer"></a>

**Statistická aplikace Test jednoho průměru (2026-11-27, [upřesnění R87](../rozhodnuti/vizualizace-a-aplikace.md#r87-upresneni-2026-11-27)):**
na konci pododdílu [*z*-test: průměr proti známé normě](../../quarto/kapitola_06.qmd#sec-z-test),
před srovnáním tří testů, odkazuje blok „Spočítejte si: test jednoho průměru“ na stránku
[Test jednoho průměru](../../quarto/app_jeden_prumer.qmd). Předvolba „Pozornost, *z*-test“ nastaví příklad oddílu (*m* = 46, σ = 10, *n* = 25,
alternativa „menší“; *z* = −2, *p*-hodnota 0,023). Podrobnosti jsou v
[kartě kapitoly 7](07-interval-t-test-ekvivalence.md#aplikace-07). Kontrola souladu s textem
pododdílu o *z*-testu: 2026-11-27; ostatní části karty se nemění.

<a id="cvičení-a-očekávané-dovednosti-5"></a>

### Cvičení a očekávané dovednosti

[Šestnáct úloh](../../quarto/kapitola_06.qmd#sec-cviceni-06) má úplná sbalená řešení. Nadpisy úloh
nemají explicitní ID; lokátorem je oddíl cvičení, číslo a název. Úlohy 1, 2,
4, 7, 8, 10 a 11 vyžadují kalkulačku, úlohy 3, 5, 6, 9 a 12 Excel;
pravděpodobnosti na tři desetinná místa, tolerance 0,001. U každého testu
se zvlášť uvádí rozhodnutí testu a věcná interpretace. Úlohy 13–16 jsou
nepovinné; úloha 16 uvádí pravděpodobnosti pásem na čtyři desetinná místa.

| Úloha | Co student samostatně dělá |
|---|---|
| 1. Tři rozdělení a dvě velikosti | Určí, které ze tří rozdělení popis vystihuje a co je jedna hodnota na ose; pojmenuje směrodatnou odchylku a směrodatnou chybu; odliší velikost výběru od počtu opakování a popíše důsledek změny každého z nich. |
| 2. Všechny výběry z malé populace | Pro hodnoty 1, 2 a 6 vypíše devět výběrů, sestaví rozdělení průměru, ověří střed a σ/√2 a vysvětlí nesouměrnost rozdělení. |
| 3. Výběrové rozdělení podílu | Určí možné hodnoty podílu, směrodatnou chybu pro n = 25 a 100 a pravděpodobnost podílu alespoň 0,52 (0,154 a 0,010); posoudí, čí úvaha má lepší oporu. |
| 4. Pět pojmů na jednom příkladu | Ze dvou výběrů devíti dob spočítá průměr, s a odhad směrodatné chyby; porovná je se skutečnou hodnotou; určí výběrovou chybu; rozliší kolísání mezi lidmi a mezi výběry; posoudí systematické zkreslení. |
| 5. Pravděpodobnost průměru a jednotlivce | IQ-skóry N(100, 15): jednotlivec nad 105 (0,369) proti průměru devíti lidí (0,159); rozmezí 95 % průměrů a jednotlivců; vliv výběru 36 lidí; odliší rozmezí od intervalu spolehlivosti. |
| 6. Co říká který zákon a co říkají malé školy | Přiřadí čtyři výroky zákonu velkých čísel, centrální limitní větě nebo žádnému; posoudí použitelnost normálního modelu ve třech situacích; na listu `Skupiny` ověří, že malé skupiny obsazují oba konce. |
| 7. Od otázky k hypotézám | Pro tři výzkumné otázky zapíše hypotézy, směr, hraniční hodnotu a extrémnější výsledky; opraví hypotézu zapsanou o výběru; posoudí změnu směru po zhlédnutí dat. |
| 8. Binomický test ručně | 7 z 8 (čísla podle Howella): hypotézy, p-hodnota 9/256, kritický obor a skutečná chybovost 0,035, oba kroky závěru; varianta 6 z 8 s nezamítnutím. |
| 9. Z-test v Excelu a volba směru | n = 36, m = 104,5 proti normě N(100, 15): oboustranná p-hodnota 0,072, kritické hodnoty, nezamítnutí; proč nelze dodatečně přejít na jednostranný test; věcná interpretace a předpoklad známé σ. |
| 10. Dvě chyby a síla | Popíše obě chyby ve scénáři školního programu; čte zadanou tabulku síly pro dvě velikosti výběru a dva rozdíly; posoudí závěr „program nefunguje“; navrhne, jak sílu zvýšit a co to stojí. |
| 11. Rozhodnutí testu a věcná interpretace | K šesti výsledkům napíše oba kroky závěru, včetně statisticky významného rozdílu v opačném směru, jednostranného testu se stejnými daty a dvojice 0,049 a 0,051; opraví dva chybné výroky o p-hodnotě. |
| 12. Tři významnosti a mnoho testů | Zopakuje příklad stejného rozdílu při n = 25 a 2 500 a posoudí tři významnosti; uvede podmínky výpočtu 0,642 pro dvacet testů; vysvětlí, proč průběžné zastavování nedodržuje hladinu. |
| 13. Nepovinně: výpočet statistické síly | Pro z-test z výkladu určí kritickou hodnotu a sílu pro populační průměr 45 a 47 bodů (0,804 a 0,442) a pro výběr 100 studentů (0,912). |
| 14. Nepovinně: test jako screening | Sestaví přirozené četnosti pro 1 000 výzkumů (20 % skutečných rozdílů, síla 0,60), určí podíl chybných zamítnutí (0,25), vliv síly 0,90 a vysvětlí soulad s hladinou 0,05. |
| 15. Nepovinně: mylné představy o *p*-hodnotě | Z-test 64 absolventů kurzu (m = 52,6, σ = 10): *p* = 0,0375; posoudí a opraví pět vět (náhoda, chyba u jednoho rozhodnutí, 1 − *p* jako opakování; dvě správné); na listu `Sila` určí pravděpodobnost opakování 0,548 při skutečném průměru 52,6. |
| 16. Nepovinně: rozdělení *p*-hodnot a volba hladiny | Škola z úlohy 10 se 100 žáky: pásma *p*-hodnot za H0 bez výpočtu, pro rozdíl 2 a 5 bodů přes list `Sila` (pásmo (0,04; 0,05]: 0,0374 a 0,0004); posoudí *p* = 0,045 proti oběma alternativám, co plyne a co ne; síla na hladině 0,01 (0,282 a 0,992) a kdy je přísnější hladina rozumná. |

<a id="pojmy-konvence-a-hranice-návaznosti-2"></a>

### Pojmy, konvence a hranice návaznosti

Nově je vysvětleno 29 pojmů [registru](../SLOVNIK.md#kapitola-06). Značení
podle R29: σ s indexem m a s s indexem m, μ₁, μ₂, m₁, m₂, H₀, H₁, μ₀,
testová statistika z, stojaté α a β; aktuální zápis *p*-hodnoty podle R56
(samotné *p* jen bez rizika záměny s podílem); d jen
v nepovinné části. Zápis N(μ, σ) podle R15 se používá jen s celočíselnými
parametry; modely s desetinnou směrodatnou chybou jsou popsány slovy, aby
nevznikl nový oddělovač. Nové funkce Excelu kapitola nezavádí: používá
ODMOCNINA, ABS, KDYŽ, COUNTIFS, NORM.DIST, NORM.INV, NORM.S.DIST,
NORM.S.INV, BINOM.DIST a BINOM.INV z kapitol 2–5.

**Nepovinné:** odvození směrodatné chyby včetně chyby rozdílu dvou průměrů,
výpočet statistické síly, rozdělení *p*-hodnot a volba hladiny, standardizovaný
rozdíl průměrů, test jako screening, mylné představy o *p*-hodnotě a dvě
tradice testování. Další kapitola je nesmí předpokládat.

**Vysvětleno omezeně:** odhad směrodatné chyby bez postupu, který s jeho
nejistotou počítá; test rozdílu dvou průměrů jen ve výukovém modelu se známou
směrodatnou odchylkou, ne jako obecný postup pro dva výběry; výběrová
rozdělení mediánu a směrodatné odchylky jedním příkladem; více testů bez
korekcí; velikost účinku v původních jednotkách. **Pouze zmíněno:** interval
spolehlivosti (jen odlišen od rozmezí výběrových průměrů a odkazem u omylů),
Lindleyho paradox (jen jménem v nepovinném rozšíření), „jiný test“
při neznámé směrodatné odchylce, plánování velikosti výběru, opakování
výzkumu, návrh Jonese a Tukeyho. **Nevyloženo:** intervaly spolehlivosti,
t-rozdělení a t-testy, bootstrap, znaménkový test, funkce Z.TEST, korekce
pro více testů, chí-kvadrát, korelace, bayesovské testování, výpočet potřebné
velikosti výběru a reportování výsledků testů podle APA.

**Odchylky od schváleného plánu:** statistická síla pro skutečný rozdíl 8 s
je 0,96; plán uváděl 0,97 chybným zaokrouhlením hodnoty 0,965. Úloha 11 má
šest situací a dva výroky k opravě; plán mluvil o osmi výsledcích. Ostatní
obsah, pořadí a rozšíření odpovídají R28.

Hlavní oporou pořadí a pojetí jsou Howell (kap. 4, §5.9 a §7.1–7.2)
a autorova přednáška `sampling_distribution.pptx`; rozsah čtení, zjištěné
rozpory a neověřené části jsou v kartách [mapy zdrojů](../ZDROJE.md).


## Vazby na podklady

Výběr karet pro dohledání podkladů k tématům této kapitoly vychází z tematického rozcestníku a existujících záznamů použití. Samotný odkaz neznamená převzetí příkladu ani nové prostudování; přesné lokátory, použití, nálezy a rozsah ověření jsou v cílových kartách.

- [U01](../zdroje/U01-howell.md#u01) — kap. 4, §5.9 a §7.1–7.2.
- [U03](../zdroje/U03-cumming.md#u03) — kap. 4–5.
- [U04](../zdroje/U04-openintro.md#u04) — s. 171.
- [U05](../zdroje/U05-dostal.md#u05) — §5.2.
- [U08](../zdroje/U08-navarro.md#u08) — kap. 10 a §11.1.
- [U11](../zdroje/U11-russo.md#u11) — §7.2–7.5.
- [P06](../zdroje/P06-vyberove-rozdeleni.md#p06) — výběrové rozdělení a testování.
- [P07](../zdroje/P07-usuzovani-intervaly.md#p07) — statistické usuzování.
- [C05](../zdroje/C05-ulohy-tyden-4.md#c05) — X5 a X6.
- [D07](../zdroje/D07-utts.md#d07) — statistická gramotnost.
- [D11](../zdroje/D11-wainer.md#d11) — velikost výběru.
- [U16](../zdroje/U16-lakens-kniha.md#u16-pouziti-kapitola-06) — §1.4–1.5 a §2.5 (rozdělení *p*-hodnot, Lindleyho paradox, volba hladiny) a §1.7 (omyly) v nepovinných rozšířeních z 2026-11-01.
- [D13](../zdroje/D13-kline.md#d13-pouziti-kapitola-06) — s. 21–22 (rozšíření omylů, přehled chybných výkladů) v nepovinném rozšíření o mylných představách.
- [Kontrola při přípravě](../zdroje/HISTORIE.md#kontrola-podkladů-při-přípravě-kapitoly-6--2026-10-12) a [použití při tvorbě](../zdroje/HISTORIE.md#pouziti-kapitola-06) — společné záznamy včetně tří externích citovaných zdrojů bez vlastní karty.

**Typografická úprava 2026-10-30:** všechny tabulky kapitoly včetně zadání
a řešení mají automatické označení a název. Zachována existující ID,
vysvětlující části dlouhých popisků jsou v poznámkách pod tabulkami.
Kontrola souladu se zde popsaným obsahem byla omezena na tabulky a jejich
okolí; cíle, návaznosti, hodnoty, zadání a řešení se nemění. Společnou sazbu
určuje [R54](../rozhodnuti/spolecne-konvence.md#r54-sazba-tabulek-pdf).

### Doprovodný scénář k prezentaci

Od 2026-11-02 je připraven
[scénář pro syntézu řeči](../../presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani_scenar.txt)
k aktuální [prezentaci](../../presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani.pptx),
pro výkladové snímky 1–31 bez závěrečného procvičování.
[Průvodní dokument](../../presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani_scenar_podklady.md)
odkazuje na identitu podkladů, mapu úseků, slovník výslovnosti a výsledky
kontrol. Na následnou žádost autora téhož dne vznikla místní nahrávka
hlasem Adam ke snímkům 1–31, se 31 značkami kapitol; její identitu
a technické kontroly eviduje manifest a průvodní dokument. MP3 se
necommituje. Rozsah učiva kapitoly se nemění.

<a id="prezentace-06"></a>

**Aktualizace prezentace 2026-12-17:** prezentace v
[presentations/kapitola_06/](../../presentations/kapitola_06/) byla sladěna s aktuálním textem kapitoly
(jazykové úpravy podle R76, značení μ<sub>čeká</sub> a μ<sub>nečeká</sub> na snímku 19). Má 38 slidů: přehled
obsahu, šest částí výkladu s oddělovacími slidy (23 výkladových slidů) a procvičování (32–38) s úlohami bez
Excelu a závěrečným slidem k sešitu. Grafy jsou obrázky kapitoly vykreslené ve velikosti slidu skriptem
`scripts/kapitola_06-prezentace-grafy.R` podle [R98](../rozhodnuti/postupy-a-dokumentace.md#r98-velikost-grafu).
Poznámky jsou heslovité v PPTX a podrobné v [DOCX](../../presentations/kapitola_06/kapitola_06_poznamky.docx).
[Sešit cvičení](../../presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani_cviceni.xlsx)
(listy U1_cislice, U2_prumer, U3_binom_test a U4_z_test; adaptace úloh z Howella a vlastní model U4) sestavuje
nově `scripts/kapitola_06-prezentace-cviceni.py`; doprovází výuku a nenahrazuje
[datový sešit kapitoly](../../data/kapitola_06.xlsx). Scénář ke snímkům 1–31 je převeden na značky snímků a čtení
čísel podle [R97](../rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni); místní nahrávka
z 2026-11-02 patří k předchozí verzi scénáře a nová syntéza neproběhla. Rozsah kapitoly se nemění; postup
a kontroly jsou v [autorské historii](../../quarto/README.md#prezentace-kapitoly-06). Soulad tohoto doplnění
s prezentací zkontrolován 2026-12-17; datum kontroly výkladu kapitoly výše se tím nemění.

Od 2026-12-18 má prezentace webovou stránku [Kapitola 6: Výběrové rozdělení a testování hypotéz](../../quarto/prezentace_06.qmd)
v části „Prezentace s výkladem“ ([R96](../rozhodnuti/postupy-a-dokumentace.md#r96-prezentace-s-vykladem)):
38 snímků, z toho 1–31 se zvukovým výkladem a 32–38 procvičování bez zvuku. Nahrávka
podle současného scénáře vznikla a byla schválena 2026-12-18; starší údaje o nahrávce v této kartě platí
k uvedeným datům. Text kapitoly je od vzniku scénáře beze změny (otisk v manifestu), soulad prezentace
zkontrolovaný 2026-12-17 tedy platí.

### Doprovodný formát pro AI tutora

Od 2026-11-02 je tato kapitola zahrnuta do [exportu podkladů AI tutora](../PROVOZ.md#export-ai-tutora).
Postup a rozsah balíčku určuje provozní návod, výsledky a omezení kontrol
zachycuje autorská historie. Převod nemění rozsah učiva ani datum poslední
obsahové kontroly této karty.

**Doplnění 2026-11-03:** tato karta je také hlavním autorským podkladem
pro odvozený výukový plán v balíčku tutora. Cíle, přesné lokátory
a nepovinné bloky se přebírají z textu kapitoly; pojmy a značky z přehledů.
[Postup a ověření](../PROVOZ.md#export-ai-tutora). Doplnění nemění učivo
ani datum původní obsahové kontroly karty.

**Kontrola pro plán tutora 2026-11-03:** hranice učiva a rozlišení
povinných/nepovinných částí porovnány s výkladem, zadáními a řešeními;
opraveno starší tvrzení o vypisování p-hodnoty v přehledu značení karty
podle platného [R56](../rozhodnuti/kapitola-06.md#r56-p-hodnota-cohen).
Nejde o novou numerickou revizi ani změnu studentského textu.
