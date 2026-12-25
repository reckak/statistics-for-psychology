# Pokrytí dat v sešitech

Kontrola proti zadáním a výkladu: 2026-10-11 (kapitoly 2–4), 2026-10-12 (kapitoly 1, 5 a 6) a 2026-10-18 (kapitola 7). Jednotlivé datové sady, popisy a původ eviduje reprodukovatelný generátor `scripts/sesity-data.mjs`; studentské přehledy jsou uvnitř sešitů.

Slovní situace bez individuálních pozorování nejsou doplňovány smyšlenými daty. Hladké křivky znázorňují modely, nikoli nezveřejněné výběry. U simulace korekce v kapitole 3 je vstupem známá populace a parametry opakování; interní miliony náhodných tahů nejsou studentským datovým souborem. Kapitola 4 obsahuje všech 800 simulovaných skórů ze čtyř porovnávaných obrázků.

## Kapitola 1

[Sešit](../data/kapitola_01.xlsx)

Výklad: `Data` obsahuje šest původních záznamů; `Promenne` jejich význam,
jednotky a chybění; `Chybeni` rozlišuje nulu a nezměřený výkon;
`Oprava_zaznamu` zachovává chybný přepis i údaj původního formuláře.
Ostatní základní příklady vysvětlují pojmy pomocí slovních situací, nikoli datových souborů.
Sedm schémat doplněných 2026-10-12 znázorňuje vztahy, převody jednotek
a schematické případy; nezadává nový datový soubor ani výpočetní úlohu.
Pevné polohy a počty značek jsou součástí generátoru `scripts/kapitola_01.R`;
vstupy a pokrytí cvičení se těmito schématy nemění. Schémata rozsahu
konstruktu a čtyř terčů (2026-10-31) jsou rovněž bez datového souboru;
body terčů jsou ilustrační náhodné polohy se seedem 20261031.

Nepovinné pedagogické rozšíření přidává `Podpora_ucitele` A2:C301
(podpora, motivace, úspěšnost; 300 řádků) a `Jednickari` A2:C601
(inteligence, motivace, skupina; 600 řádků). Vlastní simulace s pevným seedem
20261012 pochází z `scripts/kapitola_01-simulace.R`, stejná data používá
generátor grafů a sešitu. Žádné chybění, ilustrační skóry bez vazby na
konkrétní test; skupina jedničkářů zohledňuje oba skóry i další náhodné vlivy.
Nejde o nová zadání početních cvičení. Původní listy a jejich adresy zůstávají.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 2 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 3 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 4 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 5 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 6 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 7 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 8 | `U08_podklady` A2:C4 a `U08_prepis` A2:C4 |
| 9 | Slovní / konceptuální zadání; individuální data nejsou zadána. |

## Kapitola 2

[Sešit](../data/kapitola_02.xlsx)

Výklad: `Sest_osob` pokrývá úvodní četnosti a různé jmenovatele;
`Data` všech 36 záznamů pro tabulky, tečkový graf, histogram, kumulativní
grafy a polygon. `Strategie`, `Stonek` a `Podpora` doplňují samostatné
příklady; `Tvary` a `Podlaha_strop` zachovávají schematické četnosti obrázků.
`Stonek` A2:A9 pokrývá i obě ukázky dělení stonků: všechna tři zobrazení používají stejných osm časů.
`Cetnosti` a `Histogram` jsou oddělené hotové výpočty a grafy.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | `U01_odpocatost` A2:A13 |
| 2 | `U01_odpocatost` A2:A13 |
| 3 | `U03_chybeni` A2:B4 a `U03_ruseni` A2:C4 |
| 4 | `U04_chyby` A2:A11 |
| 5 | `U05_spanek` A2:A9 |
| 6 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 7 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 8 | `U08_stonek` A2:B4 |
| 9 | `Podpora` A2:C3 |
| 10 | `Data` A2:E37; tabulky a grafy k pozorování změn jsou na `Cetnosti` a `Histogram` |

## Kapitola 3

[Sešit](../data/kapitola_03.xlsx)

Výklad: `Zaklad_data`, `Stejny_prumer`, `Dva_mody`, `Sudy_median`,
`Vazeny_prumer`, `Kvantily`, `Percentil_ctyri`, `Ordinalni_kvantily`,
`Vyjimky_stredu` (četnosti obrázku výjimek, A2:D6), `Orezani`, `Boxplot`, `Populace`, `Dve_hodnoty` (populace 4 a 8 min nepovinného rozšíření o dělení n − 1, A2:A3; čtyři výběry vypisuje tabulka v kapitole), `Entropie_data`, `Spicatost`,
`Transformace` a `Data` pokrývají zadané soubory i souhrnné vstupy.
Varianty změny 10 na 30 a transformací jsou popsány u vstupů, původní
hodnoty se nepřepisují. Hotové výpočty jsou na `Priklad`, `Souhrn` (od 2026-10-17 včetně SKEW a KURT v řádcích 12–13 k povinnému oddílu o ukazatelích tvaru),
`Rozsireni` a `Kontrola_prikladu`; poslední list čte hodnoty ze samostatných
listů `Kvantily`, `Orezani` a `Boxplot`.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | `U01_stred` A2:A7 |
| 2 | `U02_skupiny` A2:C3 |
| 3 | `U03_kvantily` A2:A7; pro srovnání `Kvantily` A2:A12 |
| 4 | `U04_kategorie` A2:B5 |
| 5 | `U05_variabilita` A2:A4 |
| 6 | `U06_simulace` A2:C5 |
| 7 | `U07_MedAD` A2:A6 |
| 8 | `Orezani` A2:A11 |
| 9 | `U09_boxplot` A2:A9 |
| 10 | `U10_transformace` A2:C6 |
| 11 | `U11_strategie` A2:C5 |
| 12 | `Data` C2:C37 |
| 13 | `Data` C2:C37 (SKEW, KURT; kopie bez nuly v řádku 7 vzniká až při řešení) |
| 14 | `Entropie_data` A2:B5 |
| 15 | `U15_sikmost` A2:B5 a `Spicatost` A2:C6 |
| 16 (nepovinné) | `U16_populace` A2:A3; výběry sestavuje student, řešení je jen v kapitole |

