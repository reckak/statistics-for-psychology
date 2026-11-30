# Scénář k prezentaci kapitoly 10

Připraveno 2026-11-30. Pro syntézu použijte pouze
[mluvený text v UTF-8](kapitola_10_korelace_scenar.txt).
Tento dokument ani [manifest](kapitola_10_korelace_scenar_manifest.json)
se nepředčítají.

Scénář doprovází **snímky 1–47** aktuální
[prezentace](kapitola_10_korelace.pptx), včetně titulku, obsahu, pěti předělů
(snímky 3, 11, 17, 24 a 39) a řešených příkladů. Vychází z podrobných
[poznámek v DOCX](kapitola_10_poznamky.docx). Vynechává závěrečné
procvičování na snímcích 48–55 (předěl, šest úloh a práce v Excelu), otázky
k zamyšlení a jejich odpovědi, organizační pokyny a bibliografické zápisy.
Jména autorů citovaných učebnic neuvádí; kde poznámky přebírají jejich
příklad (škála vůdcovství na snímku 33), říká „v literatuře“. Ponechává jen
názvy, které jsou součástí výkladu: Enskomův kvartet a Fišerovu transformaci.
Korekci na atenuaci jen zmiňuje jako nepovinné rozšíření kapitoly, stejně
jako poznámky.

Text má **8 249 slov**. Při tempu 105–125 slov za minutu odpovídá přibližně
**66–79 minutám** bez dalších pauz. Odhad vychází jen z počtu slov; čísla
vyslovená slovy tvoří podstatnou část textu. Syntéza nebyla vyžádána ani
provedena; projektová volba hlasu pro pokračování nahrávek je v
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Podklady a obsahová kontrola

Pořadí a nadpisy snímků odpovídají zdroji prezentace
(`tmp/chapter10-presentation/content.cjs`) a byly ověřeny proti PPTX
(55 snímků, nadpisy předělů a snímku 47). Pracovní textová podoba poznámek
(`poznamky.json`) byla porovnána s DOCX: všech 279 odstavců je v DOCX
nalezeno.

Všech 23 grafových snímků bylo prohlédnuto v obrázcích vložených do
prezentace. Scénář u každého pojmenuje osy, barvy či vyznačené čáry a závěr,
který z grafu plyne. Tabulky (snímky 16, 19, 23, 34, 37 a 46) nečte buňku po
buňce, ale vybírá řádky, které nesou výklad. U vzorců (kovariance, Pearsonovo
*r* z kovariance i ze *z*-skórů, τ*a*, τ*b*, statistika *t*, Fisherova
transformace a interval, *p*-hodnota permutačního testu) popisuje význam
značek a pořadí operací.

Výklad odpovídá [kapitole 10](../../quarto/kapitola_10.qmd), její
[kartě](../../docs/kapitoly/10-korelace.md),
[terminologickému registru](../../docs/SLOVNIK.md) a dohodám
[R71–R73, R84 a R86](../../docs/rozhodnuti/kapitola-10.md) i obecným
konvencím R53, R74 a R82. Názvy funkcí Excelu zaznívají jen tam, kde je
uvádějí poznámky: CORREL, PEARSON a COVARIANCE.S (snímek 14), RANK.AVG
(snímek 19), T.DIST.2T (snímek 28), LN, FISHER a FISHERINV (snímky 30
a 32) a PERCENTIL.INC (snímek 38).

Desetinná čísla jsou při přípravě tohoto scénáře zvolena tak, že jsou vyslovena číslicemi za
desetinnou čárkou („minus nula celá pět set dvacet tři“, „nula celá nula
nula nula pět“), intervaly jako „od … do …“. Scénář kapitoly 9 používal
zápis zlomkem („nula celých sto dvanáct tisícin“); jde o volbu zápisu,
nikoli o změnu hodnot.

