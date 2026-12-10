<a id="mapa-kapitola-11"></a>

# 11. Základy práce s JASP

[Mapa celé knihy](../OSNOVA.md) · [Rozcestník zdrojů](../ZDROJE.md)

**Podklad a stav:** existující [kapitola 11](../../quarto/kapitola_11.qmd#sec-kapitola-11), karta sestavena podle výkladu, snímků, zadání a řešení 2026-12-07. Dohodu dokládají [R90](../rozhodnuti/kapitola-11.md#r90-datasety-jasp) (datasety) a [R91](../rozhodnuti/kapitola-11.md#r91-kapitola-11) s [upřesněním z téhož dne](../rozhodnuti/kapitola-11.md#r91-upresneni-2026-12-07). Vznik textu, snímků a rozsah ověření eviduje [záznam o vytvoření](../../quarto/README.md#vytvoreni-kapitoly-11). Věcnou a jazykovou revizi z 2026-12-08 eviduje [záznam o revizi](../../quarto/README.md#revize-kapitola-11-2026-12-08). Soulad karty s textem zkontrolován 2026-12-08; úvod a tabulka 11.1 znovu 2026-12-09.

**Povaha kapitoly:** kapitola nezavádí nové statistické metody. Učí provést v programu JASP 0.99.0 postupy z kapitol 3, 4 a 7–10, nastavit jejich volby a ve výstupu rozpoznat hodnoty známé z výkladu. Výpočty a příklady se proto opírají o data a výsledky předchozích kapitol; nové jsou ovládání programu, kontrola chybějících údajů a údaje výstupu, které kniha počítá jinak.

**Vstup:** datová matice, úrovně měření, chybějící údaje a popis proměnných (kap. 1); četnosti a histogram (kap. 2); krabicový graf, šikmost, exces a pravidla reportování (kap. 3); normální Q–Q graf (kap. 4); hladina významnosti, směr testu, binomický test a *z*-test (kap. 6); interval spolehlivosti, jednovýběrový *t*-test a jednostranný interval (kap. 7); párový *t*-test, neúplné dvojice, klasický a Welchův *t*-test, Cohenovo *d* a změna ve dvou skupinách (kap. 8); Wilsonův a Newcombův interval, dobrá shoda, nezávislost a homogenita, rezidua, Fisherův, McNemarův a znaménkový test, poměr rizik a šancí, φ a *V* (kap. 9); Pearsonovo *r* s Fisherovým intervalem, Spearmanův a Kendallův koeficient, bootstrap, permutační test a korelační matice (kap. 10).

**Cíle:** podle „Co budete po prostudování umět“: otevřít data, uložit práci a přenést výsledky; zkontrolovat úroveň měření, popisky kategorií a kódy chybění; získat popisné statistiky, tabulku četností a grafy i pro skupiny; najít testy z kapitol 7–10, nastavit volby a přiřadit výstup ke značkám knihy; rozpoznat údaje, které kniha počítá jinak, a sdělit výsledek česky podle APA; zjistit počet vyřazených případů a posoudit možné zkreslení souboru.

**Čitelnost ([R38](../rozhodnuti/postupy-a-dokumentace.md#r38-citelnost-textu)):** každý hlavní oddíl začíná otázkou a návazností; analýzy mají jednotné členění (otázka a data → kde test najít a co nastavit → jak číst výstup → sdělení výsledku). Strojový počet slov souvislého textu (bez tabulek, popisků a alternativních textů obrázků, shrnutí a cvičení; kapitola nemá vlastní nepovinná rozšíření) dává asi 12 400 slov; stejný postup dává u kapitoly 10 asi 9 800 slov proti 9 000 uvedeným v její kartě. Kapitola je tedy na horní hranici orientačního rozsahu; velkou část textu tvoří návody k ovládání a tabulky voleb a výstupů. Shrnutí má sedm odkazovaných myšlenek.

**Odchylky od schváleného plánu** (plán R91 se zpětně nemění): nepovinné rozšíření o grafu v Plot Builderu nevzniklo (snímky nebyly pořízeny; bodový graf ukazuje výstup analýzy Correlation). Snímků je 94 místo odhadovaných 45–55. Z navržených cvičení nevzniklo samostatné porovnání Studentova a Welchova testu u změn (Leveneův test změn je ve cvičení 7e) a samostatná úloha o chybění (kontrola chybění je ve výkladu u souborů 06 a 08 a ve cvičení 5d); přibylo cvičení 3 o dvou podílech v pilotní studii. Popisné statistiky a grafy se ukazují na `01_pilotni_studie` podle plánu.

<a id="skutecny-obsah-11"></a>

### Skutečný obsah oddílů

Všechny části jsou **vysvětleny** jako postup v JASP; statistický výklad se přebírá z dřívějších kapitol, na které text odkazuje. Poslední sloupec určuje konkrétní **procvičení**. Prvky rozhraní jsou anglicky a tučně, při prvním výskytu s českým významem ([R91](../rozhodnuti/kapitola-11.md#r91-kapitola-11)).

| Oddíl / lokátor | Obsah a hloubka výkladu | Procvičení |
|---|---|---|
| [Úvod a data](../../quarto/kapitola_11.qmd#sec-kapitola-11) | Proč statistický program; tabulka osmi souborů `.jasp` s *n*, obsahem, oddílem, odkazem na řešení a na kopie dat ve formátech SPSS a CSV (tab. 11.1); řešení otevřít až ke kontrole; u kopií SPSS a CSV zkontrolovat úrovně měření a popisky (CSV je nemá). | Všechna cvičení. |
| [Co je JASP a jak vypadá jeho okno?](../../quarto/kapitola_11.qmd#sec-jasp-okno) | Bezplatný program s otevřeným kódem (Amsterodamská univerzita, citace JASP Team 2026), výpočty v R; klasické postupy, bayesovské se v knize nevolí; verze 0.99.0, jiná verze může vypadat jinak; anglické rozhraní a zápis voleb; desetinná tečka a vynechaná nula ve výstupu; tři části okna a přepnutí na data; moduly a zapnutí **Classical Tests**. | Nepřímo všechna. |
| [Jak otevřít data, uložit práci a přenést výsledky?](../../quarto/kapitola_11.qmd#sec-jasp-soubory) | ☰ → Open → Computer → Browse; podporované formáty a tvar datové matice; popis souboru `01_pilotni_studie`; soubor `.jasp` uchovává data, volby i výstup; přejmenování, kopie a odstranění analýzy; nabídka výstupu (Copy, Add Note, Duplicate, Remove, Save Image As); Export Results do HTML nebo PDF; úprava výstupu pro českou zprávu (překlad, čárky, zaokrouhlení podle kap. 3). | Nepřímo všechna. |
| [Která nastavení zkontrolovat před prací?](../../quarto/kapitola_11.qmd#sec-jasp-nastaveni) | Preferences: **Missing Value List** (kód −99 jako obyčejné číslo zkreslí průměr), **Fix the number of decimals** 3, **Display exact p-values** vypnuto (exponenciální zápis ve verzi 0.99, [upřesnění R91](../rozhodnuti/kapitola-11.md#r91-upresneni-2026-12-07)), **Custom PPI** 300, **Zoom**. | Bez samostatného cvičení. |
| [Jak JASP pracuje s proměnnými?](../../quarto/kapitola_11.qmd#sec-jasp-promenne) | Úroveň měření **Nominal / Ordinal / Scale** a její vliv na analýzy; odhad úrovně při importu (**Threshold for Scale**); okno proměnné (Name, Long name, Column type, Description, Label editor, Missing values); [chybějící údaje](../../quarto/kapitola_11.qmd#sec-jasp-chybejici): prázdná buňka a kódy chybění, vyřazení případu a údaj Missing či *N*, vyřazení může zkreslit soubor, pravidlo „několik případů prohlédnout v matici, víc porovnat proměnnou chybění“. Bez typologie chybění (MCAR/MAR) a bez imputace. | 2; 5d. |
| [Jak získat popisné statistiky a grafy?](../../quarto/kapitola_11.qmd#sec-jasp-popis) | Descriptive Statistics pro `uzkost_pred` se **Split** podle skupiny: význam řádků (tab. 11.2), Kurtosis jako exces, kvartily lineární interpolací jako v knize (volba **Type 7 (R)**); histogram, krabicový graf, Q–Q graf (podíly teoretických kvantilů se mohou lišit od $(i-0{,}5)/n$); Shapirův–Wilkův test jen jako doplněk (slabý u malých, přecitlivělý u velkých výběrů); tabulka četností `zlepseni` (Percent, Valid Percent, Cumulative Percent); průměr kódů jako znamení chybné úrovně měření. | 2a; 7f. |
| [Jednovýběrový *t*-test](../../quarto/kapitola_11.qmd#sec-jasp-t-jeden) | Úzkost proti normě 20 (`01_pilotni_studie`); **T-Tests → One Sample T-Test**; volby (tab. 11.3) včetně Test value, Location estimate, Effect size s intervalem a Descriptives; „Častý omyl: zapomenutá testovaná hodnota“ (*t* = 31,8 proti 0); výstup (tab. 11.4) $t(19)=3{,}15$, $p=0{,}005$, interval pro rozdíl od 20 a jeho převod na interval pro průměr (20,74; 23,66), *d* = 0,70 s intervalem (0,21; 1,19); předpoklady z Q–Q grafu; zpráva podle APA bez Shapirova–Wilkova testu. | 1. |
| [Fisherův exaktní test](../../quarto/kapitola_11.qmd#sec-jasp-fisher) | Výjimka z pořadí kapitol (týž dataset): **Frequencies → Contingency Tables** se skupinou v řádcích; volby (tab. 11.5), Fisherův test přes **Odds ratio (2x2 only)** s vypnutou výchozí volbou **Log Odds Ratio**; tabulka s očekávanými četnostmi 4,5 a řádkovými procenty 80 % a 30 %; *p* = 0,070; dva odhady poměru šancí (tab. 11.6): z četností 9,33 (1,19; 72,99) a **podmíněný odhad** 8,15 (0,88; 127,06), proč se intervaly liší v závěru; zpráva. | 3b. |
| [Párový *t*-test a znaménkový test](../../quarto/kapitola_11.qmd#sec-jasp-parovy) | `02_spanek_tiz_studenti`, student 9 bez druhého měření prohlédnut v matici; [vypočítaný sloupec](../../quarto/kapitola_11.qmd#sec-jasp-vypocet) s R kódem (`bezny - kratky`, `ifelse` pro znaménko, NA pro nulový rozdíl); volby (tab. 11.7) včetně **Exclude cases listwise** pro popisné statistiky; výstup (tab. 11.8) $t(11)=5{,}07$, interval (1,98; 5,02), *d* = 1,46 vztažené k SD rozdílů (údaj SE Cohen's d 0,134 s intervalem nesouhlasí), ve zprávě *d* = 0,51 podle kapitoly 8; raincloud grafy; Q–Q graf rozdílů; znaménkový test jako **Binomial Test** s hodnotou 0,5 (tab. 11.9): 11 proti 1, *p* = 0,006, Clopperův–Pearsonův interval (0,615; 0,998) proti Wilsonovu (0,646; 0,985); zpráva. | Bez samostatného cvičení. |
| [*t*-test pro dva nezávislé výběry](../../quarto/kapitola_11.qmd#sec-jasp-nezavisle) | `03_spanek_dve_skupiny` (30 a 12 studentů); volby (tab. 11.10) se Student i Welch; výstup (tab. 11.11) 2,34 a 1,86, Welch $t(13{,}95)$, $p=0{,}084$ zvolen předem; *d* 0,80 (společná SD) a 0,70 (odmocnina průměru rozptylů), ve zprávě *d* = 1,00 vztažené ke skupině po běžném spánku s intervalem [−0,13; 2,13] převzatým z kapitoly 8 ([R92](../rozhodnuti/kapitola-08.md#r92-interval-d-nestejne-rozptyly), [upřesnění R91](../rozhodnuti/kapitola-11.md#r91-upresneni-2026-12-08)); volba **Glass' delta** jen zmíněna s důvodem, proč se nepoužije (referenční je druhá skupina v pořadí, interval JASP (0,28; 1,71) platí jen při shodných rozptylech); Group Descriptives; předpoklady: Q–Q graf reziduí, Shapirův–Wilkův test reziduí a **Leveneův test** (vzdálenosti od průměru skupiny; kapitola volí **Levene's** místo výchozí varianty **Brown-Forsythe** od mediánu; statistika *F* bez výkladu *F*-rozdělení) jako doplňková informace; „Častý omyl: zvolit variantu testu podle poznámky JASP“; zpráva bez Leveneova testu. | 7e. |
| [Porovnání průměrných změn](../../quarto/kapitola_11.qmd#sec-jasp-zmeny) | `04_trenink_pozornosti`; sloupec `zmena = po - pred`; *t*-test pro dva nezávislé výběry na změnách: $t(30)=0{,}90$, *d* = 0,32 vztažené k SD změn; „Častý omyl: porovnat výsledky dvou párových testů“ (*p* 0,033 a 0,183); zpráva. | 7e. |
| [Jeden podíl a test dobré shody](../../quarto/kapitola_11.qmd#sec-jasp-podil) | `05_ochutnavka_caje`: **Binomial Test** proti 0,25, řádek „ano“ (30 z 80, *p* = 0,0136 zobrazeno jako 0,014), „Častý omyl: číst řádek druhé kategorie“, **Clopperův–Pearsonův interval** (0,269; 0,490) proti Wilsonovu (0,277; 0,485); **Multinomial Test** (tab. 11.12) χ²(3) = 10,10, *p* = 0,018, pozorované a očekávané četnosti; vlastní očekávané podíly (**Custom expected proportions**, sloupec H₀ (a)); zprávy. | 4; 7b. |
| [Dva podíly a kontingenční tabulky](../../quarto/kapitola_11.qmd#sec-jasp-dva-podily) | `06_dotaznik_studentu`: **Classical Tests → Two Proportions** (tab. 11.13), proměnná s hvězdičkou použitá jako číselná; výstup (tab. 11.14): Clopperovy–Pearsonovy intervaly, χ² = 2,198 jako *z*² z kap. 9, Waldův interval rozdílu (−0,031; 0,231) a Newcombův (−3,2; 22,7) % ve zprávě, poměr rizik 1,33 a šancí 1,56; tatáž otázka v tabulce 2 × 2; [tabulka 3 × 3](../../quarto/kapitola_11.qmd#sec-jasp-nezavislost) ročník × strategie (tab. 11.15): řádková procenta, očekávané četnosti, standardizovaná rezidua, χ²(4) = 13,17, *p* = 0,010, *V* = 0,19, *N* = 180; „Častý omyl: označit buňky s reziduem nad 1,96 za významné“; [kontrola chybění](../../quarto/kapitola_11.qmd#sec-jasp-chybejici-strategie) `chybi_strategie` přes `is.na` a řádková procenta (tab. 11.16: 7–12 % v každé kategorii), test jen jako doplněk; zpráva. | 3a, 3c, 5; 7c. |
| [McNemarův test](../../quarto/kapitola_11.qmd#sec-jasp-mcnemar) | `07_nazor_na_statistiku`, čtyři studenti bez druhého dotazníku prohlédnuti v matici; tabulka párových dat s procenty z celku (46,7 % a 60,0 %); „Častý omyl: číst výchozí test jako McNemarův test“ (χ² = 18,761 je test nezávislosti); sloupec `zmena_nazoru` (`ifelse` s příponou `.scale`, která nominální proměnnou použije jako číselné kódy) a **Binomial Test** s 0,5: 11 proti 3, *p* = 0,057; zpráva. | 7a. |
| [Korelace](../../quarto/kapitola_11.qmd#sec-jasp-korelace) | `08_uzkost_a_vykon`: **Regression → Correlation** (tab. 11.17), Pearsonovo $r=-0{,}523$ s Fisherovým intervalem (−0,718; −0,253) a bodovým grafem (přímka jen zmíněna); Spearman a Kendall τ<sub>b</sub> pro stres a spánek (−0,480 a −0,384, *n* = 30) s bootstrapovým intervalem z 1 999 výběrů (meze se mezi výpočty liší) a přibližnou *p*-hodnotou místo permutačního testu; korelační matice, **Exclude cases pairwise** (*n* 40 a 30) proti **listwise** (−0,598); [kontrola chybění](../../quarto/kapitola_11.qmd#sec-jasp-chybejici-korelace) `chybi_stres`: úzkost 23,3 a 23,7, výkon 21,5 a 18,4 bodu (asi dvě třetiny SD), důsledky pro oba koeficienty; zpráva s počty studentů. | 2c, 6; 7d. |
| [Přehled anglických názvů v JASP](../../quarto/kapitola_11.qmd#sec-jasp-nazvy) | Tabulka 11.18: anglický název, význam a oddíl kapitoly (nabídky, volby, řádky výstupu). Referenční přehled, ne výklad. | — |
| [Shrnutí](../../quarto/kapitola_11.qmd#sec-shrnuti-11) | Sedm odkazovaných myšlenek. | Souhrnně 1–7. |

**Vysvětleno nově (oproti dřívějším kapitolám):** Clopperův–Pearsonův interval (jen co je a jak se liší od Wilsonova), podmíněný odhad poměru šancí, Leveneův test (princip a omezení), Shapirův–Wilkův test v kapitole (dosud jen v aplikaci), raincloud graf (čtení), vypočítaný sloupec s funkcemi `ifelse` a `is.na`, vyřazení po dvojicích a omezení na úplné případy v JASP. **Jen zmíněno:** Glass' delta a Hedges' g, Brown-Forsythova varianta Leveneova testu, statistika *F* (bez *F*-rozdělení), Waldův interval pro rozdíl podílů (z kap. 9), přímka v bodovém grafu, Wilcoxonův, Mannův–Whitneyův a *z*-test v nabídkách, Vovk-Sellke, bayesovské analýzy; Plot Builder je vidět jen v nabídce na snímku.

<a id="priklady-soubory-11"></a>

### Příklady, snímky a soubory

**Data:** osm souborů `.jasp` podle [R90](../rozhodnuti/kapitola-11.md#r90-datasety-jasp) s předponou pořadí podle R91; data a řešení `.jasp` se publikují s webem (`resources` v `_quarto.yml`), výstupy `.html` jen v repozitáři. Od 2026-12-09 jsou v `data/kapitola_11/` (podsložky `jasp/`, `jasp/reseni/`, `spss/`, `csv/`) a data bez řešení se nabízejí i ve formátech SPSS a CSV ([upřesnění R90](../rozhodnuti/kapitola-11.md#r90-upresneni-2026-12-09)). Pokrytí, původ čísel a vypočítané sloupce řešení eviduje [přehled dat](../DATA.md#datasety-jasp). Kapitola nemá excelový sešit; jde o výjimku R90. Řešení `06_…` a `08_…` obsahují od 2026-12-07 také sloupec chybění a jeho porovnání podle výkladu. Řešení obsahují hlavní analýzy příkladů, ne každou tabulku a graf výkladu: v `01_…` nejsou popisné statistiky podle skupin ani tabulka četností. Z analýz cvičení je v řešeních jen analýza dvou podílů s Fisherovým testem v `01_…` (cvičení 3); postup a výsledky cvičení uvádějí sbalená řešení v textu.

**Snímky:** 94 obrázků SVG v `assets/chapter-11/` s vloženým snímkem okna JASP 0.99.0 a vektorovými značkami (červený rámeček, žlutá šipka s tmavým obrysem, číslované kroužky, textové poznámky). Pořízení, deklarace ořezů a značek a kontrola jsou popsány v [provozním návodu](../PROVOZ.md#snimky-jasp). Každý obrázek má popisek s tím, čeho si všimnout, a `fig-alt` s popisem označených prvků; zvětšení zajišťuje lightbox. Čísla kroků vysvětluje u 30 snímků poznámka ve snímku, u 13 tabulka voleb či položek výstupu s očíslovanými řádky přímo pod obrázkem a u okna **Create Computed Column** číslovaný seznam kroků pod ním ([upřesnění R91](../rozhodnuti/kapitola-11.md#r91-upresneni-2026-12-08-cisla), [historie](../../quarto/README.md#legendy-snimku-11)). Snímky neukazují osobní údaje ani jiné aplikace.

| Oddíl | Počet snímků | Co ukazují |
|---|---:|---|
| Okno a moduly | 2 | Části okna; zapnutí Classical Tests. |
| Soubory a výsledky | 6 | Otevření, dialog výběru souboru, datová matice, tlačítka analýzy, nabídka výstupu, export. |
| Nastavení | 3 | Data, Results, Interface. |
| Proměnné | 2 | Okno proměnné, volba úrovně měření. |
| Popisné statistiky | 11 | Nabídka, proměnné se Split, statistiky, tabulka, grafy, histogram, krabicový a Q–Q graf, četnosti. |
| Jednovýběrový *t*-test | 6 | Nabídka, volby, výchozí stav (omyl testované hodnoty 0), tabulka, popis, předpoklady. |
| Fisherův test | 5 | Nabídka, proměnné, volby, tabulka, poměr šancí. |
| Párový a znaménkový test | 14 | Data s chybějícím údajem, vypočítaný sloupec (dialog, rozdíl, znaménko), popis, nabídka, volby, výstup, raincloud grafy, Q–Q graf, binomický test. |
| Dva nezávislé výběry | 7 | Data, nabídka, volby, tabulka, popis, předpoklady, poznámka „a“ k Leveneovu testu. |
| Průměrné změny | 3 | Sloupec `zmena`, tabulka, popis. |
| Jeden podíl a dobrá shoda | 6 | Data, binomický test, Multinomial Test, vlastní podíly. |
| Dva podíly a tabulky | 12 | Data, Two Proportions, tabulka 2 × 2, tabulka 3 × 3, sloupec chybění a jeho porovnání. |
| McNemarův test | 7 | Data, chybný výchozí test, volby, tabulka, sloupec změny, binomický test. |
| Korelace | 10 | Nabídka, Pearson, pořadové koeficienty, matice po dvojicích a úplné případy, porovnání studentů bez druhé části. |

Interaktivní vizualizace ani statistické aplikace ke kapitole nejsou a kapitola na ně neodkazuje bloky „Vyzkoušejte si“ ani „Spočítejte si“.

<a id="cviceni-11"></a>

### Cvičení a očekávané dovednosti

[Sedm úloh](../../quarto/kapitola_11.qmd#sec-cviceni-11) s úplnými sbalenými řešeními; všechny povinné. Práce v JASP: 1, 3, 4, 5, 6; slovní: 2 a 7 (7 lze ověřit v JASP).

| Úloha | Co student samostatně dělá |
|---|---|
| 1. Jednostranný test | Hypotézy, volba **> Test value**, *t*(19) = 3,151, *p* 0,003 jako polovina oboustranné, jednostranný interval [20,99; ∞) (horní mez ∞), volba směru předem. |
| 2. Úroveň měření | Průměr kódů 1,500 a SD 0,513 u chybně nastavené skupiny; úroveň pěti proměnných se zdůvodněním; ikona s hvězdičkou. |
| 3. Dva podíly v pilotní studii | Two Proportions s Fisherovým testem: *p* 0,025 proti 0,070, Waldův interval (0,123; 0,877) a Newcombův (0,07; 0,74), proč interval a test nesouhlasí, věcná interpretace (navazuje na cvičení 12 kap. 9). |
| 4. Dobrá shoda s vlastními podíly | Zadání podílů 20 : 20 : 30 : 30, χ²(3) = 3,417, *p* = 0,332, nezamítnutí není důkaz. |
| 5. Pohlaví a strategie | Tabulka 2 × 3: řádková procenta, χ²(2) = 0,356, *p* = 0,837, *V* = 0,04, φ = NaN, *N* = 180 a vliv chybění (tab. 11.16), zpráva. |
| 6. Pořadové koeficienty | *r*<sub>s</sub> = −0,555 a τ<sub>b</sub> = −0,417 s bootstrapovými intervaly (náhodné meze), srovnání s *r*, zpráva. |
| 7. Chybný výklad výstupu | Šest tvrzení: výchozí test v tabulce párových dat, řádek druhé kategorie, Waldův místo Newcombova intervalu, *n* v korelační matici, nevýznamný Leveneův test (6,82 a 5,73) a volba varianty, exces (správně). |

<a id="pojmy-hranice-11"></a>

### Pojmy, konvence a hranice návaznosti

Nová hesla [registru](../SLOVNIK.md#kapitola-11): Leveneův test, Clopperův–Pearsonův interval, podmíněný odhad poměru šancí; Shapirův–Wilkův test a raincloud graf mají nově první výklad v kapitole 11 (dříve jen v aplikaci). Názvy prvků rozhraní (computed column, label, module ...) nejsou hesly slovníčku; vysvětluje je kapitola a [tabulka 11.18](../../quarto/kapitola_11.qmd#sec-jasp-nazvy). Žádné nové symboly: df ve výstupu je *v* knihy, **Kurtosis** je exces. Nové funkce Excelu nejsou; R kód ve vypočítaném sloupci je součástí ovládání JASP, nikoli interní R knihy.

**Hranice:** kapitola nepředstavuje bayesovské analýzy, Wilcoxonův a Mannův–Whitneyův test, regresi, rekódování položek, celkové skóry, filtry, Likert grafy ani Plot Builder. Leveneův a Shapirův–Wilkův test jsou jen doplňkem grafů a o volbě postupu nerozhodují. Další kapitoly mohou předpokládat ovládání JASP v rozsahu této kapitoly, nikoli nové metody.

<a id="podklady-vyuka-11"></a>

### Podklady k výuce

Podle [R93](../rozhodnuti/postupy-a-dokumentace.md#r93-ukazka-jasp) kapitola nemá prezentaci, poznámky ke slidům ani zvukový doprovod; vyučující práci v JASP ukazuje naživo. Podkladem je [postup živé ukázky](../../presentations/kapitola_11/kapitola_11_ukazka_v_jasp.docx) (2026-12-08, 18 stran A4): odrážky členěné podle oddílů 11.1–11.14 a v analytických oddílech podle jednotlivých analýz. U každé analýzy uvádí dataset, otázku a hypotézy, kroky v JASP, hodnoty k ukázání ve výstupu, upozornění na odlišnosti od knihy a časté omyly a stručný závěr. Kód šesti vypočítaných sloupců (`rozdil`, `znamenko`, `zmena`, `chybi_strategie`, `zmena_nazoru`, `chybi_stres`) je v šedých blocích strojovým písmem, vnořené `ifelse` rozdělené na řádky jako v R. Přehled anglických názvů a cvičení podklad neobsahuje.

## Vazby na podklady

Výběr karet vychází z tematického rozcestníku a záznamů čtení a použití. Samotný odkaz neznamená převzetí příkladu ani nové prostudování; přesné lokátory, použití, nálezy a neověřené části jsou v kartách.

- [D17](../zdroje/D17-jasp-docx.md#d17) — autorský text „Základy práce v JASPu“: osnova úvodu, nastavení, proměnných a popisných statistik; od podkladu se kapitola odchyluje u přesných *p*-hodnot.
- [Historie ověřování D17](../zdroje/HISTORIE.md#jasp-docx-2026-12-07).
- Statistický obsah vychází z karet kapitol [7](07-interval-t-test-ekvivalence.md#mapa-kapitola-07), [8](08-porovnani-dvou-prumeru.md#mapa-kapitola-08), [9](09-podily-kategorialni-data.md#mapa-kapitola-09) a [10](10-korelace.md#mapa-kapitola-10) a jejich zdrojů; nový zdroj k Leveneovu ani Clopperovu–Pearsonovu intervalu nebyl prostudován (metody JASP ověřeny výpočtem v R, viz [záznam o vytvoření](../../quarto/README.md#vytvoreni-kapitoly-11)).