## Kapitola 4

[Sešit](../data/kapitola_04.xlsx)

Výklad: `Z_skory`, `Standardizace`, `Normalizace`, `Modely`, `Skaly` a `QQ_data`
obsahují vstupy pro převody a konstrukci grafu; `Model` a `QQ` zachovávají
hotové výpočty (`QQ` od 2026-10-16 také sloupec F a graf pro nepovinný P–P graf). Listy `Sim_normalni`, `Sim_sikme`, `Sim_chvosty` a
`Sim_smes` přebírají po 200 skutečně vygenerovaných skórů z téhož běhu
a seedu jako čtyři porovnávané obrázky (A2:A201; od 2026-10-17 z nich výklad počítá také SKEW a KURT v tabulce Q–Q grafů a koeficientů). Od 2026-10-20 přibyly listy `Sim_sikme_vlevo` a `Sim_lehke` (A2:A201) k obrázkům zešikmení doleva a lehčích chvostů; simulace jsou připojeny na konec téhož náhodného běhu, takže původní čtyři soubory se nezměnily. Výklad na listech ukazuje také empirické a modelové percentily (`PERCENTIL.INC`, `NORM.INV`); `Sim_normalni` slouží také obrázku histogramu s četnostmi a hustotou proloženého normální křivkou. Nejsou to dodatečně vymyšlená
individuální data ke slovnímu cvičení 10.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | `U01_reference` A2:E3 |
| 2 | `U02_standardizace` A2:A6 |
| 3 | `U03_model` A2:B6 |
| 4 | `U04_plochy` A2:B7 |
| 5 | `U05_percentily` A2:B6 |
| 6 | `U06_zaokrouhleni` A2:B5 |
| 7 | `U07_prevody` A2:A5 a `Skaly` A2:C5 |
| 8 | `U08_pasmo` A2:A4 |
| 9 | `QQ_data` A2:A13; hotový graf je na `QQ` a na změny `QQ_data` nereaguje |
| 10 | Slovní / konceptuální zadání; individuální data nejsou zadána. |

## Kapitola 5

[Sešit](../data/kapitola_05.xlsx). Kontrola proti výkladu a zadáním: 2026-10-12.

Výklad: `Karticky` (krabice 100 kartiček), `Tabulka_zavislost` a
`Tabulka_nezavislost` (dva modelové soubory 200 studentů), `Screening`
(senzitivita, specificita, dvě prevalence), `Test_hadani` (počty otázek
a pravděpodobnost správného tipu), `Sim_hadani` (všech 40 simulovaných hodnot
z obrázku modelu a dat), `Rozpoznavani` (normální aproximace) a `Losovani`
(nepovinné variace). Hotové výpočty jsou odděleně na listech `Bayes`,
`Binom`, `Binom_20` a `Aproximace`; jejich žluté buňky jsou vstupy.
Na listu `Binom` je n = 5 pevné, odemčená je pouze B3 (pravděpodobnost
od 0 do 1). Na `Binom_20` je n = 20 pevné, odemčené jsou B3:B5:
pravděpodobnost 0–1, hodnota pro právě/nejvýše 0–20 a hranice alespoň 1–20.
Popisky A7:A9 a A19 jsou vzorce navázané na B4:B5. Ochrana bez hesla
brání náhodným změnám pevného n, rozsahu hodnot a výpočtů.
Krajní π = 0 a π = 1 jsou podporovány: P(X = 0) používá přímý součin
neúspěchů; bodový dotaz a inverzní funkce na `Binom_20` mají ošetření
pomocí KDYŽ. Tyto případy se skutečně přepočítávají v kontrole Excelu.
V tabulkách stresu jsou kategorie „Zvýšený stres“ a „Nízký stres“ (R52, 2026-10-27; dříve „Stres“ a „Bez vysokého stresu“).
U screeningu je stálost senzitivity a specificity předpokladem srovnání;
u taxíků předpokládáme stejnou pravděpodobnost nehody pro každý taxík.
Cvičení 8 používá autorské ilustrační četnosti, nikoli skutečně vyšetřené osoby.

Pět simulovaných řad po 1 000 tipech z prvního obrázku není studentským
datovým souborem: vstupem je pravděpodobnost 0,25, počet řad a pevný seed
v `scripts/kapitola_05.R`. Kontingenční tabulky a přirozené četnosti jsou
četnosti kombinací, nikoli záznamy o jednotlivých lidech; z nich se žádná
individuální data nesestavují.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | `U01_emoce` A2:B5 |
| 2 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 3 | `U03_tabulka` A2:C3 |
| 4 | `U04_vstupy` A2:B5 |
| 5 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 6 | `U06_screening` A2:B6 |
| 7 | `U07_taxi` A2:B4; čísla podle Howella, s. 122–123 |
| 8 | `U08_rozdeleni` A2:C5 |
| 9 | `U09_test` A2:B4 |
| 10 | `U10_test` A2:B5 |
| 11 | `U11_aproximace` A2:B4 |
| 12 | Slovní / konceptuální zadání; individuální data nejsou zadána. |

