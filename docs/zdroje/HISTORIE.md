# Společné nálezy a historie ověřování zdrojů

[Rozcestník zdrojů](../ZDROJE.md) · [Mapa kapitol](../OSNOVA.md)

Přesun z původní mapy 2026-10-13 zachovává datované záznamy a jejich tehdejší omezení. Nové nálezy ke konkrétnímu zdroji patří do jeho karty; společné kontroly více podkladů sem. Odkazy na originály v `sources/` jsou místní.

## Rozpory, mezery a další práce

| Oblast | Co je třeba respektovat při přípravě kapitoly |
|---|---|
| Schválená koncepce | Pořadí a rozsah určuje OSNOVA; rozsáhlé kapitoly učebnic o ANOVA, regresi či bayesovských metodách nejsou automaticky součástí tohoto semestru. |
| Značení a kvantily | Přednost mají R01–R04, R14 a R15. Staré M/SD/MAD, pořadové algoritmy a N(μ, σ²) nepřebírat bez výslovného rozlišení konvencí. |
| Pojetí pravděpodobnosti | Dostál s. 13–14, Howell s. 108–110, Navarro s. 373–375, Russo s. 52–54 a Baron kap. 5 nepodávají totožný filozofický výklad. Dohodnuto v R21: tři pojetí jako různé interpretace se společnými pravidly, které nemusí vést ke stejnému číslu. |
| Podmínění a nezávislost | [U11](U11-russo.md#u11) s. 62 zaměňuje výsledek diagnostického testu za správnost klasifikace; při použití opravit podle zadání a stromu na s. 60. |
| Data a software | Číselné kódování a missing z SPSS nejsou univerzální požadavek; −99 nesmí vstupovat do běžného průměru. R z cizích knih zůstává interní. |
| Normální model | Rozlišit CDF a kvantil, percentil a pořadí, Q–Q a P–P, interval hodnot a interval spolehlivosti. Starší podklady obsahují konkrétní záměny. |
| Bibliografie | Baronova identita nyní ověřena v celé knize U12; zachovat doložený rozdíl copyrightu 2008 a prvního tisku 2007. Došetřit vydání de Vause a Morgana, rok/verzi Navarra, identitu mezinárodního Arona a přesný původ úloh C2/C3/C5. |
| Nedostupné návazné materiály | U [U11](U11-russo.md#u11) jsou kap. 13–14 a další označené oddíly pouze na webu, nikoli v místním PDF. Odkazované externí datasety, `Datíčka.xls`, videa, QR odkazy, online aplikace, originály studií a navazující části knih nejsou automaticky pokryty inventářem. |
| Nové inferenční podklady | P06: číselné p-hodnoty a zobecnění NHST; P07: rozdělení průměru versus t-statistiky, SE, bootstrap, interpretace intervalů a vzorce rozptylu; C05: modely, argumenty kvantilových funkcí a chybějící simulační sešity. Před použitím vyřešit konkrétní nálezy v kartách. Rozsah a pojetí kapitoly 6 určuje [R28](../rozhodnuti/kapitola-06.md#r28-rozsah-kapitoly-6); U01 má v kap. 4 nesoulad kritických hodnot a β (karta U01). Kapitola 6 byla napsána 2026-10-12; nesouhlasné hodnoty se do ní nepřevzaly. |
| Parkovací studie | Souhrny Rubacka a Juienga (1997) jsou známy jen z U01 s. 86; původní článek není v `sources/`. Bibliografický záznam (Crossref) a uspořádání podle shrnutí článku byly ověřeny 2026-10-12; plný text čten nebyl. Kapitola 6 proto čísla uvádí „podle Howella“ a rozdíl z pozorovací části studie nevykládá jako prokázaný účinek čekajícího řidiče. |
| Odborné ověření | Před použitím konkrétního příkladu nezávisle ověřit všechny vstupy, výpočty a řešení; před převzetím empirického tvrzení ověřit původní zdroj a relevantní současné poznatky. |

### Aktualizace inventáře — 2026-10-12

Na žádost autora doplněno pět nových souborů, vyřazeny dva odstraněné výřezy a převedeny všechny jejich aktivní místní odkazy do celé knihy. Ověřeny aktuální cesty, rozsahy a SHA-256 proti inventáři, zachována ID D08/D09 a jejich historie. Záznam neznamená schválení dalších kapitol ani úplnou odbornou revizi podkladů. Původní soubory, studentské kapitoly a bibliografie se neměnily. Omezení neúspěšného exportu DOCX a neprovedených kontrol jsou u C05; web se při této dokumentační změně nerenderoval.

### Záznam prvního průzkumu a údržba

Inventura zahrnula všechny soubory ve všech aktuálních podsložkách. Ověřeny byly místní cesty, rozsahy souborů a otisky. Původní podklady nebyly upravovány. Pomocné textové extrakce, OCR, obrazy stran a exporty snímků zůstávají v ignorovaném `tmp/`, nejsou součástí mapy ani veřejného repozitáře.

Při aktualizaci karty zachovej ID; doplň datum, verzi souboru, přesné nově prostudované části, způsob ověření a zbývající mezery. Nový obsahový nález zapisuj k dotčenému zdroji; pouze schválenou změnu výkladu promítni také do osnovy či rozhodnutí. Při výměně vydání knihy zkontroluj všechny odkazované stránky, nikoli pouze první z nich.

### Doplnění kontroly podkladů kapitoly 5 — 2026-10-12

Při revizi znovu přečteny relevantní citované pasáže Howella (zejména
s. 108–112, 119, 121–128), Navarra (373–377), Sahua (64–69), Russa (64),
OpenIntro (95–96), Barona (121–123 a 149–152) a Uttsové (77–78).
V originálním obraze navíc prohlédnuty Howell s. 122 a 128, Sahu s. 64
a 69, OpenIntro s. 95, všechny uvedené strany Barona a Uttsové.
Výpočty kapitoly byly ověřeny nezávisle; u Howellova výsledku 0,513
(s. 122) kapitola správně zaokrouhluje 95/185 na 0,514.
Původní experimentální studie nebyly znovu ověřeny. Identita Baronova
vydání v této dřívější kontrole vycházela z externích údajů D08; pozdější
inventura téhož dne ji doplňuje přímo z monografie [U12](U12-baron.md#u12).
U C03 znovu ověřeno textové zadání X3_31 (100 otázek ano–ne, hranice 65);
kapitola na rozdíl od původního zadání rozlišuje přesný binomický model
a normální aproximaci. Nová typografická revize původního DOCX neproběhla.

### Kontrola podkladů při přípravě kapitoly 6 — 2026-10-12

Na žádost autora o projednání kapitoly o výběrovém rozdělení a principu testování hypotéz byl aktuální obsah `sources/` porovnán s inventářem: 33 souborů, žádný nový ani chybějící. U dvanácti relevantních souborů (U01–U06, U08, U11, P06, P07, C05 a D11) byl znovu ověřen prefix SHA-256, beze změny.

Rozsah nového čtení a nálezy jsou v kartách U01, U03, U04, U05, U08, U11, P06, P07 a C05. Čteno bylo v textové extrakci; v obraze jen U01 s. 95–96. Ve stavu mapy obsahu zůstávají U02 kap. 4–6, U06 kap. 7–8, U07 kap. 3–4, U09 kap. 7–8, U10 kap. 9 a 12, U03 kap. 6 a zbytek U08 kap. 10–11. D07 a D11 nebyly nově čteny; návrh se opírá o jejich karty. Vyhledání klíčových slov v U12 (PDF 150–175) nenašlo pasáž o vlivu velikosti výběru.

Schválený rozsah a pojetí kapitoly určují [R28](../rozhodnuti/kapitola-06.md#r28-rozsah-kapitoly-6)–[R30](../rozhodnuti/kapitola-06.md#r30-terminologie-kapitoly-6) a [plán v osnově](../kapitoly/plan-pokracovani.md#plan-dalsi-kapitoly). Tento záznam není odbornou revizí podkladů. Originály v `sources/` se neměnily a do složky se nic nepřidalo.

<a id="pouziti-kapitola-06"></a>

### Použití podkladů při tvorbě kapitoly 6 — 2026-10-12

Kapitola 6 byla napsána podle [R28](../rozhodnuti/kapitola-06.md#r28-rozsah-kapitoly-6)–[R30](../rozhodnuti/kapitola-06.md#r30-terminologie-kapitoly-6); skutečný obsah mapuje [karta v osnově](../kapitoly/06-vyberove-rozdeleni-testovani.md#mapa-kapitola-06). Použití konkrétních pasáží je zapsáno v kartách U01, P06, D07 a D11; u U11 je doplněno potvrzení nálezu v obraze. Ostatní podklady z přípravy sloužily jako opora pojetí, nikoli jako zdroj formulací nebo dat:

- **U04 (OpenIntro), s. 171:** citováno k tvrzení, že výběrové rozdělení ve skutečném výzkumu přímo nepozorujeme. Čteno v textové extrakci.
- **U08 (Navarro), oddíl 11.1:** citováno k rozlišení výzkumné a statistické hypotézy. Lokátorem je oddíl, protože přesné strany nebyly ověřeny.
- **C05, X5_02 a X5_05:** námět cvičení 5 (průměr devíti IQ-skórů nad 105); zadání i řešení jsou nově napsány a přepočteny. Mincovní úloha X5_09 se nepřebírá; příklad mincí cituje Wainera.
- **U03, U05, P07:** bez citace a bez převzatých příkladů.

Tři citované zdroje nejsou v `sources/` a nemají vlastní kartu:

| Zdroj | Co bylo ověřeno | Použití v kapitole a omezení |
|---|---|---|
| Ruback, R. B., a Juieng, D. (1997). *Territorial defense in parking lots: Retaliation against waiting drivers.* *Journal of Applied Social Psychology, 27*(9), 821–834. DOI 10.1111/j.1559-1816.1997.tb00661.x | Bibliografický záznam v metadatech Crossref; uspořádání tří studií podle shrnutí článku. | Původ průběžného příkladu, výklad chování jako hájení teritoria a zmínka o experimentu autorů. Plný text čten nebyl; čísla příkladu jsou z Howella (s. 86). |
| Wasserstein, R. L., a Lazar, N. A. (2016). *The ASA statement on p-values: Context, process, and purpose.* *The American Statistician, 70*(2), 129–133. DOI 10.1080/00031305.2016.1154108 | Bibliografický záznam v metadatech Crossref; znění šesti zásad v oficiálním PDF prohlášení. | Zásada 2 (p-hodnota není pravděpodobnost hypotézy ani toho, že výsledek vznikl náhodou), zásada 3 (závěr se nemá opírat jen o překročení hranice) a zásada 4 (úplné uvádění provedených analýz). Doprovodný komentář a diskusní příspěvky čteny nebyly. |
| Simmons, J. P., Nelson, L. D., a Simonsohn, U. (2011). *False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant.* *Psychological Science, 22*(11), 1359–1366. DOI 10.1177/0956797611417632 | Jen bibliografický záznam v metadatech Crossref. | Jedna věta: rozhodnutí přizpůsobená výsledku zvyšují pravděpodobnost chyby I. druhu nad uvedenou hladinu. Plný text nebyl při tvorbě kapitoly čten; tvrzení odpovídá názvu a obecně známému obsahu článku a před případným rozšířením výkladu je třeba je ověřit v textu. Konkrétní čísla z článku se neuvádějí. |

Originály v `sources/` se neměnily a do složky se nic nepřidalo.

<a id="kontrola-dokumentace-2026-10-16"></a>

## 2026-10-16 — Bibliografická kontrola online dokumentace

Kontrola identifikace, dat a hranic dokumentačních celků pro [R42](../rozhodnuti/spolecne-konvence.md#r42-citace-dokumentace), nikoli nové odborné ověření celého jejich obsahu.

- [NIST e-Handbook](https://www.itl.nist.gov/div898/handbook/index2.htm):
  úvod uvádí významnou revizi duben 2012 a Last updated 04/27/2022;
  dle dohody citujeme celek datem 2022-04-27 a DOI 10.18434/M32189.
  Nejde o tvrzení, že všechny jednotlivé oddíly byly změněny v roce 2022.
- [Microsoft Excel](https://support.microsoft.com/cs-cz/excel/):
  ověřen název Nápověda a výuka pro Excel a vymezení celku. Datum
  obsahové revize není uvedeno; rok 2026 je autorem schválené označení
  používané průběžné dokumentace. Přesný den aktualizace se nedoplňuje.
- [R-devel](https://stat.ethz.ch/R-manual/R-devel/doc/html/index.html):
  ověřen dokumentační rozcestník Statistical Data Analysis; stávající
  odkazy míří do společné dokumentace base/stats. [Adresář](https://stat.ethz.ch/R-manual/R-devel/)
  uvádí změny v roce 2026. Rok 2026 dle dohody, verze označena R-devel;
  nejde o archivovanou stabilní verzi ani důkaz data změny každého hesla.
- [SciPy 1.18.0](https://docs.scipy.org/doc/scipy-1.18.0/):
  ověřeno Date: June 19, 2026, Version: 1.18.0. Bibliografie i konkrétní
  odkazy směřují na tuto verzi namísto proměnlivého rozcestníku. Stránky
  percentileofscore a winsorize této verze vracejí HTTP 200; ověřena
  jejich dostupnost a titulky, nikoli nově celý odborný obsah.
- [Shannon Diversity Index](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/shannon.htm):
  samostatná dokumentace Dataplot, mimo e-Handbook; Last updated 10/07/2016.
  Zachována položka nistShannon s datem 2016-10-07.

U průběžných celků datum přístupu 2026-10-16. Odkazy konkrétních částí
byly převzaty ze stávající bibliografie; změna jejich umístění nedokládá
nové prostudování všech stránek ani nezávislé ověření jejich tvrzení.

<a id="inventura-2026-10-17"></a>

## 2026-10-17 — McElreath, nové přednášky a soubory procvičování

Na žádost autora doplněna mapa nových podkladů. Inventura zahrnula všech
**44 souborů** v `sources/` včetně podsložek a porovnání SHA-256 se starším
inventářem: **11 nových souborů**, **1 obsahově změněný soubor** (P04)
a **1 přesunutý soubor se stejným otiskem** (C04). Z původních 33 souborů
má 32 nezměněný obsah; žádný z nich nechybí. Starší odstraněné výřezy D08/D09
zůstávají mimo inventář podle záznamu z 2026-10-12.

Nové karty:

- [U13 — McElreath](U13-mcelreath.md#u13): druhé vydání z roku 2020,
  identita podle titulní a nakladatelské strany, mapa všech 17 kapitol
  a vybrané pododdíly. Ověřeny začátky kapitol a převod tištěné/PDF stránky;
  čteny předmluvy a vybrané pasáže o konstrukci modelu, nikoli celá kniha.
- [P08](P08-prumery.md#p08) a [P09](P09-nezavisly-ttest.md#p09): porovnávání
  průměrů, intervaly a velikosti účinku.
- [P10](P10-korelace-stps.md#p10) a [P11](P11-korelace-psyb1170.md#p11):
  kovariance, korelace, grafická interpretace a různé koeficienty.
- [P12](P12-kategorialni-data.md#p12) a [P13](P13-chikvadrat-neparametricke.md#p13):
  kategoriální data, chí-kvadrát, párová data a dílčí neparametrické metody.
- [C06](C06-ulohy-tyden-5.md#c06), [C07](C07-ulohy-tyden-8.md#c07),
  [C08](C08-ulohy-tyden-9.md#c08), [C09](C09-ulohy-tyden-12.md#c09):
  soubory týdnů 5, 8, 9 a 12, mapované podle původních ID zadání a řešení,
  nikoli podle stránkování nebo přečíslovaných úloh.

**Rozsah kontroly prezentací:** extrahován text a dostupné poznámky;
v PowerPointu exportovány všechny snímky P08–P13 a nové verze P04,
prohlédnuty všechny jejich obrazové přehledy včetně skrytých snímků.
Vybrané problematické vzorce zkontrolovány ve větší velikosti.
Nejde o otestování animací, vložených interaktivních objektů ani všech
externích odkazů. Konkrétní lokátory nálezů a rozsah nezávislého přepočtu
jsou pouze v příslušných kartách.

**Rozsah kontroly DOCX:** zmapována zadání i místní řešení podle textu
a tabulek z OOXML, podrobněji přečteny vybrané pasáže uvedené v kartách.
Export pouze pro čtení ve Wordu se zablokoval; vlastní automatizační
instance byla ukončena bez změny originálů. Úplné vykreslení, stránkování
a kontrola všech vložených grafů a obrázků **nejsou dokončeny**. Rozpory
z textu jsou proto označeny k potvrzení v originálním vykreslení; tam,
kde proběhl nezávislý přepočet, je oddělen od tohoto vizuálního omezení.
Externí řešení C7/C10 a jejich původní vydání nejsou ověřena.

**Nezávislé kontroly:** vybrané mezikroky, interval rozdílu průměrů,
kappa, korelace a kontingenční tabulka přepočteny v čisté relaci R 4.5.1.
Karty odkazují také na přečtené příslušné oddíly NIST a dokumentace
R a effectsize. Nebyl přepočten celý soubor řešení ani vyzkoušeny české
vzorce v Excelu. Původní empirické studie, historická tvrzení a úplný
kód McElreathovy knihy nebyly nezávisle ověřeny.

**Údržba stávajících karet:** [P04](P04-normalni-rozdeleni.md#p04) zachovává
historický nález, ale odděluje autorovu částečnou opravu sn. 21 od
přetrvávajících problémů. [C04](C04-seminar-4.md#c04) má opravenou cestu
do `sources/starší přednášky/`; stejné ID a původní historie zůstávají.
Tematický rozcestník nově rozlišuje korelace, kategoriální data, porovnávání
průměrů a bayesovské modelování. Nejde o schválení nových kapitol,
terminologie či změny hlavního didaktického zdroje. Originály, extrakce
a obrazové exporty nebyly přidány do veřejné dokumentace.


<a id="priprava-07-20261017"></a>

## Čtení pro návrh kapitoly 7 — 2026-10-17

Úkol: po souhlasu autora se zaměřením na odhad průměru, intervaly spolehlivosti a jednovýběrový t-test připravit podrobný návrh k projednání. Studentská kapitola nevznikla; níže se eviduje čtení a ověřování, nikoli schválení podrobného rozsahu, nových termínů nebo značení.

Inventář ověřen proti všem 44 místním souborům: cesty, počty a všechny 16místné prefixy SHA-256 souhlasí. Žádný nový nebo změněný soubor. Při výběru byly zohledněny všechny skupiny podkladů v tematickém rozcestníku; ostatní učebnice a mimotematické zdroje nebyly nově podrobně přečteny.

Nové čtení a přesné hranice: [Howell](U01-howell.md#priprava-07-20261017), [Cumming](U03-cumming.md#priprava-07-20261017), [OpenIntro](U04-openintro.md#priprava-07-20261017), [Dostál](U05-dostal.md#priprava-07-20261017), [intervalová prezentace](P07-usuzovani-intervaly.md#priprava-07-20261017), [prezentace průměrů](P08-prumery.md#priprava-07-20261017), [úlohy týdne 4](C05-ulohy-tyden-4.md#priprava-07-20261017) a [výběr úloh týdne 9](C08-ulohy-tyden-9.md#priprava-07-20261017). P09 byl pro hranici vůči porovnávání skupin posouzen podle aktuální karty, nikoli novým úplným čtením.

Nezávislá odborná kontrola vztahů a četnostního pokrytí: [NIST, Confidence Limits for the Mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), přístup 2026-10-17. České názvy a argumenty ověřeny také v dokumentaci Microsoftu: [T.INV](https://support.microsoft.com/cs-cz/excel/functions/t-inv-function), [T.DIST](https://support.microsoft.com/cs-cz/excel/functions/t-dist-function), [T.DIST.2T](https://support.microsoft.com/cs-cz/excel/functions/t-dist-2t-function), [T.INV.2T](https://support.microsoft.com/cs-cz/excel/functions/t-inv-2t-function).

V čisté relaci R 4.5.1 přepočteny vybrané souhrny a příklady vymezené v kartách. U vlastní návrhové varianty pozornosti m = 46, s = 10, n = 25 vychází s_m = 2, t = −2, 24 stupňů volnosti, 95% interval (41,87220288; 50,12779712), oboustranná p-hodnota 0,05693985 a levostranná 0,02846992. Varianta s výběrovou s = 10 je nově navržený modelový vstup, nikoli údaj dodatečně nalezený v kapitole 6. Při použití násobku 1,96 místo t-kvantilu má interval m ± 1,96 s_m za nezávislého normálního modelu a n = 10 pokrytí přibližně 91,835 %, nikoli 95 % (kontrola přes t-rozdělení, nikoli simulací).

Šest vzorců pro návrhový příklad skutečně spuštěno přes FormulaLocal v samostatné skryté instanci českého desktopového Excelu: T.INV(0,975;24), T.DIST(-2;24;PRAVDA), T.DIST.2T(ABS(-2);24), T.INV.2T(0,05;24) a obě meze 46 ± T.INV(0,975;24)*10/ODMOCNINA(25). Výsledky souhlasí s R. Pomocný sešit uzavřen bez uložení; studentský sešit nebyl vytvořen. Nejde o validaci budoucího generátoru nebo všech funkcí.

Původní soubory, studentský text a terminologické registry se nezměnily. Úplná obrazová kontrola všech zdrojů, originální empirické studie, externí simulace a zbývající výpočty nejsou doloženy tímto záznamem. Výřezy a extrakce zůstávají pouze v ignorovaném tmp/, nejsou určeny k publikaci.

<a id="pouziti-kapitola-07"></a>

## Použití podkladů při tvorbě kapitoly 7 — 2026-10-17

Kapitola 7 vznikla podle [R44](../rozhodnuti/kapitola-07.md#r44-rozsah-kapitoly-7)–[R46](../rozhodnuti/kapitola-07.md#r46-terminologie-kapitoly-7). Použití podkladů:

- [U01](U01-howell.md#u01): Gosset a t-rozdělení (s. 185), prohlídka dat PDI (s. 186–188), souhrny PDI a výklad nečekaného směru (s. 188), normy jako pevná hodnota jen u velkých normativních výběrů (s. 195). Howellova bayesovsky znějící formulace konkrétního intervalu (s. 194) a kvantily podle horního chvostu převzaty nebyly. Pasáže s. 188 a 195 ověřeny v textu PDF při psaní.
- [U03](U03-cumming.md#u03): myšlenka pásma zanedbatelných hodnot (s. 151–152) a opakovaných intervalů (kap. 5); bez převzetí obrázků a metafor.
- [E02](E02-lakens-2017.md#e02-lakens-2017) a [E03](E03-lakens-2018.md#e03-lakens-2018): hypotézy testu ekvivalence, TOST, 90% interval (pozn. 2), reportování větší p-hodnoty, zdůvodnění hranic, volba hranic předem, čtyři kombinace výsledků. Plný text z Europe PMC (E02) a indexu scite (E03), přístup 2026-10-17.
- Nově citovaná původní studie Nurcomba et al. (1984) se uvádí jen jako původ souhrnů převzatých od Howella; metadata ověřena v Crossref (DOI 10.1016/S0002-7138(09)60511-2), článek nebyl čten.
- [P07](P07-usuzovani-intervaly.md#p07), [P08](P08-prumery.md#p08), [C05](C05-ulohy-tyden-4.md#c05) a [C08](C08-ulohy-tyden-9.md#c08) sloužily k pochopení priorit autora a jako náměty cvičení (vlivy na šířku, výklad 95 %, kvantily, známá a neznámá σ). Žádná úloha ani číselný příklad z nich převzat nebyl; nálezy evidované v kartách (t-rozdělení průměru, koeficient 2,4, hranice n > 30) se do textu nedostaly.

<a id="field-2026-10-18"></a>

## Doplnění Fielda, van Doorna a Wagenmakerse — 2026-10-18

Na žádost autora doplněn nový soubor `sources/učebnice/field.pdf` jako
[U14](U14-field.md#u14). Aktuální inventář má 45 souborů; cesty a všech
44 dosavadních prefixů SHA-256 ověřeny proti místním originálům, bez změny.
Jediný přírůstek je nová učebnice. Starší ID a datované záznamy zachovány.

Karta U14 obsahuje ověřenou bibliografickou identitu, místní rozsah a otisk,
mapu všech 17 kapitol, vybrané tematické lokátory a přesně vymezené čtení,
obrazovou kontrolu a neověřené části. Podrobnosti a upozornění pro použití
jsou pouze [v kartě](U14-field.md#u14-overeni). Tematický rozcestník doplněn
u metodologie, popisu dat, grafů, inference, předpokladů a navazujících metod.
Jde o nabídku podkladu, nikoli o doklad použití ve studentských kapitolách,
změnu hlavního zdroje nebo schválení výuky JASP.

Originál a pomocné textové i obrazové výstupy zůstávají neveřejné;
studentům se nic nového nepublikuje. Kontrola ostatních 44 souborů byla
inventární, nikoli novým odborným čtením.

<a id="wilcox-2026-10-30"></a>

## Doplnění Wilcoxe — 2026-10-30

Na žádost autora doplněn nový soubor `sources/učebnice/wilcox.pdf` jako
[U15](U15-wilcox.md#u15). Aktuální inventář má 46 souborů; cesty a všech
45 dosavadních prefixů SHA-256 ověřeny proti místním originálům, bez změny.
Jediný přírůstek je nová učebnice. Starší ID a datované záznamy zachovány.

Karta U15 obsahuje bibliografickou identitu ověřenou na titulní straně,
tiráži a stránce nakladatele, místní rozsah a otisk, mapu všech 15 kapitol
a příloh, tematické lokátory ověřené v textu a přesně vymezené čtení.
Upozornění pro použití (R místo Excelu, Wilcoxovo MAD vs. projektové MedAD
a MeanAD, meze CLT a t při nenormalitě, vyhraněné stanovisko k robustním
metodám) jsou pouze [v kartě](U15-wilcox.md#u15-overeni). Tematický
rozcestník doplněn u popisných statistik, normálního modelu, výběrových
rozdělení, testování, intervalů, bootstrapu, porovnání průměrů, korelace,
kategoriálních dat a navazujících metod. Jde o nabídku podkladu, nikoli
o doklad použití ve studentských kapitolách, změnu hlavního zdroje nebo
schválení robustních metod jako učiva.

Originál a pomocné textové i obrazové výstupy zůstávají neveřejné;
studentům se nic nového nepublikuje. Kontrola ostatních 45 souborů byla
inventární, nikoli novým odborným čtením.

<a id="billiet-2026-10-31"></a>

## Doplnění Billieta — 2026-10-31

Na žádost autora doplněn nový soubor `sources/ostatní zdroje/measurement.pdf`
jako [D12](D12-billiet.md#d12) (Billiet, 2016, kapitola 14 sborníku
*The SAGE Handbook of Survey Methodology*). Aktuální inventář má 47 souborů;
cesty a všech 46 dosavadních prefixů SHA-256 ověřeny proti místním
originálům, bez změny. Jediný přírůstek je tato kapitola. Starší ID
a datované záznamy zachovány.

Karta D12 obsahuje identitu ověřenou v PDF a záznamu Crossref (DOI), místní
rozsah, otisk, převod tištěných stran na stránky PDF, mapu všech oddílů
a nálezy (rozpor N a roku ESS mezi textem a tab. 14.1 ověřen v obraze strany,
chybné údaje v literatuře). Celý text přečten z textové vrstvy; citovaná
primární literatura a data ESS nebyla ověřována. Tematický rozcestník doplněn
u řádku o výzkumné otázce a měření, karta kapitoly 1 získala tematický
odkaz. Jde o nabídku podkladu, nikoli o doklad použití ve studentské kapitole
ani o schválení latentních proměnných, CFA či invariance měření jako učiva.

Originál a pomocné textové i obrazové výstupy zůstávají neveřejné;
studentům se nic nového nepublikuje. Kontrola ostatních 46 souborů byla
inventární, nikoli novým odborným čtením.

<a id="lakens-kline-2026-10-31"></a>

## Doplnění Lakense a Klina — 2026-10-31

Na žádost autora doplněny dva nové soubory: `sources/učebnice/lakens.pdf`
jako [U16](U16-lakens-kniha.md#u16) (Lakens, *Improving Your Statistical
Inferences*, verze 1.6.3 z 13. 6. 2026) a `sources/ostatní zdroje/significance_testing.pdf`
jako [D13](D13-kline.md#d13) (Topic Box 2.1 z 5. vydání Klinovy knihy
*Principles and Practice of Structural Equation Modeling*, s. 21–23).
Aktuální inventář má 49 souborů; cesty a všech 47 dosavadních prefixů
SHA-256 ověřeny proti místním originálům, bez změny. Starší ID a datované
záznamy zachovány.

Karta U16 obsahuje identitu podle obálky, předmluvy a Change Logu, místní
rozsah a otisk, mapu všech 17 kapitol a tematické lokátory ověřené v textu
(převod PDF = s. + 10). Přečteny byly předmluva, Change Log, úvod kap. 1,
části §1.7 a §7.2–7.3; ostatní kapitoly jsou jen zmapovány. Zjištěno, že
DOI v autorově doporučené citaci odpovídá podle Zenoda verzi 1.0.0 z roku
2022, nikoli místní verzi; rok případné citace zůstává otevřený podle R42.
Karta D13 obsahuje identitu ověřenou v PDF a na stránce nakladatele,
lokátory celého boxu a nálezy (dva překlepy v originálu, zjednodušené
shrnutí citovaných průzkumů); všechny tři strany byly prohlédnuty jako obraz.
Citovaná primární literatura nebyla čtena ani ověřována.

Tematický rozcestník doplněn u testování, intervalů a navazujících metod;
karty kapitol 6 a 7 získaly tematické odkazy. Jde o nabídku podkladů, nikoli
o doklad použití ve studentských kapitolách, schválení anglických názvů
omylů jako termínů ani rozšíření rozsahu o plánování velikosti výběru,
sekvenční analýzy či p-hacking.

Originály a pomocné textové i obrazové výstupy zůstávají neveřejné;
studentům se nic nového nepublikuje. Kontrola ostatních 47 souborů byla
inventární, nikoli novým odborným čtením.

<a id="priprava-08-20261101"></a>

## Čtení pro návrh kapitoly 8 — 2026-11-01

Úkol: navrhnout obsah kapitoly 8 (porovnání dvou průměrů). Rozsah schválil autor jako [R59](../rozhodnuti/kapitola-08.md#r59-rozsah-kapitoly-8)–[R61](../rozhodnuti/kapitola-08.md#r61-terminologie-kapitoly-8); studentská kapitola zatím nevznikla. Záznam eviduje čtení a ověřování při návrhu, nikoli použití v textu.

**Inventář:** všech 49 souborů v `sources/` porovnáno s inventářem; cesty a všech 49 prefixů SHA-256 souhlasí, žádný nový ani změněný soubor. Dva prefixy odstraněných Baronových výřezů zůstávají jen v poznámce o nahrazených souborech.

**Vlastní čtení (Claude):** [Howell](U01-howell.md#priprava-08-20261101) §7.4–7.6, s. 197–221 (PDF 221–245), v textové extrakci `pdftotext -layout`; obrazy stran nebyly prohlédnuty.

**Čtení doložené autorem** (při připomínkách k návrhu, bez nového ověření v tomto záznamu): Cumming a Calin-Jageman s. 176–178 a 213–215 ([U03](U03-cumming.md#priprava-08-20261101)); Wilcox §7.1, §7.3 a §8.1, přečteny s. 251–253, 257–258 a 319–320 ([U15](U15-wilcox.md#priprava-08-20261101)); nález záměny hodnot před a po ve sn. 30 [P08](P08-prumery.md#priprava-08-20261101); interval sn. 25 [P09](P09-nezavisly-ttest.md#priprava-08-20261101) a náměty [C08](C08-ulohy-tyden-9.md#priprava-08-20261101) X11_18–21.

**Nezávislé výpočty** (R 4.5.1, skript ve scratchpadu, mimo repozitář):

- Parkovací studie ze souhrnů Howella (s. 86) bez známé σ, s₁ = s₂ = 14,6 s, n₁ = n₂ = 100: odhad směrodatné chyby rozdílu 2,06475 s, t = 3,3321, 198 stupňů volnosti, oboustranná *p*-hodnota 0,00103, 95% interval (2,8083; 10,9517) s, d = 0,4712.
- Anorexie, tab. 7.3 (17 dvojic, přepis z extrakce; znaménka rozdílů v extrakci chybí, rozdíly proto přepočteny z hodnot před a po): m_D = 7,2647 lb, s_D = 7,1574 lb, t = 4,1849, *p* = 0,00070, 95% interval (3,5847; 10,9447) lb; Howellovo (3,57; 10,95) je zaokrouhlením mezivýsledků. V kilogramech (1 lb = 0,45359237 kg, převod nezaokrouhlených hodnot): průměr před 37,7522 kg, po 41,0474 kg, m_D = 3,2952 kg, s_D = 3,2466 kg, interval (1,6260; 4,9644) kg; t a d se směrodatnou odchylkou před terapií (1,4481) se nemění. Průměry 37,75 a 41,05 odpovídají sn. 32 prezentace P08, která tedy pracuje s týmiž daty v kilogramech.
- Hrozba stereotypu (Howellovy konstruované souhrny, s. 215–216): klasický test t = 2,3667, 21 stupňů volnosti, *p* = 0,0276; Welchův t = 2,3618, 20,617 stupně volnosti, *p* = 0,0281; d = 0,9879.
- P09 sn. 11–16 (souhrny n = 39 a 42): klasický 95% interval (−1,633; 3,233), shodně s kartou P09 a s autorovým přepočtem.

**Neověřeno:** obrazy tabulek 7.3, 7.6 a 7.7 a s. 200 v originálu (požadováno před psaním); původní studie Everitta, Aronsona et al. a Ruback a Juieng; Gelman a Stern (2006) — dosud nečteno; chování Excelu s neceločíselnými stupni volnosti v tomto záznamu znovu nespuštěno (autor uvádí výsledek dřívější kontroly). Původní soubory se nezměnily.

<a id="pouziti-kapitola-08"></a>

## Použití podkladů při tvorbě kapitoly 8 — 2026-11-01

Kapitola 8 vznikla podle [R59](../rozhodnuti/kapitola-08.md#r59-rozsah-kapitoly-8)–[R61](../rozhodnuti/kapitola-08.md#r61-terminologie-kapitoly-8). Použití podkladů:

- [U01](U01-howell.md#priprava-08-20261101): pořadí párový test → nezávislé výběry → nestejné rozptyly; souhrny parkovací studie (s. 86); anorexie (tab. 7.3, s. 198–201) jen jako souhrny přepočtené na kg, s poučením o kontrolní skupině (s. 200); d u párových dat a varianta s průměrem směrodatných odchylek (s. 203–204); d se společnou směrodatnou odchylkou a volba jedné skupiny při rozdílných rozptylech (s. 213); nejednotné názvy d a g (s. 203, 213); Cohenova pásma (s. 214, jen nepovinně); doporučení oddělených rozptylů, opačná šikmost a rozptyly jako zjištění (s. 219–220); hrozba stereotypu (s. 215–217) jen ve cvičení 5. Howellova bayesovsky znějící formulace intervalu (s. 212) a příklad Adamse et al. převzaty nebyly. Citované strany čteny v textové extrakci.
- [E05](E05-gelman-stern.md#e05-gelman-stern): příklad 25 ± 10 a 10 ± 10 (s. 328).
- [U03](U03-cumming.md#priprava-08-20261101) a [U15](U15-wilcox.md#priprava-08-20261101): kontrolní opora podle autorova čtení; v kapitole necitovány.
- [P08](P08-prumery.md#priprava-08-20261101), [P09](P09-nezavisly-ttest.md#priprava-08-20261101) a [C08](C08-ulohy-tyden-9.md#priprava-08-20261101): pochopení priorit (párový test, změny ve skupinách, interval a velikost účinku, volba jednotky analýzy); žádná úloha ani číselný příklad převzat nebyl.
- Hedgesova korekce $1-3/(4v-1)$ v nepovinném bloku je uvedena bez citace původní práce; vzorec ověřen jen výpočtem příkladů, ne proti primárnímu zdroji.

## Odborná revize kapitoly 8 — 2026-11-01

Kontrola Howella: s. 86, 198–201, 203–205 a 213–220, tabulky 7.3 a 7.7 také v obrazu; přepočet 17 dvojic hmotností souhlasí s kapitolou. Dále kontrolní pasáže Cumminga a Calin-Jagemana s. 176–178 a 213–215 (textová extrakce), [Wilcox](U15-wilcox.md#revize-08-20261101) a nově [Lakens (2013)](E06-lakens-2013.md#e06-lakens-2013). Příklad Gelmana a Sterna na s. 328 a dokumentace Microsoftu byly porovnány s výkladem a skutečným během Excelu. Výklad byl upřesněn v mezích R59; původní studie, doplňkové sešity zdrojů a jejich celé výklady nebyly reprodukovány. Výsledky technických kontrol a implementace patří do [historie práce](../../quarto/README.md#revize-kapitoly-8).

<a id="wilcox-kapitola-07-20261109"></a>

## Revize kapitoly 7 podle autorových připomínek — 2026-11-09

Přečteny v textové extrakci: Wilcox ([U15](U15-wilcox.md#u15-overeni)) §4.6 a §5.5, s. 111–118 a 162–166; Howell ([U01](U01-howell.md#u01)) s. 186–188 znovu kvůli zdůvodnění oboustranného testu u PDI (intervence u matek poloviny dětí, s. 186; název Bayley Scales of Infant Development); Lakens, *Improving Your Statistical Inferences* ([U16](U16-lakens-kniha.md#u16)), kap. 9, s. 244–245 (test noninferiority) a s. 254 (Minimum Effect Tests), v místním PDF a kotvy kapitoly na webu knihy (přístup 2026-11-09). Ze souboru `prezentace_průměry.pptx` ([P08](P08-prumery.md#p08)) přečten text snímku 20 z XML originálu. Čísla rozšíření o odolnosti jsou z vlastní simulace; přehled shody s Wilcoxem je v kartě U15. Autorovo tvrzení o „více motorických podnětech“ u předčasně narozených dětí nebylo doloženo a do textu se nepřevzalo; zdůvodnění se opírá jen o Howella.


<a id="priprava-09-20261109"></a>

## Čtení pro návrh kapitoly 9 — 2026-11-09

Úkol: navrhnout obsah kapitoly 9 (podíly a kategoriální data). Rozsah schválil autor jako [R68](../rozhodnuti/kapitola-09.md#r68-rozsah-kapitoly-9)–[R70](../rozhodnuti/kapitola-09.md#r70-terminologie-kapitoly-9); studentská kapitola zatím nevznikla. Záznam eviduje čtení a ověřování při návrhu, nikoli použití v textu. Autor výslovně požádal, aby se návrh neopíral jen o Howella.

**Inventář:** všech 49 souborů v `sources/` porovnáno s inventářem; všech 49 prefixů SHA-256 souhlasí, žádný nový ani změněný soubor. Dva prefixy odstraněných Baronových výřezů zůstávají jen v poznámce o nahrazených souborech.

**Vlastní čtení (Claude):**

- [Howell](U01-howell.md#priprava-09-20261109) kap. 6, s. 137–171 (PDF 161–195), v obrazech stran včetně tabulek 6.1–6.13 a cvičení 6.1–6.19.
- [Cumming a Calin-Jageman](U03-cumming.md#priprava-09-20261109) kap. 13, s. 387–409 (PDF 422–444), v textové extrakci `pdftotext -layout`; obrázky nebyly prohlédnuty.
- [OpenIntro](U04-openintro.md#priprava-09-20261109) §6.1.1–6.1.5, s. 208–212 (PDF 208–212), v textové extrakci; zbytek kap. 6 (s. 206–252) jen prohledán podle hesel (společný podíl, podmínky testu χ²).
- [Field, van Doorn a Wagenmakers](U14-field.md#priprava-09-20261109) §16.2–16.5 a §16.7.1–16.7.4, s. 621–625, 630–631 a 636–640 (PDF 654–658, 663–664 a 669–673), v textové extrakci.
- [Wilcox](U15-wilcox.md#priprava-09-20261109) §15.1–15.4, s. 610–622 (PDF 635–647), v textové extrakci.
- [Navarro](U08-navarro.md#priprava-09-20261109) §12.1.3–12.1.5, s. 476–478, v textové extrakci; zbytek kap. 12 jen prohledán podle hesel.
- [P12](P12-kategorialni-data.md#priprava-09-20261109): text všech 53 snímků z XML prezentace; poznámky ani obrazy snímků nebyly znovu prohlédnuty.
- [P13](P13-chikvadrat-neparametricke.md#priprava-09-20261109) a [C09](C09-ulohy-tyden-12.md#priprava-09-20261109) znovu nečteny; využity podle stávajících karet. Russo kap. 12 byla extrahována, ale nečtena.

**Nezávislé výpočty** (R 4.5.1, skripty ve scratchpadu, mimo repozitář):

- Tabulka 200 studentů z kapitoly 5 (40/100 a 30/100): nekorigované χ² = 2,1978 = z², *p* = 0,1382; výchozí `chisq.test` s Yatesovou korekcí 1,7802; Newcombův 95% interval rozdílu (−0,0319; 0,2272); Fisherův test *p* = 0,182; poměr rizik 1,333, poměr šancí 1,556, φ = 0,105. Dvojnásobný výběr: *p* = 0,0360, Newcombův interval (0,0065; 0,1911).
- Wilsonův interval vlastním vzorcem shodný s `prop.test(..., correct = FALSE)`: 10 z 20 (0,2993; 0,7007), 0 z 15 (0; 0,2039); Waldův interval 10 z 20 (0,2809; 0,7191), Clopperův–Pearsonův (0,2720; 0,7280).
- Věk × strategie zvládání stresu (P12 sn. 21–28): χ² = 11,775, 4 stupně volnosti, *p* = 0,0191, Cramérovo V = 0,176; Pearsonova a upravená rezidua; Holmova korekce devíti oboustranných *p*-hodnot upravených reziduí ponechává pod 0,05 jen buňku senioři × řešení problému (0,0266).
- Daniels (2012) podle Fielda (56/140 a 20/117): χ² = 16,057, *p* = 6,1·10⁻⁵, rozdíl 0,2291, Newcombův interval (0,1189; 0,3298), poměr rizik 2,34, poměr šancí 3,233, φ = ±0,250 podle orientace kódování (Pearsonova korelace binárních kódů), Fisherův test *p* = 6,3·10⁻⁵.
- Vyhledávání pomoci (Howell, s. 155): přesný binomický test 12 z 16 *p* = 0,0768, nekorigovaný McNemarův test *p* = 0,0455; podíly 0,583 a 0,694, rozdíl 0,111. Tabulka bez neshodných dvojic: `mcnemar.test` vrací NaN.
- Prozac (Howell, s. 146–147): χ² = 0,3146, *p* = 0,575, Newcombův interval (−0,2328; 0,1283), Fisherův test *p* = 0,650. Ganzfeld (Cumming, tab. 13.1): 106 z 329, Wilsonův interval (0,274; 0,374), jednostranný binomický test proti 0,25 *p* = 0,0019.

**Nálezy** (jejich stav je uveden v příslušných kartách): Howell s. 145 tiskové chyby v mezikrocích (aritmeticky ověřeno), P12 sn. 27 a 40 chybné hodnoty (přepočteno), Field §16.7.1 označuje Pearsonova rezidua za z-skóry (přepočtem vyvráceno), rozpory Fielda s Howellem a Wilcoxem v otázce předpokladů a věrohodnostního poměru (jen přečteno), Wilcoxova poznámka k `chisq.test` (potvrzena: výchozí Yatesova korekce). Odlišné doporučené intervaly pro podíl: OpenIntro Waldův s podmínkou alespoň 10 úspěchů a neúspěchů, Cumming přesnější postup bez vzorce, P12 Agrestiho–Coullův.

**Neověřeno:** dokumentace R (`prop.test`, `binom.test`, `chisq.test`, `fisher.test`) nebyla v tomto záznamu čtena, použito jen chování funkcí; původní studie (Walsh a kol., 2006; Daniels, 2012; Rosa a kol., 1998; aspirinová studie; Bem a Honorton, 1994; Unah a Boger, 2001) a jejich bibliografické údaje; české názvy a chování funkcí CHISQ.TEST, CHISQ.DIST.RT, CHISQ.INV.RT a HYPGEOM.DIST v Excelu. Dílčí přepočet nepotvrzuje ostatní výpočty a tvrzení zdrojů. Původní soubory se nezměnily.

<a id="pouziti-kapitola-09"></a>

## Použití podkladů při tvorbě kapitoly 9 — 2026-11-09

Kapitola 9 vznikla podle [R68](../rozhodnuti/kapitola-09.md#r68-rozsah-kapitoly-9)–[R70](../rozhodnuti/kapitola-09.md#r70-terminologie-kapitoly-9) a [upřesnění R69](../rozhodnuti/kapitola-09.md#r69-upresneni-2026-11-09). Použití podkladů:

- [U01](U01-howell.md#priprava-09-20261109): pořadí výkladu; proč dělíme očekávanou četností (s. 140); kámen–nůžky–papír (s. 142–143) ve cvičení 5; očekávané četnosti ze součinového pravidla (s. 145); Prozac a anorexie (s. 146–147) ve cvičení 4; podmíněnost Fisherova testu (s. 148); malé očekávané četnosti a simulace (s. 151–152); nezávislost pozorování (s. 153); nevýskyty (s. 154); McNemarův test a vyhledávání pomoci (s. 154–155); nesměrovost (s. 156); Berkeley (s. 158–160) v nepovinném rozšíření; aspirin a rizika, šance, retrospektivní studie, φ (s. 160–166); kappa (s. 166–167); cvičení 6.8 a 6.9 jako zdroj cvičení 10 a dvojnásobného výběru. Nový nález: v tab. 6.9 (s. 159) je podíl přijatých žen v oborech B–F uveden jako 28,8 %, z četností vychází 468/1 727 = 27,1 % (aritmeticky ověřeno; v textu uvedeno).
- [U03](U03-cumming.md#priprava-09-20261109): předpoklady intervalu pro podíl a procenta (s. 395–396); ganzfeld v nepovinném rozšíření (s. 390–398); přirozené četnosti, procenta a procentní body, obě rizika (s. 395–396, 404–406); zpráva (s. 408).
- [U04](U04-openintro.md#priprava-09-20261109): kontrolní opora pro Waldův postup a podmínku úspěchů; v kapitole necitován.
- [U08](U08-navarro.md#priprava-09-20261109): odvození v nepovinném rozšíření „proč chí-kvadrát“.
- [U14](U14-field.md#priprava-09-20261109): údaje Danielsové (tab. 16.3, s. 638) jako hlavní příklad měr účinku; nepřesné tvrzení o Pearsonových reziduích převzato nebylo a text výslovně uvádí správné čtení; tvrzení o „bezpředpokladovosti“ je v textu jako častý omyl.
- [U15](U15-wilcox.md#priprava-09-20261109): opora aproximace v rozšíření CLT (s. 610), intervaly kategorií po celkovém testu (s. 612), omezení φ (s. 618).
- [P12](P12-kategorialni-data.md#priprava-09-20261109): příklad věk × strategie zvládání (sn. 21–28) s opravou chyby ve sn. 27 a pochopení priorit; P13 a C09 jen jako náměty.
- Kontrolní opora bez citace ve studentském textu: chování funkcí R `prop.test`, `chisq.test`, `fisher.test`, `binom.test`, `mcnemar.test`; jejich dokumentace čtena nebyla.

Původní studie (Walsh a kol., Danielsová, aspirinová studie, Bem a Honorton, Howell a Huessy, Bickel a kol.) nebyly čteny; text je uvádí podle zprostředkujících učebnic bez samostatných bibliografických záznamů.

<a id="priprava-10-20261109"></a>

## Čtení pro návrh kapitoly 10 — 2026-11-09

Úkol: připravit návrh kapitoly 10. Autor 2026-11-09 zvolil směr „jen korelace“ (Pearsonovo *r* a alternativní koeficienty včetně inference; jednoduchá regrese mimo kapitolu) a požadoval povinné Kendallovo τ. Rozsah zatím schválen není; záznam eviduje čtení a ověřování při návrhu, nikoli použití v textu.

**Inventář:** všech 49 souborů v `sources/` porovnáno s inventářem podle názvu i prefixu SHA-256; žádný nový ani změněný soubor.

**Vlastní čtení (Claude):**

- [Howell](U01-howell.md#priprava-10-20261109) kap. 9 a 10 výběrově, v textové extrakci `pdftotext -layout`; obrázky neprohlédnuty.
- [Cumming a Calin-Jageman](U03-cumming.md#priprava-10-20261109) kap. 11 podstatná část, v textové extrakci.
- [Aron, Aron a Coups](U02-aron.md#priprava-10-20261109) kap. 11 výběrově, v textové extrakci.
- [P10](P10-korelace-stps.md#priprava-10-20261109) a [P11](P11-korelace-psyb1170.md#priprava-10-20261109): text všech snímků z XML.
- [C06](C06-ulohy-tyden-5.md#c06), [C07](C07-ulohy-tyden-8.md#c07) a [E02](E02-lakens-2017.md#e02-lakens-2017) znovu nečteny; využity podle stávajících karet. Oddíl Lakense (2017) o ekvivalenci korelací není v kartě E02 zmapován.

**Nezávislé výpočty** (R 4.5.1, skript ve scratchpadu, mimo repozitář): Howellův stres (*r* = 1,336/(12,492 · 0,202) = 0,529; *t* = 6,39; Fisherův interval 0,377–0,653) a tempo života (5,74/(3,015 · 5,214) = 0,365); Howellova data alkohol × tabák (τ = 0,345, *r*<sub>S</sub> = 0,373, *r* = 0,224, *p* = 0,509; *z* = 1,48 a *p* = 0,139 s nulovou směrodatnou chybou, přesný test *p* = 0,165; *r* bez Severního Irska 0,784); Cumming *r* = 0,4, *N* = 30 (interval 0,046–0,665, *p* = 0,0285) a *r* = 0,38, *N* = 92 (0,190–0,543); příklady P10 a P11 viz karty. Vazba na kapitolu 8: pro hodnoty 2, 4, 6 a 6, 12, 18 je *r* = 1 a směrodatná odchylka rozdílů 4, shodně se vztahem *s*²<sub>D</sub> = *s*²<sub>1</sub> + *s*²<sub>2</sub> − 2*r s*<sub>1</sub>*s*<sub>2</sub>.

**Excel:** v desktopovém českém Excelu skrytou instancí přes COM ověřeny místní názvy a výsledky na pěti dvojicích: CORREL, PEARSON, COVARIANCE.S, RANK.AVG, FISHER, FISHERINV a T.DIST.2T mají stejný místní název; RSQ je v české verzi RKQ. Funkce pro Kendallovo τ ani pro Spearmanův koeficient v Excelu není; ověřeno jen tím, že se návrh opírá o RANK.AVG s CORREL.

**Nevyřešeno:** vzorce směrodatných chyb *r*<sub>S</sub> a τ pro intervaly (P10 sn. 40–41 a 48; Fiellerova aproximace τ použita jen pro orientační srovnání s Howellem), správnost slovních pásem síly *r* a původní empirické studie citované v učebnicích.

**Doplnění téhož dne (sloučení s autorovým plánem):** autor předložil vlastní plán s povinným permutačním testem a percentilovým bootstrapovým intervalem pro *r*<sub>s</sub> a τ<sub>b</sub>. Proto doplněno čtení [Wilcoxe](U15-wilcox.md#priprava-10-20261109) (§5.9, §5.11, §6.5.1, §6.6, §6.9, §7.7) a [Howella](U01-howell.md#priprava-10-20261109) kap. 18, s. 657–665 (PDF 681–689: obecný úvod k převzorkování, bootstrap mediánu, bootstrapový interval pro *r*). Excelová proveditelnost bootstrapu bez maker zatím ověřena nebyla.

<a id="pouziti-kapitola-10"></a>

## Použití podkladů při tvorbě kapitoly 10 — 2026-11-11

Kapitola 10 vznikla podle [R71](../rozhodnuti/kapitola-10.md#r71-rozsah-kapitoly-10)–[R73](../rozhodnuti/kapitola-10.md#r73-terminologie-kapitoly-10) a [upřesnění R71](../rozhodnuti/kapitola-10.md#r71-upresneni-2026-11-09). Použití podkladů:

- [U01](U01-howell.md#priprava-10-20261109): *r* není procento vztahu a obrácení škály (s. 260); dvourozměrné normální rozdělení (s. 273–274); *t*-test *r* = 0 (s. 280–281); Fisherova transformace a interval (s. 284–286); omezení rozsahu a heterogenní podskupiny (s. 291–293, čísla 0,65/0,43 a 0,78/0,60/0,49 jen v kartě, v textu vlastní data); průměrná pořadí a zjednodušený Spearmanův vzorec (s. 314); konkordantní a diskordantní dvojice a výklad τ jako rozdílu pravděpodobností (s. 315–316); bodově biseriální korelace (s. 305–308); bootstrap celých dvojic (s. 659–664). Howellův interval pro τ s nulovou směrodatnou chybou převzat nebyl.
- [U03](U03-cumming.md#priprava-10-20261109): bodový graf a nelinearita (s. 311–313); kvadranty a součiny *z*-skórů (s. 317–319); odlehlý bod 0,89 → 0,26 (s. 319–320); omezení rozsahu (s. 322); data celé populace (s. 327–328); kauzalita (s. 333–334); srovnávací hodnoty, reliabilita a validita, Chan (s. 336–338); dvě nezávislé korelace ve cvičení 18 (s. 338–339).
- [U02](U02-aron.md#priprava-10-20261109): korelační studie vs. korelační koeficient a příklad s náhodným přidělením (s. 512); korelační matice (s. 522). Srovnání korelací přes *r*² převzato nebylo.
- [U15](U15-wilcox.md#priprava-10-20261109): bootstrap není postup bez předpokladů (s. 170); percentilový interval (s. 176–178); co ovlivňuje *r* a ρ = 0 bez nezávislosti (s. 216–219); heteroskedasticita a nezamítnutí (s. 223–224); pokrytí percentilového intervalu pro *r* (s. 227–228); permutační test testuje shodu rozdělení (s. 275).
- [P10](P10-korelace-stps.md#priprava-10-20261109) a [P11](P11-korelace-psyb1170.md#priprava-10-20261109): priority (tři koeficienty, grafy, faktory, Fisherova transformace); nepřevzaty slovní pásma, lineární převod *d* na *r*, kauzální výklad *r*² a oprava *r* přes upravené *r*².
- Vlastní simulace (`scripts/kapitola_10-pokryti.R`, seed 7010, 1 000 výběrů, B = 999 a 499): pokrytí 95% percentilového intervalu pro *r*<sub>s</sub> a τ<sub>b</sub> při ρ −0,5 a −0,8 bylo pro *n* = 30 0,942–0,955, pro *n* = 10 0,961–0,971 s průměrnou šířkou 0,81–1,14; chyba I. druhu permutačního testu 0,055 a 0,057 pro *n* = 30, 0,037 a 0,032 pro *n* = 10. Platí jen pro spojité dvourozměrné normální populace bez shod.
- Kontrolní opora bez citace ve studentském textu: funkce R `cor`, `cor.test`, `rank`, `t.test`, `quantile(type = 7)`; jejich dokumentace čtena nebyla.

Původní studie (Bosco et al., Chan, Gump et al.) nebyly čteny; text je uvádí podle zprostředkujících učebnic. Ruscio (2008) a srovnávací studie ve *Frontiers in Psychology* (2012) nebyly přečteny ani použity.

<a id="algina-keselman-2026-11-14"></a>

## Revize kapitoly 8: nový podklad a ověřené pasáže — 2026-11-14

Autor doplnil do `sources/ostatní zdroje/` článek Alginy a Keselmana (2003); zmapován jako [D14](D14-algina-keselman.md#d14) (17 stran PDF, otisk `93809c9f911b42d9`). Inventář má nyní 50 souborů; ostatní soubory se při této revizi znovu neporovnávaly. Pro revizi kapitoly 8 ([R77](../rozhodnuti/kapitola-08.md#r77-revize-kapitoly-8)) byly dále ověřeny Howell s. 219 a 632 ([U01](U01-howell.md#revize-08-20261114)) a Cumming s. 190 ([U03](U03-cumming.md#revize-08-20261114)). Hledání přibližného vzorce pro interval *d* v podkladech (Howell, Cumming, Lakens, Field) našlo jen Howellův vzorec pro *d* vůči kontrolní skupině; Lakensova kniha (s. 177–178) odkazuje na software, Cumming na esci. Gelmanův a Sternův číselný příklad ([E05](E05-gelman-stern.md#e05-gelman-stern)) byl z kapitoly odstraněn.

<a id="revize-09-20261116"></a>

## Revize kapitoly 9: znaménkový test a tabulka posuzovatelů — 2026-11-16

Při revizi kapitoly 9 podle [R81](../rozhodnuti/kapitola-09.md#r81-revize-kapitoly-9) byly znovu čteny jen pasáže Howella potřebné pro nový výklad: [U01](U01-howell.md#revize-09-20261116), §5.9 (s. 130–131), §18.8 (s. 677–678) a tab. 6.13 (s. 166–167), vše v textové extrakci. Autorova starší prezentace [P13](P13-chikvadrat-neparametricke.md#p13) uvádí znaménkový test na snímcích 41–44 podle obsahové mapy karty; snímky při revizi znovu otevřeny nebyly. Simulovaná *p*-hodnota, přesné pokrytí intervalů, vztah *z*² a chí-kvadrát rozdělení a vzorec φ z četností jsou vlastní výpočty ověřené v `quarto/_verification/check-chapter-09.R`; pro ně nebyl čten ani citován žádný další zdroj. Inventář `sources/` se při revizi neměnil.

<a id="muchinsky-2026-11-20"></a>

## Revize kapitoly 10: korekce na atenuaci a Anscombův kvartet — 2026-11-20

Při revizi kapitoly 10 podle [R84](../rozhodnuti/kapitola-10.md#r84-revize-kapitoly-10) hledala kontrola v textových extrakcích Howella, Cumminga, Wilcoxe, Fielda, Arona, Gravettera, Judda, Privitery, Navarro a Dostála výklad korekce na atenuaci a intervalu BCa. Atenuaci popisuje jen Aron (s. 514–515, [U02](U02-aron.md#revize-10-20261120)), a to bez vzorce; u Judda se slovo *attenuates* týká jen omezení rozsahu. Autor proto doplnil článek Muchinského (1996), zmapovaný jako [D15](D15-muchinsky.md#d15) (14 stran skenu, otisk `2fd28e579f5866bc`, čten v obrazu stran 63–75). Inventář má nyní 51 souborů; ostatní soubory se znovu neporovnávaly. Pro interval BCa žádný podklad v `sources/` vzorec ani výklad neobsahuje (Field jen jmenuje metodu); podrobnější výklad v rozšíření se opírá o standardní konstrukci a je číselně ověřen proti funkci `boot.ci` balíčku `boot`, nikoli proti prostudovanému zdroji. Ruscio (2008) zůstává nepřečten. Data Anscombova kvartetu jsou převzata z balíčku `datasets` ([E07](E07-anscombe-1973.md#e07-anscombe-1973)); článek nebyl čten.

<a id="bonett-2026-11-27"></a>

## Aplikace Test jednoho průměru: nový podklad a externí citace — 2026-11-27

Autor doplnil do `sources/ostatní zdroje/` článek Bonetta (2015); zmapován jako [D16](D16-bonett.md#d16) (11 stran PDF, otisk `9f83044d8cf4b6d9`). Inventář má nyní 53 souborů; ostatní soubory se znovu neporovnávaly. Vzorce 9, 11, 13 a 15 a příklad byly ověřeny na vykreslených stranách a přepočtem v R; dva nálezy (směrodatné odchylky označené jako rozptyly a interval rovnice 15 ve druhém desetinném místě) jsou v kartě. Pro diagnostiku normality aplikace cituje čtyři externí práce, které nebyly čteny v plném znění ([E11](E11-diagnostika-normality.md#e11-diagnostika-normality)); algoritmy převzaty z kódu R a balíčku qqplotr a ověřeny proti nim. Bibliografie ověřena v Crossref a v citacích R.

<a id="jasp-docx-2026-12-07"></a>

## Kapitola 11: autorský text o JASPu — 2026-12-07

Autor doplnil do `sources/ostatní zdroje/` vlastní výukový text „2. Základy práce v JASPu.docx“; zmapován jako [D17](D17-jasp-docx.md#d17) (DOCX, otisk `e1f3445a050c3ac5`). Inventář má nyní 54 souborů; ostatní soubory se znovu neporovnávaly. Přečten celý text a výběrově dva z 22 obrázků. Kapitola 11 z textu přebírá osnovu úvodu, nastavení, práce s proměnnými a popisných statistik; rekódování, skóry, filtry a Likert grafy podle pokynu autora vynechává ([R91](../rozhodnuti/kapitola-11.md#r91-kapitola-11)). Tvrzení o volbách a výstupech se ověřují v nainstalovaném JASP; výsledky ověření jsou v kartě D17.

<a id="interval-d-2026-12-07"></a>

## Kapitola 8: interval pro *d* při nestejných rozptylech — 2026-12-07

Při revizi kapitoly 11 se ukázalo, že přibližný interval pro *d* varianty B v kapitole 8 (Howell, s. 632; (0,29; 1,72)) vylučuje nulu, ačkoli Welchův interval pro rozdíl průměrů ji zahrnuje. Howellův vzorec předpokládá shodné rozptyly ([U01](U01-howell.md#revize-08-20261207)). Hledání vzorce pro *d* se směrodatnou odchylkou jedné skupiny bez tohoto předpokladu: podklady v `sources/` takový vzorec neobsahují (kontrola z 2026-11-14 našla jen Howella). Mimo `sources/` byl nalezen Bonett (2008), jehož text je v placeném přístupu a nebyl čten; vzorec doložen zdrojovým kódem `statpsych::ci.stdmean2` 2.0.0 a Bonettovou učebnicí (2021, s. 57–59) ([E12](E12-bonett-2008.md#e12-bonett-2008)). Volně dostupný článek Alginy, Keselmana a Penfielda (2006) byl uložen do `sources/ostatní zdroje/` a zmapován jako [D18](D18-algina-keselman-penfield.md#d18) (13 stran PDF, otisk `c572dca9de72ffbe`); inventář má nyní 55 souborů, ostatní soubory se znovu neporovnávaly.

**Nezávislé výpočty** (R 4.5.1; skript mimo repozitář, opakovatelné kontroly v `quarto/_verification/check-chapter-08.R`): pro variantu B ($s_1=7{,}97$, $n_1=30$, $s_2=14{,}00$, $n_2=12$, $d=1{,}0038$) Howell SE 0,365, (0,29; 1,72); Howellův vzorec s Welchovým prvním členem a *n* SE 0,554, (−0,08; 2,09); Bonett SE 0,577, (−0,13; 2,13); necentrální interval podle D18 (−0,09; 2,08); Welchův interval rozdílu (−1,22; 17,22). Parkovací studie: Howell 0,1453, Bonett 0,1460, obojí (0,19; 0,76); D18 (0,19; 0,75).

**Simulace pokrytí** (normální data, 20 000 opakování na podmínku, seed 20261207 a 20261208, Monte Carlo chyba asi 0,0015): pro $n_1=30$, $n_2=12$, $\mathrm{σ}_2/\mathrm{σ}_1=1{,}76$ a δ = 0, 0,5, 1 a 2 Howell 0,79–0,84, Welchova obdoba s *n* 0,936–0,941, Bonett 0,945–0,950 a interval D18 0,938–0,943 (pro δ ≤ 1). Při shodných rozptylech ($n_1=30$, $n_2=12$, δ = 1) všechny 0,944–0,951; při $n_1=n_2=10$ a δ = 0–2,4 Howell 0,942–0,947, Bonett 0,960–0,967. Pokles pokrytí s rostoucím *d*, který Algina a Keselman (2003, s. 540–541; [D14](D14-algina-keselman.md#d14)) ukázali pro Birdův interval bez členu $d^2$, se u těchto intervalů neobjevil; kapitola proto tuto citaci u nezávislých skupin vypustila. Simulace nepokrývá nenormální data; pro ně se kapitola opírá o D18 (s. 7, tab. 1 na s. 8).

**Použití:** [nepovinné rozšíření o intervalu pro *d*](../../quarto/kapitola_08.qmd#rozsireni-interval-d), ukázka zprávy, list `Klasicky_test` B22–B24 a [přehled značení](../../quarto/znaceni.qmd#znak-s-d) podle [R92](../rozhodnuti/kapitola-08.md#r92-interval-d-nestejne-rozptyly). Neověřeno: tištěný text Bonetta (2008).

<a id="starsi-testy-2026-12-15"></a>

## Kapitola 12: starší testové otázky — 2026-12-15

Autor doplnil do `sources/příklady k procvičování/` soubor `starsi_testy.txt` s 61 uzavřenými otázkami ze starších zápočtových testů; zmapován jako [C10](C10-starsi-testy.md#c10) (TXT, otisk `73387644db2d7e3f`). Inventář má nyní 56 souborů; ostatní soubory se znovu neporovnávaly. Přečten celý soubor a klíč posouzen proti výkladu knihy; karta uvádí chybný klíč u stupňů volnosti tabulky R × S, druhou platnou možnost u otázky o normálním rozdělení a rozpory s výkladem excesu a pořadí ukazatelů polohy. Otázky jsou skutečné testové otázky, a proto se podle [R94](../rozhodnuti/kapitola-12.md#r94-procvicovani) nepřebírají; čtyři jejich témata posloužila jako námět pro nové otázky kapitoly 12 s vlastním kontextem a zněním ([karta kapitoly 12](../kapitoly/12-procvicovani.md#mapa-kapitola-12)).