Kvůli délce scénář proti poznámkám vynechává několik doplňujících údajů,
které nenesou hlavní výklad snímku: příklad hodnot 2, 4, 6 a 6, 12, 18
(snímek 5), poznámku o zjednodušeném vzorci z rozdílů pořadí (snímek 19),
počty 93 a 239 dvojic (snímek 23), mezivýsledek čitatele −3,226 a příklad
s 400 studenty (snímek 28), hodnotu 0,006 pro *r*s při 9 999 přeskupeních
(snímek 36), procenta pokrytí ze simulace (snímek 38), literární příklad
s 12 dvojicemi (snímek 40) a vztah φ = √(χ²/*n*) (snímek 45). U snímku 47
shrnuje ukázku zprávy pro Spearmanův koeficient bez čísel.

## Zjištěné nesrovnalosti v podkladech a pozdější úpravy

Při přípravě scénáře se ukázaly čtyři drobné nesrovnalosti poznámek: zaokrouhlený
mezivýpočet čitatele statistiky *t*, odkaz na graf oddělených skupin, který mezi tvary
souvislosti není, a rozdílné znaménko a název školy ve dvou otázkách k zamyšlení.
Poznámky byly opraveny (dnešní snímky 28 a 42); scénář uvádí jen hodnoty shodné s R.

Po připomínce autora (2026-11-30) byly sloučeny související grafové snímky: Anscombův
kvartet (dříve 4 snímky), překrývání bodů, převod na pořadí, homo- a heteroskedasticita,
tři druhy odlehlého pozorování, omezení rozsahu s krajními a sloučenými skupinami a pravé
a naměřené skóre. Úseky scénáře k původním snímkům byly spojeny beze změny výkladu,
oznámení přečíslována a odkazy na „další snímky“ nahrazeny odkazy na levý, pravý či
prostřední graf. Snímky 6–8 ukazují vždy dva tvary vedle sebe (kladný a záporný lineární, rostoucí a klesající
monotónní, obrácené U a U) a na snímcích 7 a 8 malý řádek křivek méně běžných tvarů; čísla ve scénáři odpovídají R.

## Číselná kontrola

Pracovní skript `check.R` v ignorované složce `tmp/chapter10-presentation/`
byl 2026-11-30 znovu spuštěn v základním R 4.5.1: 90 skupin kontrol hodnot
slidů, poznámek, úloh a sešitu cvičení, žádný zjištěný rozdíl. Každá hodnota
ve scénáři byla ručně porovnána s poznámkami a se snímky (u grafů s jejich
nadpisy a vyznačenými čarami). Desktopový Excel se pro scénář nespouštěl.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| kvantil | kvantyl | Závazný požadavek autora podle R53. |
| statistika, statistik, statisticky, statistický | statystyka, statystyk, statystycky, statystycké a tvary | Tvrdé ti podle R53; textově ověřeno. |
| studie | studyje, studyji | Tvrdé di; návaznost na předchozí scénáře. |
| alternativní | alternatyvní | Tvrdé ti; návaznost na předchozí scénáře. |
| relativní | relatyvní | Tvrdé ti; návaznost na scénář kapitoly 6. |
| validita | validyta a tvary | Tvrdé di; jazykové posouzení. Přídavné jméno validní ponecháno (měkká koncovka). |
| ordinální | ordynální | Tvrdé di; jazykové posouzení. |
| aktivace | aktyvace a tvary | Tvrdé ti; obdoba přepisu aktyvní v kapitole 8. |
| homoskedasticita, heteroskedasticita | homoskedastycita, heteroskedastycita a tvary | Tvrdé ti; jazykové posouzení. |
| diskordantní | dyskordantní a tvary | Tvrdé di; měkká koncovka zachována. Konkordantní beze změny. |
| dichotomická | dychotomická a tvary | Tvrdé di; jazykové posouzení. |
| percentil, percentilový | percentyl, percentylový a tvary | Tvrdé ti; obdoba závazného přepisu kvantyl. |
| charakteristika | charakteristyka a tvary | Tvrdé ti; jazykové posouzení. |
| trénink | trénynk a tvary | Tvrdé ni v přejatém slově; jazykové posouzení. |
| Pearsonův | Pírsonův, Pírsonovo, Pírsonova a tvary | Výslovnostní přepis příjmení; bez poslechového ověření. |
| Spearmanův | Spírmanův, Spírmanovo a tvary | Výslovnostní přepis příjmení; bez poslechového ověření. |
| Kendallův | Kendalův, Kendalovo a tvary | Zjednodušený zápis s jedním l; bez poslechového ověření. |
| Anscombe, Anscombův kvartet | Enskom, Enskomův kvartet a tvary | Výslovnostní přepis příjmení; bez poslechového ověření, **nejistý**. |
| Fisherova transformace, Fisherův interval | Fišerova transformace, Fišerův interval a tvary | Návaznost na scénář kapitoly 9; bez poslechového ověření. |
| McNemarův | Meknemarův a tvary | Návaznost na scénář kapitoly 9; bez poslechového ověření. |
| Cohen, Cohenovo d | Kouen, Kouenovo dé | Návaznost na scénář kapitoly 8; bez poslechového ověření. |
| bootstrap, bootstrapový | bútstrep, bútstrepový a tvary | Výslovnostní přepis anglického termínu; bez poslechového ověření. |
| jitter | džitr | Výslovnostní přepis anglického termínu; bez poslechového ověření. |
| p-hodnota, t-test, t-rozdělení, z-skór | pé-hodnota, té-test, té-rozdělení, zed-skór | Mluvené názvy se spojovníky podle R53. |
| *r*, *r*s, *r*pb, ρ, ρs | er, er s indexem es (dále er es), er s indexem pé bé, ró, ró es | Názvy písmen a mluvené indexy. |
| τ, τ*a*, τ*b* | tau, tau á, tau bé | Název řeckého písmene a indexu. |
| *n*, *n*c, *n*d, *n*0, *t*x, *t*y | en, en s indexem cé, en s indexem dé, en nula, té iks, té ypsilon | Názvy písmen a mluvené indexy. |
| *s*xy, *s*x, *s*y, *m*x, *m*y | es iks ypsilon, es iks, es ypsilon, em iks, em ypsilon | Názvy písmen a mluvené indexy. |
| *z*r, *z* | zed s indexem er (dále zed er), zed | Mluvený zápis „zed“ jako ve scénáři kapitoly 9. |
| X, Y, *t*, *k*, *B* | iks, ypsilon, té, ká, velké bé | Názvy písmen. |
| φ, χ² | fí, chí-kvadrát | Návaznost na kapitolu 9. |
| A, B, C (body, sloupce tabulky, hodnotitelé) | Á, Bé, Cé | Názvy písmen. |
| tvar obráceného U | tvar obráceného ú | Název písmene, aby nezaznělo jako předložka. |
| 6!, 30! | šest faktoriál, třicet faktoriál | Mluvený zápis. |
| CORREL, PEARSON, COVARIANCE.S | korel, pírson, kovariance-tečka-es | Pravidlo pro čtení souvislých částí funkcí. |
| RANK.AVG | rank-tečka-á-vé-gé | Zkratka AVG hláskována; projektová volba, bez poslechového ověření. |
| T.DIST.2T | té-tečka-dyst-tečka-dva-té | Návaznost na scénáře kapitol 7 a 8. |
| LN, FISHER, FISHERINV | el-en, fišer, fišer-inv | Pravidlo pro čtení souvislých částí funkcí. |
| PERCENTIL.INC | percentyl-tečka-ink | Tvrdé ti a čtení souvislých částí; bez poslechového ověření. |
| APA | á-pé-á | Návaznost na předchozí scénáře. |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny, například ve slovech rozdíl, podíl, tisíc, titíž,
hodnotitel, hvězdičky, matici, hladině, nikoli a jejich tvarech, a měkké
koncovky slov lineární, monotónní, normální, konkordantní, absolutní,
korelační, permutační, validní a imunní. Slovo univerzální bylo nahrazeno
obratem „obecně platná“. Nejde o plošnou náhradu skupin písmen. Výpis
ponechaných slov je v manifestu.

## Kontroly textu

Manifest vytváří skript `tmp/chapter10-presentation/scenar-manifest.cjs`
(spouští se z kořene projektu). Ověřuje všech 47 oznámení snímků právě
jednou a ve správném pořadí a skončí chybou, pokud text obsahuje číslici,
matematickou či typografickou značku, řecké písmeno, URL, samostatné písmeno
latinky jako nepřepsaný symbol nebo původní rizikovou podobu slova ze
slovníku výslovnosti. Konce řádků jsou LF bez BOM (`.gitattributes`).
Manifest uchovává SHA-256 scénáře a podkladů, rozsah znaků a počet slov
každého snímku, soubor grafu u grafových snímků a slovník.

## Omezení

Zvuk nebyl vytvořen. Poslech ani automatický přepis zvuku neproběhly,
takže skutečná výslovnost přepisů, zejména příjmení Anscombe, Pearson,
Spearman a Kendall, názvů funkcí a označení er, er es a tau bé, zůstává
neověřená. Délka nahrávky je jen odhadem z počtu slov. Interní didaktická
kontrola textu nenahrazuje ověření na studentech.