## Kapitola 6

[Sešit](../data/kapitola_06.xlsx). Kontrola proti výkladu a zadáním: 2026-10-12; listy cvičení 15–16 a použití listu `Sila` v nepovinném rozšíření o rozdělení *p*-hodnot doplněny a zkontrolovány 2026-11-01.

Výklad: `Parkovani` (souhrny studie podle Howella a parametry výukového
modelu), `Tipovani` (test s 20 a 80 otázkami), `Devet_vyberu` (všech devět
výběrů dvou dob) a `Pozornost` (z-test). Hotové výpočty jsou odděleně
na listech `Chyba`, `Test_rozdilu`, `Binom_test`, `Z_test` a `Sila`; žluté
buňky jsou vstupy, modré vzorce. Na `Binom_test` je vstup omezen ověřením
dat na nejvýše 20 pokusů a pozorovaný počet alespoň 1; list počítá jen
alternativu „více“. Směrodatná chyba na `Test_rozdilu` a `Sila` je zadána
jako hodnota výukového modelu (2,1213 s), nepočítá se z dat studie.

Simulovaná data z obrázků jsou v sešitu úplná a statická: `Sim_vyber`
A2:A31 (30 dob zobrazeného výběru), `Sim_prumery` A2:D10001 (10 000 průměrů
pro každou ze čtyř velikostí výběru; hodnoty v řádku spolu nesouvisejí),
`Sim_rozdily` A2:A10001 (10 000 rozdílů průměrů dvou výběrů po 100 řidičích
při platné nulové hypotéze) a `Skupiny` A2:B151 (150 skupin z jediné
populace). Hodnoty jsou zaokrouhleny na tři desetinná místa; vznikají
v `scripts/sesity-simulace.R` ze stejných seedů jako obrázky
(`scripts/kapitola_06.R`). Počty citované v textu (261, 236, 7 a 4) jsou
ověřeny funkcí COUNTIFS přímo na uložených hodnotách. Jednotlivé simulované
doby, ze kterých průměry vznikly, studentským datovým souborem nejsou.

Parkovací studie je v sešitu jen čtyřmi souhrnnými čísly z Howella (s. 86);
individuální doby řidičů nebyly zveřejněny a nesestavují se. Hladké křivky
obrázků jsou modely. Cvičení 10 zadává hotové hodnoty statistické síly
a cvičení 11 hotové p-hodnoty; nejde o jednotlivá pozorování.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 2 | `U02_body` A2:A4 |
| 3 | `U03_podil` A2:B5 |
| 4 | `U04_vybery` A2:B10; `U04_model` A2:B3 |
| 5 | `U05_IQ` A2:B6; upraveno podle starší úlohy kurzu |
| 6 | `Skupiny` A2:B151 (simulovaná data z výkladu) |
| 7 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 8 | `U08_pokus` A2:B6; čísla podle Howella, s. 129–130 |
| 9 | `U09_pamet` A2:B6; k výpočtu lze použít list `Z_test` |
| 10 | `U10_sila` A2:C3; zadané hodnoty síly z normálního modelu |
| 11 | `U11_vysledky` A2:D7; zadané výsledky testů |
| 12 | `U12_studie` A2:B8 |
| 13 (nepovinné) | `U13_sila` A2:B7 |
| 14 (nepovinné) | `U14_screening` A2:B6; smyšlené hodnoty |
| 15 (nepovinné) | `U15_vyroky` A2:B6; výroky k posouzení jsou jen v zadání; sílu počítá list `Sila` |
| 16 (nepovinné) | `U16_rozdeleni_p` A2:B9; model školy z cvičení 10; pravděpodobnosti pásem *p*-hodnot počítá list `Sila` změnou B3 a B5 |

## Kapitola 7

[Sešit](../data/kapitola_07.xlsx). Kontrola proti výkladu a zadáním: 2026-10-18; po revizi 2026-11-09 znovu sestaven a ověřen (viz níže).

Výklad: `Pozornost` (průběžný příklad: norma 50, modelový předpoklad σ = 10,
výběrová s = 11, n = 25, m = 46), `PDI` (souhrny podle Howella, s. 186–188,
ze studie Nurcomba et al., 1984) a `Studie_ekv` (devět smyšlených studií online
verze testu A–I, hranice ekvivalence 47 a 53). Hotové výpočty jsou odděleně
na listech `Interval_z`, `Interval_t`, `T_test` a `Ekvivalence`; žluté buňky
jsou vstupy, modré vzorce. `Ekvivalence` je nastavena na studii B a počítá
test rozdílu (95% interval, oboustranná p-hodnota), test ekvivalence
(90% interval a slovní závěr) a nepovinně obě p-hodnoty TOST (B22:B26).
Uvedená procenta platí pro výchozí α = 0,05; při změně B7 se mění
meze i popisky (1 − α a 1 − 2α). Rozhodnutí respektují p ≤ α včetně
přesného dotyku meze intervalu s hranicí ekvivalence. Na listu `Interval_z`
se poznámka o pokrytí mění s hladinou v B5; modelový předpoklad v A3 je celý viditelný.

**Revize 2026-11-09:** výběrová s průběžného příkladu změněna z 10 na 11
(`Pozornost` B6, `Interval_t` B3, `T_test` B4), `Studie_ekv` doplněn o studie
F–I a list úlohy 14 přejmenován z `U14_neinferiorita` na `U14_noninferiorita`
s novým kontextem (referenční hodnota 55, průměr 53,2). Ostatní listy,
adresy a vzorce se nezměnily; sešit prošel `build-workbooks.ps1 -Chapter 7 -Verify`.

