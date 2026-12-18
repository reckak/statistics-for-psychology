# Scénář k prezentaci kapitoly 2

## Aktuální revize 2026-12-18

[Scénář](kapitola_02_cetnosti_a_rozdeleni_scenar.txt) pokrývá snímky 1–30. Má 3 879 slov bez značek při dělení běžnými mezerami (dříve 3 913). Orientačně jde o 31–37 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Nulová hodnota a její četnost, více odpovědí, hranice intervalů, grafy a efekt podlahy. Změněné komentáře mají čísla 1, 4, 5, 7, 9, 10, 12, 14, 15, 17, 18, 19, 20, 21, 23, 25, 26, 30.

[Manifest](kapitola_02_cetnosti_a_rozdeleni_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 143 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po složených číslovkách končících na 1–4 má scénář jednotně tvar „celých“ ([upřesnění R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-upresneni-2026-12-18)); týká se snímků 5, 7, 13, 19. Starší příklady níže mají původní tvar.

Slovo „studie“ má scénář od 2026-12-18 zapsané s nulovou mezerou za „s“, „s​tudyje“, na snímcích 1 a 4 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie)). Tyto snímky byly po úpravě znovu nahrány. Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17 na výslovnou žádost autora, bez syntézy řeči. Pro syntézu
je určen [mluvený text v UTF-8](kapitola_02_cetnosti_a_rozdeleni_scenar.txt) bez
řádků se značkami snímků. Tento dokument ani
[manifest](kapitola_02_cetnosti_a_rozdeleni_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–30** [prezentace](kapitola_02_cetnosti_a_rozdeleni.pptx),
včetně titulku, obsahu, pěti předělů (snímky 3, 8, 11, 22 a 28) a řešených
příkladů. Vychází z [podrobných poznámek v DOCX](kapitola_02_poznamky.docx).
Vynechává procvičování na snímcích 31–33 (předěl, cvičná studie a doprovodný
sešit), otázky k zamyšlení, organizační pokyny a bibliografické zápisy.

Text má **3 913 slov** (slova jednoho čísla spojená nulovou mezerou se počítají
jako jedno, stejně jako u kapitol 1 a 3). Při tempu 105–125 slov za minutu vychází
odhad na **31–37 minut** bez dalších pauz.
Hlas a nastavení popisuje [TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Značky snímků a vstup pro syntézu

Scénář se řídí pravidly [R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)
(dohodnuto 2026-12-17). Čísla snímků se
nevyslovují. Každý snímek uvozuje samostatný řádek s nevyslovovanou značkou
`[Snímek N: titulek]`, jejíž titulek se shoduje s nadpisem snímku. Text snímku
začíná hned na dalším řádku, snímky i odstavce odděluje jeden prázdný řádek
(stejný formát jako u kapitol 1 a 3). Vstup pro syntézu vznikne vynecháním řádků
se značkami i s jejich koncem řádku. Manifest uvádí u každého snímku značku
(`marker`) a pozice jeho textu v tomto vstupu (`start_character`,
`end_character`, včetně oddělujícího prázdného řádku).

Desetinná čísla se čtou po číslicích: 0,333 jako „nula celá tři tři tři“,
33,3 % jako „třicet tři celé tři procenta“, 0,091 jako „nula celá nula devět
jedna“. Zachovány jsou i koncové nuly ze snímků, například 40,0 % jako
„čtyřicet celých nula procenta“. Slova jednoho čísla spojuje nulová mezera
U+200B, mezi číslem a jednotkou zůstává běžná mezera. Šířky intervalů
„půl hodiny“ a „dvě hodiny“ jsou slovní údaje ze snímků, nikoli čtení
desetinného zápisu.

## Rozsah a obsahová kontrola

Výklad sleduje pořadí snímků a podrobné poznámky: četnosti a jejich zápis,
podíly a procenta, základ procent při chybějících údajích a u otázek
s více odpověďmi, sumaci jako kontrolu, kumulativní četnosti, intervalové
třídění s pravidlem zahrnutí horní meze, grafy (sloupcový, výsečový, tečkový,
stonek a list včetně dělení stonků, histogram, vliv šířky a polohy mezí,
kumulativní grafy, polygon), popis tvaru rozdělení, odlehlá pozorování,
efekt podlahy a stropu a jejich odlišení od zešikmení, zavádějící grafy
a postup v Excelu.

U grafů a tabulek scénář pojmenuje osy, panely a hodnoty, které má student
sledovat. Identifikátory účastníků P02, P03, P05 a P06 nahrazují řadové
číslovky (druhý, třetí, pátý a šestý účastník). Vzorce v Excelu se nečtou po
znacích; scénář popisuje argumenty, ukotvení oblasti znaky dolaru
a spojení podmínky znakem ampersand. Snímky zůstávají místem, kde je přesný
zápis vzorců. Obsah kapitoly ani prezentace se kvůli scénáři neměnil.

## Číselná kontrola

Hodnoty ze snímků 4–30 byly 2026-12-17 přepočteny z `data/kapitola_02.csv`
v Pythonu bez rozdílu: 36 případů; četnosti odpočatosti 4, 10, 14 a 8,
kumulativně 4, 14, 28 a 36, podíl kódu 1 0,111; 33 platných údajů o spánku,
jednohodinové intervaly 3, 5, 8, 10, 5 a 2 a po posunu mezí 1, 4, 7, 10, 7 a 4;
nejčetnější interval 10/33 = 30,3 %; kumulativně 16/33 = 0,485 a 26/33 = 0,788;
podíl prvního intervalu 3/33 = 0,091; do šesti slov 14 výsledků (38,9 %),
do osmi slov 26 (72,2 %); stonek 0 má 30 listů. Nejmenší údaj o spánku
v cvičných datech doprovodného sešitu je 4,0, jejich první interval více než 3,5
až 4,5 h včetně (ověřeno nad daty sešitu). Příklady se šesti účastníky,
skupinami 20 a 50 studentů, 36 studenty podle přípravy a hodnotami 30 a 32
jsou převzaty ze snímků a kapitoly a ručně přepočteny.

## Slovník výslovnosti

Spojovník v zápisu pro syntézu označuje nulovou mezeru U+200B, kterou obsahuje scénář.

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| relativní | relatyvní a tvary | Tvrdé ti; návaznost na scénáře kapitol 6 a 10. |
| kumulativní | kumulatyvní a tvary | Tvrdé ti; obdoba přepisu relatyvní. |
| studie | studyje, studyji | Tvrdé di; návaznost na předchozí scénáře. |
| automaticky, automatická | automatycky, automatycká | Tvrdé ti; návaznost na předchozí scénáře. |
| kriticky | kritycky | Tvrdé ti; jazykové posouzení. |
| diskrétní | dyskrétní | Tvrdé di; jazykové posouzení. Dřívější scénáře ponechávaly odborný pravopis; k posouzení autorem. |
| minimální | minymální | Tvrdé ni v přejatém slově; jazykové posouzení, k posouzení autorem. |
| multimodální | multymodální | Tvrdé ti v přejatém slově; jazykové posouzení, k posouzení autorem. |
| paniky | panyky | Tvrdé ni v přejatém slově; jazykové posouzení, k posouzení autorem. |
| schodů | s-chodů | Skupina sch se nevyslovuje jako š; nulová mezera podle TEXT2SPEECH.md. |
| COUNTIFS | kaunt-ifs | Čtení souvislých částí názvu funkce s nulovou mezerou; bez poslechového ověření. |
| POČET, SUMA | počet, suma | České názvy funkcí čtené jako slova. |
| *f*<sub>*j*</sub>, *f*<sub>2</sub>, *f*<sub>kum,*j*</sub> | ef s indexem jé, ef s indexem dva, ef s indexem kum jé | Mluvené názvy písmen a indexů; při dalším výskytu zkráceně „ef jedna“, „ef kum dva“. |
| *p*<sub>*j*</sub>, *p*<sub>kum,*j*</sub> | pé s indexem jé, pé s indexem kum jé | Mluvené názvy písmen a indexů. |
| *n*, *k*, ∑ | en, ká, znak velkého řeckého písmene sigma | Mluvené názvy písmen. |
| A, B, E (soubory a sloupce) | Á, Bé, É | Názvy písmen. |
| & | ampersand | Název znaku v podmínce COUNTIFS. |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny a koncovky, například ve slovech hodina, jediný,
spojnice, hranice, nikoli, rozdíl, podíl, deseti, absolutní, nominální,
maximální, extrémní a procentní; tvar „studenti“ a „matice“ odpovídá
předchozím scénářům. Výpis posouzených slov je v manifestu. Slova
„desetinná“ (místa) a „setina“ (v definici procenta) nejsou čtením
desetinného čísla a zůstala.

## Kontroly textu

Scénář, vstup pro syntézu a manifest sestavil pracovní skript
`tmp/chapter02-presentation/scenar_build.py` (ignorovaná pracovní složka,
spouští se z kořene projektu) ze zdroje, v němž vlnovka označuje nulovou
mezeru. Skript ověřuje 30 značek právě jednou, ve správném pořadí a s titulky
shodnými s nadpisy snímků v PPTX a skončí chybou, pokud vstup pro syntézu
obsahuje značku, vyslovené číslo snímku, číslici, matematickou či
typografickou značku, řecké písmeno, URL, samostatné písmeno latinky mimo
předložky a spojky, zkratku velkými písmeny, běžnou mezeru mezi slovy
jednoho čísla, tvar desetin, setin či tisícin mimo dvě posouzená slova,
slovo na sh či sch bez nulové mezery nebo původní podobu ze slovníku
výslovnosti. Nulové mezery (147 znaků v 52 různých celcích) jsou ověřeny
podle kódu znaku. Konce řádků jsou LF bez BOM (`.gitattributes`).

Poslech ani syntéza nebyly součástí této kontroly; textová kontrola dokládá použití přepisů,
nikoli skutečnou výslovnost.
