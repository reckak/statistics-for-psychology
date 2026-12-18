# Mapa obsahu a návazností učebnice

**Uspořádání dokumentace od 2026-10-13:** tento rozcestník obsahuje celkovou strukturu a tematické návaznosti. Podrobné karty devíti kapitol a samostatný plán pokračování otevírej podle tabulky níže; každá karta propojuje obsah s relevantními zdrojovými kartami. Datum reorganizace není novou kontrolou obsahu kapitol.

**Poslední kontrola mapy: 2026-12-16** (revize a sedm nových dvojic otázek v kapitole 12; 2026-12-15 nová karta kapitoly 12 podle jejího textu; kontrola 2026-12-07: nová karta kapitoly 11 a dotčené řádky rozcestníku podle jejího textu; pozdější dílčí kontroly karet 1–10 uvádějí jejich záhlaví a řádky. Předchozí celková kontrola 2026-11-11 přidala kartu kapitoly 10; tehdy byla karta 9 naposledy 2026-11-09; karta 8 naposledy 2026-11-01 včetně odborné revize;
karta 7 naposledy 2026-10-18, karty 1, 5 a 6 2026-10-12 a 2026-10-15, karty 2–4 2026-10-11). Dokument
popisuje aktuální zdrojové texty jedenácti výkladových kapitol. Kapitola 11
nezavádí nové metody, ale učí provést postupy kapitol 3, 4 a 7–10 v programu JASP; další kapitola není schválena ([plán pokračování](kapitoly/plan-pokracovani.md#plan-dalsi-kapitoly)).
Je autorskou pomůckou pro psaní, revize a plánování; není studentskou
kapitolou ani potvrzením dokončení, odborné bezchybnosti nebo nasazení webu.

Mapa byla sestavena čtením výkladu, zadání i řešení v aktuálních `.qmd`,
nejen z nadpisů nebo původních plánů. U grafů zachycuje jejich účel podle
zařazení, popisků a komentáře v textu; neoznačuje tím novou vizuální kontrolu.
U sešitů mapuje postupy a umístění popsané v kapitolách, nikoli nový běh Excelu.

## Jak mapu používat a udržovat

- **Vysvětleno** znamená, že text objasňuje význam, postup nebo jeho omezení.
  Samotný řešený příklad ještě není samostatným procvičením.
- **Procvičeno** znamená, že dovednost vyžaduje konkrétní závěrečné cvičení;
  jeho číslo je uvedeno v kartě. Neznamená to ověření porozumění na studentech.
- **Zmíněno** označuje orientační odkaz či upozornění bez dostatečného výkladu
  pro samostatné použití. Další kapitola jej nesmí považovat za zvládnuté učivo.
- **Nepovinné** části nejsou předpokladem povinného pokračování. **Odloženo**
  neznamená schváleno pro příští kapitolu. U budoucího obsahu rozlišujeme
  dohodnutý směr, schválený plán a návrhy či otevřené otázky.

Před obsahovou prací přečti kartu dotčené kapitoly i relevantní návaznosti
v rozcestníku, potom příslušné pasáže skutečného textu. Při každé obsahové
změně aktualizuj dotčené oddíly mapy, stav vysvětlení/procvičení, příklady,
hranice učiva a odkazy; při změně návazností také rozcestník a plán pokračování.
Datum karty měň po kontrole jejího souladu s aktuálním textem, nikoli pouze
po změně data v záhlaví. Drobné jazykové opravy bez změny významu aktualizaci
mapy nevyžadují. Pravidlo je součástí [projektových instrukcí](../AGENTS.md).

Mapa zachycuje **existující obsah**, sama jej dodatečně neschvaluje a nenahrazuje
přípravu nové kapitoly. Pokud se skutečný výklad a dohoda rozcházejí, popiš
rozdíl a vyřeš jej podle instrukcí; nepřepisuj plán jako hotový text.
Úplné studentské definice, anglické ekvivalenty a vzorce patří do [slovníčku](../quarto/slovnicek.qmd),
[přehledu značení](../quarto/znaceni.qmd) a [funkcí Excelu](../quarto/excel.qmd).
[SLOVNIK.md](SLOVNIK.md) je hlavní autorský registr terminologických preferencí,
alternativ a významových hranic; čti jej před psaním i při revizi. Nové
schválené názvy a jejich změny aktualizuj současně v registru, studentském
slovníčku a dotčeném výkladu. Tato mapa eviduje jejich zařazení a návaznosti,
nikoli druhý úplný seznam překladů. [ROZHODNUTI.md](ROZHODNUTI.md) eviduje
platné konvence, důvody a doklady dohod,
[ZDROJE.md](ZDROJE.md) podklady a rozsah jejich prostudování,
[quarto/README.md](../quarto/README.md) historii tvorby a ověřování.

**Doprovodný formát od 2026-11-02:** [export pro AI tutora](PROVOZ.md#export-ai-tutora)
přebírá úplné kapitoly 1–6 a celé aktuální přehledy, včetně hesel z kapitol
7–8. Úplný výklad kapitol 7–8 v balíčku není. Jde o převod aktuálních zdrojů,
nikoli změnu rozsahu knihy nebo nové odborné ověření. Stav uložení pluginu
a konkrétních kontrol zachycuje autorská historie.

**Revize tutora schválená 2026-11-03:** export doplňuje plány kapitol 1–6
odvozené z těchto karet a textu a úplný katalog osmi kapitol s dostupností.
Rozsah výkladu knihy se nemění. Hlavní místa obsahu zůstávají v kapitolách
a kartách; [pravidla tutora](../plugins/statistika-pro-psychology-ai-tutor/skills/statistika-tutor/SKILL.md)
a [R63](rozhodnuti/ai-tutor.md#r63-plany-a-konvence-tutora) určují použití plánů.

<a id="usporadani"></a>

## Současné uspořádání

Pořadí určuje [_quarto.yml](../_quarto.yml). Úvod odkazuje také na stažení
PDF celé učebnice (od 2026-11-14, [R80](rozhodnuti/postupy-a-dokumentace.md#r80-pdf-cele-ucebnice)).
Za [úvodem](../index.qmd) je
nečíslovaná stránka [AI tutor: stažení a instalace](../quarto/ai_tutor.qmd)
(od 2026-11-14, [R79](rozhodnuti/ai-tutor.md#r79-vydani-tutora-na-githubu));
odkazuje také na [zásady ochrany soukromí](../tutor/soukromi.html) a
[podmínky používání](../tutor/podminky.html) pluginu pro ChatGPT a Codex.
Tyto samostatné stránky nejsou součástí výkladu. Následuje deset výkladových kapitol; za nimi jsou části „Interaktivní vizualizace“,
„Statistické aplikace“ a „Prezentace s výkladem“, potom [literatura](../quarto/literatura.qmd) a tři výše uvedené přehledy
v pořadí slovníček → značení a vzorce → Excel. Nové výkladové kapitoly
patří před vizualizace, aplikace, prezentace, literaturu a přehledy.

**Interaktivní vizualizace od 2026-11-05** ([R65](rozhodnuti/vizualizace-a-aplikace.md#r65-interaktivni-vizualizace)):
jedna stránka na vizualizaci, nikoli na kapitolu. Vizualizace doplňují
výklad, nezavádějí nové pojmy a nejsou samostatným procvičením ve smyslu
této mapy. V postranní nabídce webu je jejich část ve výchozím stavu sbalená.
Existuje jich čtrnáct, v pořadí podle první navazující kapitoly a oddílu:
[co s rozdělením udělá posun a změna jednotek](../quarto/viz_posun_a_jednotky.qmd)
ke kapitole 3 ([karta](kapitoly/03-poloha-variabilita.md#interaktivni-vizualizace-03)),
[plochy pod normální křivkou](../quarto/viz_normalni_rozdeleni.qmd)
ke kapitole 4 ([karta](kapitoly/04-normalni-rozdeleni.md#interaktivni-vizualizace-04)),
[co znamená pozitivní výsledek testu](../quarto/viz_bayesova_veta.qmd)
(Bayesova věta) a [pravděpodobnost počtu úspěchů](../quarto/viz_binomicke_rozdeleni.qmd)
ke kapitole 5 ([karta](kapitoly/05-pravdepodobnost.md#interaktivni-vizualizace-05)),
[výběrové rozdělení průměru](../quarto/viz_vyberove_rozdeleni_prumeru.qmd)
a [statistická síla](../quarto/viz_statisticka_sila.qmd)
ke kapitole 6 ([karta](kapitoly/06-vyberove-rozdeleni-testovani.md#interaktivni-vizualizace-06)),
[srovnání *t*-rozdělení s normovaným normálním](../quarto/viz_t_rozdeleni.qmd),
[pokrytí intervalu spolehlivosti](../quarto/viz_pokryti_intervalu.qmd)
a [interval spolehlivosti a *p*-hodnota](../quarto/viz_interval_a_test.qmd)
ke kapitole 7 ([karta](kapitoly/07-interval-t-test-ekvivalence.md#interaktivni-vizualizace-07)),
[kdy párování zpřesní odhad průměrného rozdílu](../quarto/viz_prinos_parovani.qmd),
[co znamená rozdíl o *d* směrodatných odchylek](../quarto/viz_cohenovo_d.qmd)
a [co prozradí dva intervaly vedle sebe o rozdílu průměrů](../quarto/viz_dva_intervaly.qmd)
ke kapitole 8 ([karta](kapitoly/08-porovnani-dvou-prumeru.md#interaktivni-vizualizace-08)),
[proč odhadujeme podíl Wilsonovým intervalem](../quarto/viz_interval_podilu.qmd)
(Waldův a Wilsonův interval a jejich přesné pokrytí),
[jak daleko je tabulka četností od nezávislosti](../quarto/viz_chi_kvadrat.qmd)
(test chí-kvadrát) a [co říkají rozdíl podílů, poměr rizik a poměr šancí o téže tabulce](../quarto/viz_miry_souvislosti.qmd)
ke kapitole 9 ([karta](kapitoly/09-podily-kategorialni-data.md#interaktivni-vizualizace-09))
a [jak tvar mraku bodů souvisí s korelačním koeficientem](../quarto/viz_korelace.qmd)
ke kapitole 10 ([karta](kapitoly/10-korelace.md#interaktivni-vizualizace-10); regrese a *r*² jen ve vizualizaci).
Náměty dalších jsou jen otevřeným návrhem v [plánu pokračování](kapitoly/plan-pokracovani.md#plan-vizualizace).

**Statistické aplikace od 2026-11-25** ([R87](rozhodnuti/vizualizace-a-aplikace.md#r87-statisticke-aplikace)):
jedna stránka na aplikaci, která počítá probraný postup pro data zadaná
studentem a shrnuje jeho princip, předpoklady a vzorce s odkazy do kapitol.
Aplikace nezavádějí nové pojmy (s výjimkou schválených postupů: pravidla oboustranné
přesné *p*-hodnoty, skórového testu nenulového rozdílu δ₀, přesného nepodmíněného
testu s intervalem a pojmů diagnostiky normality a intervalu pro *d* v testu jednoho průměru) a nejsou samostatným procvičením ve smyslu této mapy.
V postranní nabídce je část ve výchozím stavu sbalená. Existují pilotní
[test jednoho podílu](../quarto/app_jeden_podil.qmd) ke kapitolám 6 a 9
([karta 6](kapitoly/06-vyberove-rozdeleni-testovani.md#aplikace-06),
[karta 9](kapitoly/09-podily-kategorialni-data.md#aplikace-09)) a
[test dvou podílů](../quarto/app_dva_podily.qmd) ke kapitole 9 s testovaným rozdílem δ₀
a doplňkovým přesným intervalem podle Agrestiho a Mina
([karta 9](kapitoly/09-podily-kategorialni-data.md#aplikace-09-dva-podily)) a
[test jednoho průměru](../quarto/app_jeden_prumer.qmd) ke kapitolám 6–8 s testem ekvivalence,
párovými daty, Cohenovým *d* s intervaly a diagnostikou normality
([karta 7](kapitoly/07-interval-t-test-ekvivalence.md#aplikace-07)); další aplikace
se schvalují samostatně ([plán](kapitoly/plan-pokracovani.md#plan-aplikace)).

**Prezentace s výkladem od 2026-12-16** ([R96](rozhodnuti/postupy-a-dokumentace.md#r96-prezentace-s-vykladem)):
jedna stránka na kapitolu se snímky prezentace, podrobnými poznámkami a zvukovým výkladem
synchronizovaným se snímky; závěrečné procvičování prezentace je bez zvuku a s řešeními
ve sbalených blocích. Stránky nezavádějí nové pojmy a nejsou samostatným procvičením ve smyslu
této mapy. Pilotem byla [kapitola 10](../quarto/prezentace_10.qmd)
([karta](kapitoly/10-korelace.md#prezentace-10)), od 2026-12-18 mají stránku i kapitoly 1–9 (odkazy
v jejich kartách); další kapitoly vznikají jen na vyžádání.
Čísla v této mapě
jsou autorské orientační údaje; studentské křížové odkazy nadále používají
stabilní identifikátory Quarta.

| Kapitola / karta | Úloha v návaznosti | Samostatná cvičení |
|---|---|---|
| [1. Od psychologické otázky k datům](kapitoly/01-otazka-data.md#mapa-kapitola-01) | Význam údajů, výzkumné závěry, měření a příprava matice. | 8 konceptuálních a praktických úloh. |
| [2. Četnosti, rozdělení dat a jejich zobrazení](kapitoly/02-cetnosti.md#mapa-kapitola-02) | Od jednotlivých záznamů k zastoupení hodnot a grafům. | 10 úloh, z toho závěrečná změna vstupů v Excelu. |
| [3. Ukazatele polohy, variability a tvaru](kapitoly/03-poloha-variabilita.md#mapa-kapitola-03) | Číselná shrnutí polohy, variability a tvaru, jejich volba, výpočet, omezení a reportování. | 13 základních a 3 nepovinné úlohy. |
| [4. Normální rozdělení a standardní skóry](kapitoly/04-normalni-rozdeleni.md#mapa-kapitola-04) | Relativní poloha, modelové podíly a kvantily, standardní škály a posouzení modelu. | 10 úloh včetně tvorby Q–Q grafu. |
| [5. Pravděpodobnost](kapitoly/05-pravdepodobnost.md#mapa-kapitola-05) | Pravidla pro jevy, podmínění a Bayesova věta; rozdělení pravděpodobnosti, binomický model a jeho normální aproximace. | 12 úloh, z toho dvě v Excelu. |
| [6. Výběrové rozdělení a testování hypotéz](kapitoly/06-vyberove-rozdeleni-testovani.md#mapa-kapitola-06) | Kolísání výsledků mezi výběry, směrodatná chyba, zákon velkých čísel a centrální limitní věta; princip testu, p-hodnota, chyby a síla, velikost účinku, binomický test a z-test. | 12 základních a 4 nepovinné úlohy; pět základních vyžaduje Excel. |
| [7. Interval spolehlivosti, t-test a test ekvivalence](kapitoly/07-interval-t-test-ekvivalence.md#mapa-kapitola-07) | Odhad populačního průměru s nejistotou při známé i neznámé σ, t-rozdělení, jednovýběrový t-test, vztah intervalu a p-hodnoty, test ekvivalence pomocí 90% intervalu a čtyři kombinace výsledků. | 12 základních a 2 nepovinné úlohy; pět základních vyžaduje Excel. |
| [8. Porovnání dvou průměrů: párová data a nezávislé skupiny](kapitoly/08-porovnani-dvou-prumeru.md#mapa-kapitola-08) | Párová data a neúplné dvojice, párový t-test, podmíněný přínos párování; rozdíl dvou nezávislých průměrů, klasický a Welchův t-test (doporučení podle velikostí skupin, robustnost); Cohenovo *d*; intervaly vedle sebe; změna ve dvou skupinách s aktivní kontrolou; ekvivalence dvou skupin. Nepovinně korelace obou měření a variabilita rozdílů (přesunuto z kap. 10) a interval pro *d*. | 12 základních a 2 nepovinné úlohy; tři základní vyžadují Excel. |
| [9. Podíly a kategoriální data](kapitoly/09-podily-kategorialni-data.md#mapa-kapitola-09) | Interval pro podíl (Wilson) a pro rozdíl podílů (Newcombe), dobrá shoda, test jednoho podílu přesně z binomického a přibližně z normálního a chí-kvadrát rozdělení, nezávislost a homogenita, řádkové podíly a rezidua, předpoklady, Fisherův test a simulovaná *p*-hodnota, rozdíl podílů, poměr rizik a šancí, φ a V, McNemarův a znaménkový test. | 13 základních a 2 nepovinné úlohy; sedm základních vyžaduje Excel. |
| [10. Korelace](kapitoly/10-korelace.md#mapa-kapitola-10) | Bodový graf (včetně překrývání bodů, jitteru a průhlednosti), kovariance, Pearsonovo *r*, Spearmanův koeficient, Kendallovo τ<sub>a</sub> a τ<sub>b</sub>; test a Fisherův interval pro *r*; permutační test a percentilový bootstrapový interval pro pořadové koeficienty; vlivy na korelaci, volba a zpráva; *r*<sub>pb</sub> a φ. Vizualizace korelace v bodovém grafu (od 2026-11-23). | 16 základních a 2 nepovinné úlohy; osm vyžaduje Excel, dvě s dynamickými poli. |
| [11. Základy práce s JASP](kapitoly/11-zaklady-jasp.md#mapa-kapitola-11) | Ovládání JASP 0.99.0: otevření a uložení dat, nastavení, úroveň měření a popis proměnných, vypočítaný sloupec (`ifelse`, `is.na`), kontrola chybějících údajů a možného zkreslení; popisné statistiky a grafy včetně sloupcového grafu podílů pro srovnání skupin a bodového grafu s jitterem a přímkou v Plot Builderu (přímka jako podmíněný průměr, pás jako nejistota její polohy); jednovýběrový, párový a nezávislý *t*-test, znaménkový, binomický, dobrá shoda, dva podíly, kontingenční tabulky, Fisherův a McNemarův test, korelace; údaje výstupu počítané jinak než v knize (Clopperův–Pearsonův a Waldův interval, podmíněný odhad poměru šancí, přibližná *p*-hodnota pořadových koeficientů); Leveneův a Shapirův–Wilkův test jen jako doplněk. Nové metody nezavádí. | 8 úloh, z toho 6 v JASP. |
| [12. Procvičování před zápočtovým testem](kapitoly/12-procvicovani.md#mapa-kapitola-12) | Otázky ke kapitolám 1–10 ve formátu testu bez Excelu a kalkulačky, s novými příklady a okamžitou zpětnou vazbou; přehled vztahů potřebných zpaměti. Učivo nezavádí. | 70 uzavřených a 70 otevřených otázek, z toho čtyři obrázkové. |
| [Plán pokračování](kapitoly/plan-pokracovani.md#plan-dalsi-kapitoly) | Po kapitole 12 není schválen směr ani rozsah další kapitoly. | — |

<a id="tematicky-rozcestnik"></a>

## Tematický rozcestník napříč knihou

Číslo úlohy vždy patří kapitole uvedené před ním. Podrobné popisy úloh
jsou v odkazovaných kartách kapitol; jejich řešení zůstávají ve studentském textu.

| Téma | První vysvětlení a rozvoj | Procvičení a hranice návaznosti |
|---|---|---|
| Případ, proměnná, hodnota, konstanta | [1: proměnné](../quarto/kapitola_01.qmd#sec-promenne); [2: co počítáme](../quarto/kapitola_02.qmd#sec-co-pocitame). | 1/1, 1/8; počet řádků není automaticky počet různých lidí. |
| Populace, výběr a zobecnění | [1: populace a výběr](../quarto/kapitola_01.qmd#sec-populace-vyber); [4: referenční skupina](../quarto/kapitola_04.qmd#sec-referencni-skupina); [6: tři úrovně](../quarto/kapitola_06.qmd#sec-tri-urovne) a [hypotézy](../quarto/kapitola_06.qmd#sec-vyzkumna-statisticka). | 1/2–4, 4/1 a 10, 5/3; kapitola 5 odlišuje nezávislost v tabulce výběru od nezávislosti v populaci. Kapitola 6 odlišuje rozdělení v populaci, v jednom výběru a výběrové rozdělení (6/1) a vykládá princip testu. Kapitola 7 vykládá [intervalový odhad](../quarto/kapitola_07.qmd#sec-bodovy-intervalovy) a [pevnou normu jako referenci](../quarto/kapitola_07.qmd#sec-meze-ekvivalence) (7/1–3, 12c). Kapitola 8 [odlišuje párová data a nezávislé skupiny](../quarto/kapitola_08.qmd#sec-parova-nezavisla) podle uspořádání studie (8/1). |
| Souvislost, příčina, role proměnných a validita | [1: souvislost a příčina](../quarto/kapitola_01.qmd#sec-souvislost-pricina); [nepovinné pedagogické příklady](../quarto/kapitola_01.qmd#souvislost-pedagogicka). | 1/3–4; společná příčina a výběr podle společného následku jsou názorně porovnány v nepovinném rozšíření, bez samostatného cvičení a bez formální kauzální analýzy. Kapitola 6 se k uspořádání studie vrací ve [věcné interpretaci testu](../quarto/kapitola_06.qmd#sec-zaver-testu) (6/9e, 6/11a). Kapitola 10 vrací souvislost a příčinu u korelace ([souvislost není příčina](../quarto/kapitola_10.qmd#sec-souvislost-pricina-10), 10/2c, 10/15). Kapitola 8 rozebírá měření před a po bez kontrolní skupiny ([anorexie](../quarto/kapitola_08.qmd#sec-co-parovani-neresi)) a [změnu ve dvou skupinách](../quarto/kapitola_08.qmd#sec-zmena-dvou-skupin) s náhodným přiřazením (8/2d, 8/9, 8/11). |
| Měření, konstrukt, škály a význam transformací | [1: měření](../quarto/kapitola_01.qmd#sec-mereni), [rozsah ukazatele](../quarto/kapitola_01.qmd#sec-rozsah-ukazatele), [reliabilita a validita měření](../quarto/kapitola_01.qmd#sec-reliabilita-validita) a [úrovně](../quarto/kapitola_01.qmd#sec-urovne); [3: volba statistik](../quarto/kapitola_03.qmd#sec-komunikace-statistik); [4: standardní skóry](../quarto/kapitola_04.qmd#sec-standardni-skory). | 1/5–6 a 9, 3/4, 4/7; číselný převod nezmění měřený konstrukt. Reliabilita a validita pojmově, bez koeficientů ([R55](rozhodnuti/kapitola-01.md#r55-reliabilita-validita)); kapitola 7 na ně odkazuje. |
| Chyba, zkreslení a výběrová variabilita | [1: nejistota](../quarto/kapitola_01.qmd#sec-nejistota); [3: korekce rozptylu](../quarto/kapitola_03.qmd#sec-korekce-rozptylu); [4: Q–Q](../quarto/kapitola_04.qmd#sec-qq-graf); [6: směrodatná chyba](../quarto/kapitola_06.qmd#sec-smerodatna-chyba) a [pět pojmů](../quarto/kapitola_06.qmd#sec-pet-pojmu). | 1/7, 3/6, 4/4 a 10, 5/2, 8 a 11; kapitola 5 ukazuje kolísání relativní četnosti a směrodatnou odchylku podílu. Kapitola 6 vykládá výběrové rozdělení, směrodatnou chybu, její odhad a výběrovou chybu systematicky (6/1–6); viz samostatný řádek níže. |
| Datová matice, ID, chybění a platné údaje | [1: matice](../quarto/kapitola_01.qmd#sec-datova-matice); [2: jmenovatel](../quarto/kapitola_02.qmd#sec-jmenovatel); [3: Excel](../quarto/kapitola_03.qmd#sec-excel-poloha). | 1/8, 2/3 a 10, 3/12; bez výkladu imputace. Kapitola 8 vykládá [neúplné dvojice](../quarto/kapitola_08.qmd#sec-neuplne-dvojice) v párových datech (8/1f, 8/3). Kapitola 11 ukazuje v JASP [kódy chybění a vyřazené případy](../quarto/kapitola_11.qmd#sec-jasp-chybejici), prohlédnutí několika případů v matici a porovnání případů s chybějícím údajem s ostatními proměnnou z `is.na` ([kontingenční tabulka](../quarto/kapitola_11.qmd#sec-jasp-chybejici-strategie), [korelace](../quarto/kapitola_11.qmd#sec-jasp-chybejici-korelace)) a vyřazení po dvojicích a úplných případů (11/5d, 11/7d); bez typologie chybění a imputace. |
| Četnosti, podíly a procenta | [2: četnosti](../quarto/kapitola_02.qmd#sec-od-zaznamu-k-cetnostem) a [podíly](../quarto/kapitola_02.qmd#sec-relativni-cetnost); [4: modelové plochy](../quarto/kapitola_04.qmd#sec-plochy-normalniho). | 2/1–4 a 9–10, 4/3–6; pozorované a modelové podíly mají odlišnou oporu. |
| Indexy, sumace a matematické mezikroky | [2: indexy](../quarto/kapitola_02.qmd#sec-relativni-cetnost) a [sumace](../quarto/kapitola_02.qmd#sec-sumace); [3: těsný zápis násobení](../quarto/kapitola_03.qmd#sec-prumer), [3: absolutní hodnota](../quarto/kapitola_03.qmd#sec-prumerna-absolutni), [mocniny](../quarto/kapitola_03.qmd#sec-rozptyl), [odmocnina](../quarto/kapitola_03.qmd#sec-smerodatna-odchylka). | 2/2, 3/5; logaritmus a vyšší momenty pouze nepovinně. |
| Kumulace, kvantil a percentilové pořadí | [2: kumulace](../quarto/kapitola_02.qmd#sec-kumulativni-cetnosti); [3: kvantily](../quarto/kapitola_03.qmd#sec-kvantily) a [pořadí](../quarto/kapitola_03.qmd#sec-percentilove-poradi); [4: distribuční funkce](../quarto/kapitola_04.qmd#sec-distribucni-funkce) a [modelový percentil](../quarto/kapitola_04.qmd#sec-normalni-kvantil). | 2/4, 3/3–4, 4/4–5; interpolace, inkluzivní pořadí a polohy Q–Q nejsou jeden algoritmus. |
| Intervaly, histogram a hustota | [2: intervaly](../quarto/kapitola_02.qmd#sec-tridni-intervaly) a [histogram](../quarto/kapitola_02.qmd#sec-histogram); [4: hustota](../quarto/kapitola_04.qmd#sec-hustota). | 2/5–6 a 10, 4/3 a 6; nestejné šířky jsou ve 2 nepovinné, plocha se ve 4 vysvětluje znovu. |
| Tvar, chvosty, vrcholy a odlehlá pozorování | [2: tvar](../quarto/kapitola_02.qmd#sec-tvar-rozdeleni); [3: střed a tvar](../quarto/kapitola_03.qmd#sec-stred-tvar), [boxplot](../quarto/kapitola_03.qmd#sec-boxplot); [4: diagnostické grafy](../quarto/kapitola_04.qmd#sec-qq-odchylky). | 2/7, 3/1, 9 a 13, 4/9–10; šikmost a exces povinně jako [ukazatele tvaru](../quarto/kapitola_03.qmd#sec-ukazatele-tvaru) (význam, SKEW/KURT; [R47](rozhodnuti/kapitola-03.md#r47-ukazatele-tvaru)) a ve srovnání s Q–Q grafy v kap. 4, vzorce momentů pouze nepovinně (3/15). |
| Poloha, variabilita a robustní shrnutí | [3: střed](../quarto/kapitola_03.qmd#sec-stred-rozdeleni), [rozptyl](../quarto/kapitola_03.qmd#sec-odchylky-rozptyl), [odolnost](../quarto/kapitola_03.qmd#sec-odolne-shrnuti). | 3/1–2 a 5–9; 4 používá průměr a SD, nikoli nepovinné momenty jako předpoklad. |
| Pravděpodobnost, jevy a pravidla počítání | [4: plocha jako pravděpodobnost](../quarto/kapitola_04.qmd#sec-hustota); [5: pojetí](../quarto/kapitola_05.qmd#sec-pojeti-pravdepodobnosti), [jevy](../quarto/kapitola_05.qmd#sec-jevy), [součtové pravidlo](../quarto/kapitola_05.qmd#sec-souctove-pravidlo). | 5/1–2, 4 a 12; ve 4 jen propojení modelového podílu s pravděpodobností. Množinový formalismus a axiomy se nevykládají. |
| Podmínění, nezávislost a Bayesova věta | [5: tabulka](../quarto/kapitola_05.qmd#sec-kontingencni-tabulka), [podmínění](../quarto/kapitola_05.qmd#sec-podminena), [nezávislost](../quarto/kapitola_05.qmd#sec-nezavislost), [Bayes](../quarto/kapitola_05.qmd#sec-bayes). | 5/3–7 a 12. Inferenci o nezávislosti v populaci vykládá kapitola 9: [očekávané četnosti ze součinového pravidla](../quarto/kapitola_09.qmd#sec-ocekavane-tabulka), [test nezávislosti a homogenity](../quarto/kapitola_09.qmd#sec-nezavislost-homogenita) (9/7–8). Simpsonův paradox jen nepovinně. |
| Kategoriální data, podíly a testy chí-kvadrát | [9: kategoriální data](../quarto/kapitola_09.qmd#sec-kategorialni-data), [Wilsonův interval](../quarto/kapitola_09.qmd#sec-wilson), [dva podíly](../quarto/kapitola_09.qmd#sec-dva-podily), [dobrá shoda](../quarto/kapitola_09.qmd#sec-dobra-shoda), [chí-kvadrát rozdělení](../quarto/kapitola_09.qmd#sec-chi-rozdeleni), [jeden podíl třemi rozděleními](../quarto/kapitola_09.qmd#sec-tri-rozdeleni), [rezidua](../quarto/kapitola_09.qmd#sec-rezidua), [předpoklady a Fisherův test](../quarto/kapitola_09.qmd#sec-predpoklady-09), [McNemarův test](../quarto/kapitola_09.qmd#sec-mcnemar). | 9/1–12; Waldův interval jen jako mezikrok; Holmova korekce, výpočet Fisherova testu, kappa a souhrn studií nepovinně (9/13). Věrohodnostní poměr, Mantelův–Haenszelův test a logistická regrese vyloženy nejsou. |
| Korelace, pořadové koeficienty a převzorkování | [10: bodový graf](../quarto/kapitola_10.qmd#sec-bodovy-graf), [kovariance](../quarto/kapitola_10.qmd#sec-kovariance), [Pearsonovo r](../quarto/kapitola_10.qmd#sec-pearsonovo-r) (nepovinně dříve v [8: variabilita rozdílů](../quarto/kapitola_08.qmd#rozsireni-rozptyl-rozdilu-08)), [Spearman](../quarto/kapitola_10.qmd#sec-spearman), [Kendall](../quarto/kapitola_10.qmd#sec-kendall), [test a interval](../quarto/kapitola_10.qmd#sec-test-interval-r), [permutační test](../quarto/kapitola_10.qmd#sec-permutacni-test), [bootstrap](../quarto/kapitola_10.qmd#sec-bootstrap), [co mění korelaci](../quarto/kapitola_10.qmd#sec-co-meni-korelaci). | 10/1–16; BCa a dvě korelace nepovinně (10/17–18). Bootstrap a permutace jen pro korelace; regrese, *r*², parciální korelace a intervaly pro *r*<sub>s</sub> a τ ze vzorců vyloženy nejsou. Kapitola 10 navazuje na φ z kapitoly 9 v [oddílu o dichotomických proměnných](../quarto/kapitola_10.qmd#sec-dichotomicka) a na párová data z kapitoly 8 v [oddílu o relativním postavení](../quarto/kapitola_10.qmd#sec-postaveni-zmena). [Připomenutí](../quarto/kapitola_10.qmd#rozsireni-rozptyl-rozdilu) zahrnuje zjednodušení rozptylu rozdílů při shodných směrodatných odchylkách. |
| Chyby pravděpodobnostního úsudku | [5: hráčský klam](../quarto/kapitola_05.qmd#sec-dlouha-rada), [konjunkční klam](../quarto/kapitola_05.qmd#sec-konjunkcni-klam), [zanedbání základních četností](../quarto/kapitola_05.qmd#sec-dve-prevalence). | 5/2, 5 a 7; vykládají se u pravidla, které porušují, ne jako přehled heuristik. Kapitola 6 přidává [záměnu p-hodnoty za pravděpodobnost hypotézy](../quarto/kapitola_06.qmd#sec-zaver-parkovani) a čtení nezamítnutí jako důkazu (6/11b). |
| Náhodná proměnná, binomický model a aproximace | [5: rozdělení pravděpodobnosti](../quarto/kapitola_05.qmd#sec-nahodna-promenna), [kombinace](../quarto/kapitola_05.qmd#sec-kombinace), [binomické rozdělení](../quarto/kapitola_05.qmd#sec-binomicke), [aproximace](../quarto/kapitola_05.qmd#sec-normalni-aproximace). | 5/8–12; obecná střední hodnota a variace jen nepovinně; binomický test je vyložen až v kapitole 6 ([řešený příklad](../quarto/kapitola_06.qmd#sec-binomicky-test), 6/8). |
| Výběrové rozdělení, směrodatná chyba, zákon velkých čísel a centrální limitní věta | [6: podíl](../quarto/kapitola_06.qmd#sec-rozdeleni-podilu), [devět výběrů a simulace](../quarto/kapitola_06.qmd#sec-vyberove-rozdeleni-prumeru), [směrodatná chyba](../quarto/kapitola_06.qmd#sec-chyba-prumeru) a [její odhad](../quarto/kapitola_06.qmd#sec-odhad-chyby), [zákon velkých čísel](../quarto/kapitola_06.qmd#sec-zakon-velkych-cisel), [centrální limitní věta](../quarto/kapitola_06.qmd#sec-clv-zneni), [řešený výpočet](../quarto/kapitola_06.qmd#sec-vypocet-prumeru). | 6/1–6; odvození σ/√n nepovinně. Směrodatná chyba rozdílu dvou průměrů je v kapitole 6 simulací a odvozením (nepovinně), obecně povinně v [kapitole 8](../quarto/kapitola_08.qmd#sec-rozdil-nezavislych). Bootstrap vyložen není; t-rozdělení a intervaly viz samostatný řádek kapitoly 7. |
| Interval spolehlivosti, t-rozdělení a test ekvivalence | [7: bodový a intervalový odhad](../quarto/kapitola_07.qmd#sec-bodovy-intervalovy), [interval při známé σ](../quarto/kapitola_07.qmd#sec-interval-zname-sigma), [šířka](../quarto/kapitola_07.qmd#sec-sirka-intervalu), [t-rozdělení](../quarto/kapitola_07.qmd#sec-t-rozdeleni), [interval a p-hodnota](../quarto/kapitola_07.qmd#sec-interval-a-p) včetně [tří cest k rozhodnutí](../quarto/kapitola_07.qmd#sec-tri-cesty), [pásmo](../quarto/kapitola_07.qmd#sec-pasmo-ekvivalence) a [test ekvivalence](../quarto/kapitola_07.qmd#sec-test-ekvivalence). | 7/1–14; p-hodnoty TOST a noninferiorita nepovinně (7/13–14); odolnost *t*-testu vůči nenormalitě a superiorita nepovinně bez cvičení. Kapitola 8 přidává interval pro [párový rozdíl](../quarto/kapitola_08.qmd#sec-parovy-t-test) a [rozdíl dvou průměrů](../quarto/kapitola_08.qmd#sec-klasicky-t-test), [čtení dvou intervalů vedle sebe](../quarto/kapitola_08.qmd#sec-dva-intervaly) a [ekvivalenci dvou skupin](../quarto/kapitola_08.qmd#sec-ekvivalence-skupin) (8/2–3, 5–6, 8, 10). Kapitola 9 přidává [Wilsonův interval pro podíl](../quarto/kapitola_09.qmd#sec-wilson) a [Newcombův interval pro rozdíl podílů](../quarto/kapitola_09.qmd#sec-newcombe) (9/2–4, 12). Bootstrap a bayesovské intervaly vyloženy nejsou. |
| Testování hypotéz, chyby rozhodnutí a statistická síla | [6: hypotézy a směr](../quarto/kapitola_06.qmd#sec-hypotezy), [p-hodnota a pravidlo](../quarto/kapitola_06.qmd#sec-p-hodnota), [chyby a síla](../quarto/kapitola_06.qmd#sec-chyby-sila), [dva testy](../quarto/kapitola_06.qmd#sec-dva-testy), [meze](../quarto/kapitola_06.qmd#sec-meze-testovani). | 6/7–12; výpočet síly nepovinně (6/13), test jako screening nepovinně (6/14), mylné představy o *p*-hodnotě a rozdělení *p*-hodnot s volbou hladiny nepovinně (6/15–16). Kapitola 7 přidává [jednovýběrový t-test](../quarto/kapitola_07.qmd#sec-t-test) a [test ekvivalence](../quarto/kapitola_07.qmd#sec-test-ekvivalence) (7/6–7, 7/10–13). Kapitola 8 přidává [párový](../quarto/kapitola_08.qmd#sec-parovy-t-test), [klasický](../quarto/kapitola_08.qmd#sec-klasicky-t-test) a [Welchův](../quarto/kapitola_08.qmd#sec-welch) t-test a [porovnání změn](../quarto/kapitola_08.qmd#sec-rozdil-zmen) místo dvou samostatných testů (8/2–6, 9, 11). Kapitola 9 přidává [testy chí-kvadrát](../quarto/kapitola_09.qmd#sec-chi-rozdeleni), [Fisherův exaktní test](../quarto/kapitola_09.qmd#sec-fisher) a [McNemarův test](../quarto/kapitola_09.qmd#sec-mcnemaruv-test) (9/4–7, 11–12); Holmova korekce jen nepovinně u reziduí (9/13). Plánování velikosti výběru vyloženo není. |
| Velikost účinku a tři významnosti | [6: významnosti](../quarto/kapitola_06.qmd#sec-tri-vyznamnosti), [velikost účinku](../quarto/kapitola_06.qmd#sec-velikost-ucinku-jednotky), [závěr testu](../quarto/kapitola_06.qmd#sec-zaver-testu). | 6/11–12; standardizovaný rozdíl průměrů jen nepovinně a bez slovních pásem. Kapitola 7 [odlišuje statisticky a věcně významný výsledek pomocí pásma ekvivalence](../quarto/kapitola_07.qmd#sec-ctyri-kombinace) (7/9–12); hranice v původních jednotkách, standardizované hranice vyloženy nejsou. Kapitola 8 zavádí povinně [Cohenovo d](../quarto/kapitola_08.qmd#sec-cohenovo-d) pro nezávislé skupiny a u párových dat volbu jmenovatele (8/5c, 8/7); varianty standardizace, Hedgesova korekce a pásma jen nepovinně (8/14). Kapitola 9 zavádí [rozdíl podílů, poměr rizik a poměr šancí](../quarto/kapitola_09.qmd#sec-velikost-souvislosti) a [φ a Cramérovo V](../quarto/kapitola_09.qmd#sec-phi-v) bez slovních pásem (9/7, 10; intervaly pro poměry nepovinně 9/14). |
| Rozmanitost kategorií a entropie | [3: entropie](../quarto/kapitola_03.qmd#sec-entropie). | 3/11 slovně; 3/13 nepovinný výpočet; nejde o úplný výklad teorie informace. |
| Lineární a nelineární transformace | [3: změna škály](../quarto/kapitola_03.qmd#sec-zmena-skaly); [4: standardizace](../quarto/kapitola_04.qmd#sec-standardizace) a [normalizace](../quarto/kapitola_04.qmd#sec-normalizace). | 3/10, 4/1–2 a 7–8; normalizace přes pořadí vysvětlena principem, bez algoritmu tvorby norem. |
| Statistika, parametr, data a model | [3: souhrnné ukazatele](../quarto/kapitola_03.qmd#sec-poloha-variabilita) a [popis/model](../quarto/kapitola_03.qmd#sec-popis-a-model); [4: normální model](../quarto/kapitola_04.qmd#sec-normalni-model). | 3/11, 4/3–5 a 10, 5/8; kapitola 5 přidává rozdělení pravděpodobnosti diskrétní proměnné a parametr π. Normální model nepředstavuje obecnou teorii rozdělení. Kapitola 6 vykládá [statistiku jako náhodnou proměnnou](../quarto/kapitola_06.qmd#sec-statistika-jako-promenna) s výběrovým rozdělením (6/1–2). |
| Kritické čtení grafu a sdělení výsledku | [2: zavádějící grafy](../quarto/kapitola_02.qmd#sec-zavadejici-grafy); [3: reportování](../quarto/kapitola_03.qmd#sec-reportovani-apa); [4: přiměřenost modelu](../quarto/kapitola_04.qmd#sec-primerenost-modelu). | 2/6–9, 3/12, 4/10; APA značky jsou vymezenou výjimkou, výpočetní značení se nemění. Kapitola 6 přidává [formulace závěrů testu](../quarto/kapitola_06.qmd#sec-zaver-testu) ve dvou krocích (6/11); reportování testů podle APA nezavádí. Kapitola 7 přidává [ukázku zprávy](../quarto/kapitola_07.qmd#sec-ukazka-sdeleni) s intervalem, t-testem a testem ekvivalence (bez samostatného cvičení). Kapitola 8 přidává [ukázky zpráv](../quarto/kapitola_08.qmd#sec-ukazka-sdeleni-08) pro párový a Welchův test a [graf dvou intervalů](../quarto/kapitola_08.qmd#sec-dva-intervaly) jako častý zdroj chybného čtení (8/8, 8/12b). Kapitola 11 převádí u každé analýzy výstup JASP do české zprávy podle APA (desetinná čárka, výběr řádků, uvedení metody intervalu; 11/1, 11/3d, 11/5e, 11/6c). |
| Práce ve statistickém programu (JASP) | [11: okno a moduly](../quarto/kapitola_11.qmd#sec-jasp-okno), [soubory a přenos výsledků](../quarto/kapitola_11.qmd#sec-jasp-soubory), [nastavení](../quarto/kapitola_11.qmd#sec-jasp-nastaveni), [proměnné](../quarto/kapitola_11.qmd#sec-jasp-promenne), [vypočítaný sloupec](../quarto/kapitola_11.qmd#sec-jasp-vypocet), [popisné statistiky a grafy](../quarto/kapitola_11.qmd#sec-jasp-popis) a analýzy kapitol 7–10. | 11/1–7; nové metody nezavádí. Údaje výstupu počítané jinak než v knize (Clopperův–Pearsonův a Waldův interval, podmíněný odhad poměru šancí, přibližná *p*-hodnota pořadových koeficientů) kapitola pojmenuje a odkáže na postup knihy; Leveneův a Shapirův–Wilkův test jen jako doplněk grafů (11/7e). McNemarův a znaménkový test přes binomický test na vypočítaném sloupci. |