Od kontroly 2026-11-01 se velmi malá kladná p-hodnota v `Ekvivalence!B25`
zobrazuje jako „< 0,001“. Formát zachovává číselnou hodnotu pro navazující
MAX; všechny původní hodnoty, vzorce, typy a chybění byly porovnány s
předchozím sešitem a zůstaly stejné.

Simulovaná data obrázku opakovaných intervalů jsou v sešitu úplná a statická:
`Sim_intervaly` A2:H101 (100 výběrů po 25 z výukového modelu s průměrem 47
a σ = 10; pro každý výběr průměr, s, meze intervalu se známou σ a s výběrovou s
a ukazatel zachycení). Meze jsou počítány z nezaokrouhlených hodnot a uloženy
na tři desetinná místa; vznikají v `scripts/sesity-simulace.R` ze stejného
seedu jako obrázek (`scripts/kapitola_07.R`). Počty 94 a 96 citované v textu
jsou ověřeny funkcí SUMA i COUNTIFS přímo na uložených hodnotách. Jednotlivé
simulované skóry studentským datovým souborem nejsou; simulace 10 000 výběrů
po pěti lidech (obrázek t-rozdělení) v sešitu není, text z ní cituje jen
dva podíly.

PDI je v sešitu jen čtyřmi souhrnnými čísly; individuální hodnoty dětí se
nesestavují. Cvičení 8 a 11 zadávají hotové meze intervalů, cvičení 9 parametry
normálního modelu; nejde o jednotlivá pozorování.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | `U01_IQ` A2:B4; čísla jako v úloze 9 kapitoly 6 |
| 2 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 3 | `U03_sirka` A2:B4 |
| 4 | Bez datového listu; kvantily funkcí T.INV. |
| 5 | `U05_slova` A2:A11 |
| 6 | `U06_pohoda` A2:B5; k výpočtu lze použít list `T_test` |
| 7 | `U07_uzkost` A2:A21; ze stejných hodnot vzniká Q–Q graf ve sbaleném řešení, vstupní list neobsahuje hotové řešení. |
| 8 | `U08_intervaly` A2:D6; zadané meze intervalů |
| 9 | `U09_deprese` A2:B5; parametry normálního modelu |
| 10 | `U10_spokojenost` A2:B6; ke kontrole lze vstupy přepsat do B2:B6 listu `Ekvivalence` |
| 11 | `U11_studie` A2:E6; zadané meze intervalů |
| 12 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 13 (nepovinné) | `U10_spokojenost` A2:B6; list `Ekvivalence` B22:B26 |
| 14 (nepovinné) | `U14_noninferiorita` A2:B6 |

<a id="kapitola-8"></a>

## Kapitola 8

[Sešit](../data/kapitola_08.xlsx). Kontrola proti výkladu a zadáním: 2026-11-01; po revizi podle [R77](rozhodnuti/kapitola-08.md#r77-revize-kapitoly-8) znovu 2026-11-14.

Výklad: `Spanek_par` A2:C14 (varianta A, 13 studentů po běžném a po krátkém
spánku; studentu 9 chybí druhé měření, buňka C10 je prázdná), `Spanek_skupiny`
A2:A31 a B2:B13 (varianta B, 30 a 12 studentů; hodnoty v jednom řádku k sobě
nepatří), `Parkovani` (souhrny podle Howella, s. 86), `Anorexie` (souhrny
spočítané z Howellovy tab. 7.3 převedené na kg a zaokrouhlené na tři desetinná
místa; jednotlivé hodnoty se nesestavují), `Vedle_sebe` (dvě skupiny po 25),
`Trenink` A2:D33 (2 × 16 studentů, skór před a po; od 2026-11-14 popsána jako aktivní kontrolní skupina, data beze změny) a `Ekv_studie` (dvě smyšlené
studie online a papírové verze, hranice ±3). Popis listu `Anorexie` i jeho řádek v přehledu po revizi správně odlišují samotnou párovou analýzu od celého výzkumu s kontrolní skupinou; číselné vstupy se nezměnily. Hotové výpočty jsou odděleně na
listech `Parovy_test` (úplné dvojice v F2:I14 vzorci s JE.ČISLO, výsledky
B2:B14), `Klasicky_test` (ze souhrnů, výchozí parkování; B21:B24 přibližný 95% interval pro *d* vůči směrodatné odchylce skupiny 2 podle Bonetta (2008), bez předpokladu shodných rozptylů; do 2026-12-07 podle Howella, s. 632), `Welch` (z dat
`Spanek_skupiny`; kvantil přes BETA.INV, protože T.INV a T.INV.2T zkracují
neceločíselné stupně volnosti; B19:B20 jen pro srovnání), `Zmeny` (změny
v F2:F33, testy B2:B22) a `Ekvivalence_skupin` (test rozdílu, test ekvivalence,
nepovinně p-hodnoty TOST B23:B27). Žluté buňky jsou vstupy, modré vzorce.

Data varianty B byla jednou vylosována (seed 20261189, zaokrouhlení na celé
body) a v `scripts/kapitola_08.R` i v sešitu jsou uložena jako pevné hodnoty;
ostatní data jsou autorsky zvolená. Cvičení 2, 5, 7, 9 a 10 zadávají souhrny,
cvičení 1, 4, 8, 11 a 12 jsou slovní; jde o souhrny, nikoli o jednotlivá pozorování.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | Slovní / konceptuální zadání; individuální data nejsou zadána. |
| 2 | `U02_relaxace` A2:B4 |
| 3 | `U03_stroop` A2:C16; dvě neúplné dvojice (C8 a B10 prázdné) |
| 4 | Slovní zadání; tři hodnoty kontrastního příkladu jsou přímo v textu. |
| 5 | `U05_hrozba` A2:C4; Howellova konstruovaná data, jen souhrny |
| 6 | `U06_hudba` A2:A11 a B2:B26 |
| 7 | `U07_standardizace` A2:B6 |
| 8 | Slovní zadání; meze intervalů jsou v textu. |
| 9 | `U09_zmeny` A2:C4 |
| 10 | `U10_verze` A2:B8; student je přepisuje do B2:B8 listu `Ekvivalence_skupin` |
| 11, 12 | Slovní zadání. |
| 13 | `U05_hrozba` A2:C4 (nepovinně) |
| 14 | `U05_hrozba` a `U07_standardizace` (nepovinně) |

<a id="kapitola-9"></a>

## Kapitola 9

[Sešit](../data/kapitola_09.xlsx). Kontrola proti výkladu a zadáním: 2026-11-16 (revize R81; předchozí 2026-11-09); 2026-11-27 jen list `Interval_podilu` a část e) cvičení 5.

Výklad: `Stres` A2:C3 (200 studentů z kapitoly 5, nyní jako náhodný výběr),
`Test_20` A2:B6 (10 z 20 a kontrast 0 z 15), `Pozice` A2:B5 (volba čaje,
80 lidí), `Zvladani` A2:D4 (věk × strategie, 190 lidí), `Pilot` A2:C3
(8/10 a 3/10), `Daniels` A2:C3 (skutečné údaje podle Fielda, s. 638),
`Aspirin` A2:C3 (skutečné údaje podle Howella, s. 161) a `Pomoc` A2:C3
(Howellova smyšlená tabulka párových dat, 72 dětí) a `Spanek_rozdily` A2:D13
(dvanáct úplných dvojic skóru pozornosti z kapitoly 8 a jejich rozdíly pro znaménkový test). Kromě listu `Spanek_rozdily` jsou všechny vstupy tabulky
četností: řádek je kategorie nebo skupina, ne jeden člověk, a individuální
pozorování se ze souhrnů nesestavují. Nepovinné rozšíření o retrospektivní studii
(od 2026-12-06) má obě tabulky četností jen v textu a list v sešitu nemá.

Hotové výpočty jsou na listech `Interval_podilu` (Wald pro srovnání, Wilson,
skórový test; od 2026-11-27 přesný binomický test B21:B24 nad pravděpodobnostmi
počtů 0–400 ve sloupcích F:G se SUMIF a test chí-kvadrát dvou kategorií B26:B27;
nad 400 pokusů textový výsledek „n nad 400“), `Dva_podily` (Wilsonovy intervaly obou skupin, Newcombův
interval, test se společným podílem a jeho χ² = z²), `Dobra_shoda` (vstupy
B2:C5, CHISQ.DIST.RT, CHISQ.INV.RT a kontrola CHISQ.TEST), `Tabulka` (vstupy
B3:D5; očekávané četnosti, příspěvky, test, V, řádkové podíly, Pearsonova
a standardizovaná rezidua, nepovinně Holm A36:D50; od 2026-11-28 sloupcové podíly
A52:D55, rozdíly f − e A57:D60 a jejich čtverce A62:D65 pro tabulku 9.8), `Mira_souvislosti` (rizika, šance,
poměry, χ², φ s absolutní hodnotou i se znaménkem, nepovinně intervaly B20:B25),
`McNemar` (přesně binomicky i aproximací; bez neshodných dvojic textový výsledek
„nelze“), `Znamenkovy` (vstupy D2:E21 až pro 20 dvojic; rozdíly, počty kladných,
záporných a nulových rozdílů přes COUNTIFS a přesná binomická *p*-hodnota; bez nenulového
rozdílu textový výsledek „nelze“) a nepovinně `Fisher` (HYPGEOM.DIST jen pro přípustné hodnoty, SUMIF).
Žluté vstupy mají výchozí hodnoty výkladu; data cvičení se do nich dosazují.
Simulace 10 000 výběrů k obrázku chí-kvadrát rozdělení je jen v `scripts/kapitola_09.R`
(seed 20261109) a do sešitu nepatří; totéž platí pro přeskupení pilotní tabulky (seed 20261117)
a přesný výpočet pokrytí intervalů. Simulace druhých mocnin *z* (seed 20261116) zanikla
2026-11-27 s obrázkem, který nahradil příklad jednoho podílu.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1 | Slovní zadání; souhrny (průměry kódů) jsou v textu. |
| 2 | `U02_podil` A2:B5; výpočet na listu `Interval_podilu` |
| 3 | Slovní zadání s počty v textu; výpočet na listu `Interval_podilu` |
| 4 | `U04_prozac` A2:C3; skutečné údaje Walshe a kol. podle Howella (s. 146); výpočet na listu `Dva_podily` |
| 5 | `U05_knp` A2:B4; Howellova smyšlená data; část e) na listu `Interval_podilu` se vstupy 30, 75 a `=1/3` |
| 6 | `U06_poradna` A2:C5; výpočet na listu `Dobra_shoda` |
| 7 | `U07_uceni` A2:D4; výpočet na listu `Tabulka` |
| 8, 9 | Slovní zadání. |
| 10 | `U10_add` A2:C3; údaje Howella a Huessyho podle Howella (s. 169) |
| 11 | `U11_nazor` A2:C3; 60 úplných dvojic, 4 neúplné nejsou v tabulce |
| 12 | Slovní zadání s výsledky programu v textu. |
| 13 | `U13_uzkost` A2:C16; patnáct dvojic hodnocení úzkosti (jeden řádek = jeden klient); výpočet na listu `Znamenkovy` |
| 14 | `U07_uceni` A2:D4 (nepovinně; Holm na listu `Tabulka`) |
| 15 | `U10_add` A2:C3 (nepovinně; intervaly na listu `Mira_souvislosti`) |

<a id="kapitola-10"></a>

## Kapitola 10

[Sešit](../data/kapitola_10.xlsx). Kontrola proti výkladu a zadáním: 2026-11-11.

Všechny vstupy vytváří `scripts/kapitola_10.R` (autorské modely s pevnými seedy)
a ukládá je do `tmp/chapter-10-indices/`; generátor sešitu je odtud čte, takže kniha
i sešit používají stejná čísla. Výklad: `Mala_ukazka` A2:C7 (šest studentů, úzkost
a výkon), `Uzkost` A2:C41 (40 studentů), `Stres_spanek` A2:C31 (30 studentů, stres
0–16 a kvalita spánku 1–7, hodně shod), `Male_poradi` A2:C7 (šest studentů se shodami),
`Spanek_k8` A2:C13 (12 úplných dvojic z kapitoly 8), `Skupiny_k8` A2:B43 (dvě nezávislé
skupiny z kapitoly 8 jako kód 0/1 a skór) a `Hodnotitele` A2:C9 (osm esejí).
Řádek je jeden člověk; obě hodnoty téhož člověka jsou ve stejném řádku.

Hotové výpočty: `Kovariance` (vstupy B2:C11, až 10 lidí), `Pearson` (vstupy B2:B4;
B5 kontrolně z listu `Uzkost`), `Spearman` (vstupy B2:C41, až 40 lidí), `Kendall`
(vstupy B2:C7, výpis 15 dvojic), `Prevzorkovani_data` (vstupy B2:C31, právě 30 lidí),
`Permutace` (1 999 přeskupení), `Bootstrap` (1 999 výběrů s vracením a v H2:I8 pevné
výsledky 9 999 opakování jen pro výchozí data, podle upřesnění R71), `Perm_presna`
(všech 720 přiřazení šesti lidí), `Parova_korelace`, `Rpb`, nepovinně `BCa`
a `Dve_korelace`. Pomocné listy `Perm_*` a `Boot_*` obsahují pevné indexy ze seedu
20261109 a z nich odvozené hodnoty a pořadí. Vzorce s TRANSPOZICE uvnitř
SOUČIN.SKALÁRNÍ jsou vzorce dynamického pole (Excel pro Microsoft 365, Excel 2021
a novější). Simulace k obrázkům (výběrové rozdělení *r*, tvary, faktory) a simulace
pokrytí (`scripts/kapitola_10-pokryti.R`) do sešitu nepatří. Totéž platí pro obrázky
a tabulku z revize 2026-11-20 (Anscombův kvartet, Fisherova transformace, druhy odlehlého
pozorování, atenuace, *r*<sub>pb</sub> a *d*, korelační matice s intervaly); tabulka tří
přeskupení používá data listu `Male_poradi` a přiřazení z listu `Perm_presna`. Ani smyšlená data 500 studentů k obrázku překrývání bodů (kvalita spánku a únava,
2026-11-25, [R86](rozhodnuti/kapitola-10.md#r86-prekryvani-bodu)) nemají list: obrázek jen ilustruje
zobrazení a nic se z něj nepočítá.

| Cvičení | List a oblast / povaha zadání |
|---|---|
| 1, 2, 4, 11, 14, 15 | Slovní zadání; potřebná čísla jsou v textu. |
| 3 | `U03` A2:C6; výpočet na listu `Kovariance` |
| 5 | `U05` A2:C8 (pořadí, nikoli hodnoty) |
| 6 | `U06` A2:C9; výpočet na listu `Spearman` |
| 7 | `U07` A2:C6; výpočet na listu `Kendall` (pět lidí) |
| 8 | `U08` A2:C7; výpočet na listech `Kendall` a `Perm_presna` |
| 9, 10 | Souhrny v textu; výpočet na listu `Pearson` |
| 12, 13 | `U12` A2:C31; výpočet po zkopírování do `Prevzorkovani_data` B2:C31 |
| 16 | `U16` A2:C41; student 17 má záměrně nevěrohodný údaj 900 minut |
| 17 | Nepovinně; list `BCa` s výchozími daty |
| 18 | Nepovinně; souhrny podle Cumminga (s. 338–339) na listu `Dve_korelace` |

## Kapitola 12

Kapitola nemá sešit: všechny údaje k jejím otázkám jsou v zadání a počítá se bez Excelu ([R94](rozhodnuti/kapitola-12.md#r94-procvicovani)).

<a id="datasety-jasp"></a>

## Datasety JASP pro kapitolu 11

Osm souborů v `data/kapitola_11/jasp/` a stejně pojmenované verze s řešením v `data/kapitola_11/jasp/reseni/`
(přípona `_reseni`) podle [R90](rozhodnuti/kapitola-11.md#r90-datasety-jasp). Tatáž data bez řešení jsou od
2026-12-09 také ve formátu SPSS v `data/kapitola_11/spss/*.sav` (titulky proměnných, popisky kategorií, úrovně
měření, popisy v dokumentu souboru) a CSV v `data/kapitola_11/csv/*.csv` (čárka, UTF-8, kódy kategorií, prázdná
buňka = chybí) podle [upřesnění R90](rozhodnuti/kapitola-11.md#r90-upresneni-2026-12-09); publikují se s webem. Používá je
[kapitola 11](kapitoly/11-zaklady-jasp.md#mapa-kapitola-11); od 2026-12-07 se data i řešení `.jasp` publikují
s webem (`resources` v `_quarto.yml`), výstupy `.html` zůstávají jen v repozitáři ([R91](rozhodnuti/kapitola-11.md#r91-kapitola-11)). Řádek je jeden člověk; kódy mají české popisky,
proměnné titulky a popisy. Čísla čte generátor `scripts/jasp-datasety.py` ze sešitů kapitol 7–10
a ověřuje je `quarto/_verification/check-jasp.R`. Kontrola proti kapitolám 7–10: 2026-12-04; proti textu kapitoly 11: 2026-12-07, u souborů 02, 06 a 08 znovu 2026-12-14.

| Soubor (*n*) | Proměnné | Původ (sešit, list) | Postup a výsledek shodný s knihou |
|---|---|---|---|
| `01_pilotni_studie` (20) | `skupina`, `uzkost_pred`, `zlepseni` | kap. 9 `Pilot`; kap. 7 `U07_uzkost` | Fisherův test *p* = 0,070; jednovýběrový *t*-test proti 20: *m* = 22,2, *t*(19) = 3,15, *p* = 0,005 |
| `02_spanek_tiz_studenti` (13) | `bezny`, `kratky` (1 chybí); v řešení `rozdil`, `znamenko` (od 2026-12-14 kategorie „běžný > krátký“ a „běžný < krátký“) | kap. 8 `Spanek_par` | Párový *t*-test *t*(11) = 5,07, interval (1,98; 5,02); znaménkový test 11 proti 1: *p* = 0,006 |
| `03_spanek_dve_skupiny` (42) | `skupina`, `pozornost` | kap. 8 `Spanek_skupiny` | Klasický *t*(40) = 2,34, *p* = 0,024; Welchův *t*(13,95) = 1,86, *p* = 0,084 |
| `04_trenink_pozornosti` (32) | `skupina`, `pred`, `po`; v řešení `zmena` | kap. 8 `Trenink` | Rozdíl průměrných změn 2,0, *t*(30) = 0,90, *p* = 0,376, interval (−2,55; 6,55) |
| `05_ochutnavka_caje` (80) | `volba` (4 pozice), `poznal` | kap. 9 `Pozice`; 30 z 80 z textu kap. 9 | Test jednoho podílu 30 z 80 proti 0,25, přesně *p* = 0,0136; dobrá shoda χ²(3) = 10,10, *p* = 0,018 |
| `06_dotaznik_studentu` (200) | `pohlavi`, `rocnik`, `stres`, `strategie` (20 chybí); v řešení `chybi_strategie` | kap. 9 `Stres`, `U07_uceni` | Dva nezávislé podíly a nezávislost χ²(1) = 2,198, *p* = 0,138; homogenita 3 × 3 χ²(4) = 13,17, *p* = 0,010, *V* = 0,19 |
| `07_nazor_na_statistiku` (64) | `pred`, `po` (4 chybí); v řešení `zmena_nazoru` | kap. 9 `U11_nazor` | Závislé podíly, McNemarův test přesně 11 proti 3: *p* = 0,057 |
| `08_uzkost_a_vykon` (40) | `uzkost`, `vykon`, `stres` a `spanek` (10 chybí); v řešení `chybi_stres` | kap. 10 `Uzkost`, `Stres_spanek` | *r* = −0,523, interval (−0,72; −0,25); *r*<sub>s</sub> = −0,48 a τ<sub>b</sub> = −0,38 (*n* = 30) |

**Ruční úpravy řešení** (autor, JASP 0.99.10, 2026-12-07): generátor vytvořil v každém řešení
analýzy z tabulky výše; autor je dále upravil a k řešení uložil výstup analýz jako
`data/kapitola_11/jasp/reseni/<soubor>_reseni.html` (do 2026-12-09 v `data/jasp/reseni/`). Přibyly sloupcový graf (`06_dotaznik_studentu`), popisné
statistiky podle skupin (`03_spanek_dve_skupiny`) a dva bodové grafy z Plot Builderu (`08_uzkost_a_vykon`),
v `02_spanek_tiz_studenti` se změnilo pořadí analýz a v `08_uzkost_a_vykon` titulky korelací;
v `05_ochutnavka_caje`, `01_pilotni_studie` a `04_trenink_pozornosti` přibyly v existujících analýzách grafy,
popis rozdělení a testy předpokladů; `07_nazor_na_statistiku` byl jen znovu uložen. Data a výsledky testů zůstaly stejné.
Závazné jsou nyní ruční verze; generátor je bez výslovné volby nepřepíše.

**Doplnění řešení pro kapitolu 11** (Claude, JASP 0.99.0, 2026-12-07; zálohy předchozích verzí jen v `tmp/`):
do `06_dotaznik_studentu` přibyl vypočítaný sloupec `chybi_strategie` (`ifelse(is.na(strategie), "chybí", "vyplněno")`)
a kontingenční tabulka pohlaví, ročníku a stresu podle něj s řádkovými procenty; do `08_uzkost_a_vykon` sloupec
`chybi_stres` a popisné statistiky úzkosti a výkonu podle něj. Ostatní analýzy se nezměnily; výstupy `.html` obou
řešení byly exportovány znovu. Generátor zná oba sloupce v deklaraci `vypocty` (příznak `i_chybejici`), `--check`
je porovnává s hodnotami v souborech. Analýzy cvičení kapitoly 11 v řešeních nejsou; postup a výsledky jsou
ve sbalených řešeních kapitoly. Oprava 2026-12-08: řešení `01_pilotni_studie` obsahuje tři analýzy (kontingenční
tabulku s Fisherovým testem, analýzu dvou podílů s Fisherovým testem a jednovýběrový *t*-test). Analýza dvou podílů
odpovídá cvičení 3 kapitoly; popisné statistiky podle skupin a tabulka četností z výkladu v řešení nejsou.

**Úpravy řešení 2026-12-14** (Claude, JASP 0.99.0 ovládaný na pozadí; zálohy předchozích verzí jen ve scratchpadu relace): v `02_spanek_tiz_studenti` má sloupec `znamenko` vzorec `ifelse(bezny > kratky, "běžný > krátký", ifelse(bezny < kratky, "běžný < krátký", NA))` místo popisků „kladné“ a „záporné“. Sloupec byl přepočten a binomický test vypisuje kategorie abecedně: „běžný < krátký“ 1 z 12, „běžný > krátký“ 11 z 12, *p* = 0,006 beze změny; řešení i výstup `.html` byly uloženy znovu. JASP 0.99.0 ukládá chybějící hodnotu textového vypočítaného sloupce (student 9) jako prázdný řetězec; `jasp-datasety.py` jej čte jako chybějící údaj. V `06_dotaznik_studentu` JASP při otevření okna **Edit Image** analýzy „Sloupcový graf“, uložené bez stavu, analýzu obnovil; nastavení i popisky os zůstaly, řešení bylo uloženo znovu a výstup `.html` se nezměnil. Řešení `08_uzkost_a_vykon` se nezměnilo; jeho dva bodové grafy z Plot Builderu („Scatterplot úzkost-výkon“ a „Scatterplot stres-spánek“, výchozí jitter 0,3 a průhlednost 0,5, přímka **Linear** s pásem **SE**, české popisky os) slouží výkladu a cvičení 7.

| Soubor | Výklad kapitoly 11 | Cvičení kapitoly 11 |
|---|---|---|
| `01_pilotni_studie` | popisné statistiky a grafy, jednovýběrový *t*-test, Fisherův test | 1, 2a, 3 |
| `02_spanek_tiz_studenti` | vypočítaný sloupec, párový *t*-test, znaménkový test, chybějící údaj v matici | — |
| `03_spanek_dve_skupiny` | *t*-test pro dva nezávislé výběry, Leveneův test | — |
| `04_trenink_pozornosti` | porovnání průměrných změn | 8e |
| `05_ochutnavka_caje` | binomický test, test dobré shody | 4, 8b |
| `06_dotaznik_studentu` | Two Proportions, tabulka 2 × 2 a 3 × 3, sloupcový graf řádkových podílů, kontrola chybění | 2b, 5, 8c |
| `07_nazor_na_statistiku` | tabulka párových dat, přesný McNemarův test | 8a |
| `08_uzkost_a_vykon` | korelace, bodový graf v Plot Builderu, korelační matice, kontrola chybění | 2b, 2c, 6, 7, 8d |

**Nově vytvořené pro tyto soubory** (pevný seed 20261204): situace se čtyřmi šálky k výsledku
30 z 80; spojení ročníku a strategie s pohlavím a stresem u týchž studentů (ročníky 67, 67 a 66,
vedlejší souvislosti *p* > 0,4); přiřazení skórů úzkosti lidem pilotní studie; přiřazení 30 dvojic
stres–spánek ke 40 dvojicím úzkost–výkon tak, aby úzkost a stres souvisely kladně
(*r* mezi 0,40 a 0,48). Proto se z těchto souborů nemají vyvozovat závěry, které nejsou v tabulce.

**Kódování:** ano/zvýšený = 1, ne/nízký = 0, protože analýza Two Proportions považuje za úspěch
vyšší číselný kód; kódy skupin 1 a 2 odpovídají směru odečítání v knize.

**V čem se výstup JASP 0.99.10 liší od knihy** (zápis z 2026-12-04, podklad pro výklad; kapitola 11 tyto odlišnosti vykládá podle JASP 0.99.0, viz [karta kapitoly](kapitoly/11-zaklady-jasp.md#skutecny-obsah-11)):

- Test jednoho podílu má přesný interval (0,269; 0,490), kniha Wilsonův; testuje se zvlášť každá kategorie.
- Rozdíl dvou podílů má Waldův interval (−0,031; 0,231), kniha Newcombův (−0,032; 0,227).
- *r*<sub>s</sub> a τ<sub>b</sub> mají přibližné *p*-hodnoty 0,0073 a 0,0069 (kniha permutačně 0,0070 a 0,0050)
  a intervaly (−0,72; −0,14) a (−0,63; −0,14) (kniha percentilovým bootstrapem (−0,73; −0,13) a (−0,61; −0,10)).
- Tabulka Descriptives u párového testu počítá každou proměnnou ze všech jejích hodnot
  (`bezny`: 13 osob, průměr 50,54), samotný test jen z 12 úplných dvojic.
- Řádek Welchova testu uvádí *d* = 0,70 (odmocnina z průměru obou rozptylů), řádek klasického *d* = 0,80.
- Poměr šancí ve Fisherově testu je v Two Proportions podmíněný odhad 8,15, v tabulce četností 9,33.
- V tabulce 3 × 3 je místo φ údaj NaN; χ² a *V* se počítají běžně.
- McNemarův a znaménkový test v nabídce 0.99.10 nejsou; modul Frequencies 0.96.5, který je v instalaci
  jen jako závislost modulu Classical Tests, už volbu McNemarova testu má. Two Proportions je
  v modulu Classical Tests, který se musí zapnout, a ve verzi 0.95.4 není. Výstup je anglicky.
