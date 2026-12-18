# Scénář k prezentaci kapitoly 5

## Aktuální revize 2026-12-18

[Scénář](kapitola_05_pravdepodobnost_scenar.txt) pokrývá snímky 1–35. Má 5 142 slov bez značek při dělení běžnými mezerami (dříve 5 310). Orientačně jde o 41–49 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Alespoň deset odpovědí, srovnání skupin u screeningu a zkrácení binomických výpočtů. Změněné komentáře mají čísla 1, 2, 6, 13, 17, 20, 21, 23, 25, 26, 28, 29, 31, 33, 34, 35.

[Manifest](kapitola_05_pravdepodobnost_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 474 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po složených číslovkách končících na 1–4 má scénář jednotně tvar „celých“ ([upřesnění R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-upresneni-2026-12-18)); týká se snímků 26, 34. Starší příklady níže mají původní tvar.

Slovo „studie“ má scénář od 2026-12-18 zapsané s nulovou mezerou za „s“, „s​tudyje“, na snímku 12 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie)). Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17 převodem scénáře z 2026-10-27. Mluvený text je
v souboru [kapitola_05_pravdepodobnost_scenar.txt](kapitola_05_pravdepodobnost_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_05_pravdepodobnost_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–35** [prezentace](kapitola_05_pravdepodobnost.pptx),
včetně titulku, obsahu a šesti předělů (snímky 3, 7, 13, 19, 24 a 32; snímek 32
uvádí poslední část). Vychází z [podrobných poznámek](kapitola_05_poznamky.docx),
zkrácených pro poslech. Vynechává předěl a závěrečné procvičování na snímcích
36–43 (úlohy 1–6 a práci v Excelu), otázky k zamyšlení a organizační pokyny.

Text má **5 310 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**42–51 minut** bez dalších pauz. Předchozí verze měla 5 708 slov včetně
slovních oznámení snímků. Hlas a nastavení syntézy popisuje
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Formát scénáře

Scénář je připraven podle [R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Titulek odpovídá titulku snímku v PPTX. Snímky se slovně
  neohlašují a úvod nevysvětluje čísla snímků.
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků vzniknou až z časování slov po syntéze.
- Desetinná čísla se čtou po číslicích včetně nul podle podkladu, například
  „nula​celá​pět​jedna​čtyři“, „nula​celá​dva​nula“ (0,20 na snímku)
  nebo „sto​třicet​čtyři​celé​pět“. Tvary „desetin“, „setin“ a „tisícin“
  se nepoužívají. Zlomky jedna čtvrtina, tři čtvrtiny, šestnáctiny, osminy,
  třetina a polovina zůstávají zlomky.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („třiceti​šesti“, „devět​tisíc​devět​set“, „dvou​set“); mezi číslem
  a dalším slovem zůstává běžná mezera. Totéž platí pro názvy funkcí Excelu,
  „zed​skór“ a pravidlo sh/sch („s​hoda“, „s​hora“, „s​hrnout“).
  Do vstupu se už nic nedoplňuje.

## Rozsah a místa ke kontrole

Výklad sleduje pořadí snímků a jejich grafy. Oproti předchozí verzi
se kromě formátu změnilo:

- **Snímek 33** doplňuje větu o mírnější hranici pět pro normální aproximaci,
  se kterou se studenti setkají u testů s četnostmi (podle současné kapitoly).
- **Snímky 8 a 25** zmiňují nové prvky překreslených grafů (rámeček jedné
  kartičky, označení jevu á v diagramu) a snímek 25 doplňuje 0,375 k zápisu
  tři osminy.
- **Snímky 11 a 18** mluví o četnostech v buňkách tabulky (R76); věty typu
  „X dává Y“ jsou nahrazeny tvarem „vychází“.
- **Snímek 29** připojuje k mocninám jedné čtvrtiny a tří čtvrtin desetinný
  zápis ze snímku (0,25 a 0,75).

Autor by měl zkontrolovat zejména:

- **Délku.** Nejdelší úseky mají snímky 31 (245 slov), 23 a 25 (239 slov)
  a 29 (237 slov). Kandidáti na zkrácení: druhá funkce Excelu na snímku 31
  (binom​tečka​dyst​tečka​rejndž), výklad apriorní a aposteriorní pravděpodobnosti
  na snímku 23 a výpis všech čtyř posloupností na snímku 25.
- **Výslovnostní přepisy** typ a typování (místo tip, podle scénáře kapitoly 6),
  skrínyng, senzityvita, predyktyvní, dyagram, kontyngenční a manypulujeme;
  nebyly ověřeny poslechem.
- **Desetinná čísla s koncovou nulou** (0,20, 0,40, 0,60, 0,90) zní celá
  podle snímku, například „nula​celá​čtyři​nula“.

## Číselná kontrola

Hodnoty ve výkladu byly dne 2026-12-17 přepočteny v Pythonu přímo ve
skriptu, který scénář sestavuje, bez rozdílu: 14/36, sjednocení 0,65,
podmíněné pravděpodobnosti 0,40 a 0,57, dva tahy bez vracení 0,158,
alespoň jeden správný tip 0,4375, prediktivní hodnoty 0,514, 0,994 a 0,088,
binomické pravděpodobnosti pro 5 a 20 pokusů (0,0264, 0,264, 0,104, 0,202,
0,617, 0,014, součet zaokrouhlené tabulky 1,001), μ a σ (1,25, 0,97, 120,
6,928), *z* = 2,165, přesná pravděpodobnost 0,0173 a aproximace 0,0152
a 0,0182, nesplněná podmínka 0,0139 a 0,0049 a směrodatné odchylky podílu
0,0346, 0,069, 0,035 a 0,017. Binomické pravděpodobnosti jsou počítány
součtem členů s kombinačním číslem, normální chvost komplementární chybovou
funkcí. Výsledky simulace (rozmezí relativních četností, 26,4 %, data
40 studentů) jsou převzaty z výstupu `scripts/kapitola_05.R` a z kapitoly.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| relativní | relatyvní a tvary | Tvrdé ti; návaznost na scénáře kapitol 3, 6 a 10. |
| pozitivní, negativní | pozityvní, negatyvní a tvary | Tvrdé ti; návaznost na scénář kapitoly 6. |
| prediktivní | predyktyvní | Tvrdé di a ti; obdoba predyktor (kapitola 1). |
| senzitivita, subjektivní | senzityvita, subjektyvní | Tvrdé ti v přejatých slovech. |
| diskrétní | dyskrétní a tvary | Tvrdé di; návaznost na scénář kapitoly 1. |
| diagram, diagnostický | dyagram, dyagnostycký | Tvrdé di a ti; jazykové posouzení. |
| kontingenční, systematický, technický, detektivky | kontyngenční, systematycký, technycký, detektyvky | Tvrdé ti; jazykové posouzení, systematycký podle kapitol 6 a 7. |
| manipulovat, studium | manypulujeme, studyju | Tvrdé ni a di; obdoba studyje (kapitola 1). |
| kvantil | kvantylu | Závazný požadavek autora (TEXT2SPEECH.md). |
| tip, tipování | typ, typování a tvary | Tvrdé t; návaznost na scénář kapitoly 6. |
| screening, screeningový | skrínyng, skrínyngový | Fonetický přepis; návaznost na scénář kapitoly 6. |
| shoda, shora, shrnout | s​hoda, s​hora, s​hrnout a tvary | Pravidlo sh/sch; U+200B ověřeno kódem znaku. |
| *z*-skór | zed​skór | TEXT2SPEECH.md. |
| BINOM.DIST, BINOM.DIST.RANGE, NORM.S.DIST | binom​tečka​dyst, binom​tečka​dyst​tečka​rejndž, norm​tečka​es​tečka​dyst | Souvislé části jako slova, tečka vyslovena; NORM.S.DIST podle TEXT2SPEECH.md. |
| *P*, *p*, *A*, *B*, *A*′, *X*, *k*, *n*, *m* | velké pé, malé pé, á, bé, á s čárkou, iks, ká, en, em | Mluvené názvy písmen. |
| μ, σ, π; S, N v diagramu | mí, sigma, pí; es, en | Mluvené názvy písmen. |
| Bayesova věta | Bayesova věta | Odborný pravopis jména ponechán; výslovnost neověřena. |
| víceslovná a desetinná čísla | třiceti​šesti, sto​osmdesát​pět, nula​celá​tři​osm​devět, dvě​celé​jedna​šest​pět | R97. |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu; ponechány
jsou české měkké skupiny a koncovky, například ve slovech není, nikoli,
deseti, tisíc, čtvrtiny, rozdíl, knihovnice, marginální, kombinační,
konkrétní a orientační. Výpis ponechaných slov je v manifestu.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytváří skript
`tmp/chapter05-presentation/build_scenar.py` (ignorovaná pracovní složka,
spouští se z kořene projektu; navazuje na skripty kapitol 1 a 3). Skončí
chybou, pokud značky snímků 1–35 nejsou právě jednou a v pořadí, liší se od
titulků v PPTX nebo zůstanou ve vstupu, a pokud vstup obsahuje číslici,
matematickou či typografickou značku (kromě spojovníku v -li), řecké písmeno,
URL, zkratku z velkých písmen, samostatné písmeno latinky mimo předložky
a mluvené názvy písmen á a í, původní rizikovou podobu ze slovníku, tvary
„desetin“, „setin“ a „tisícin“, běžnou mezeru uvnitř čísla, slovo začínající
sh/sch bez U+200B nebo U+200B mimo písmena. Ve vstupu je 518 znaků U+200B
ve 113 různých slovech; jejich výpis je v manifestu. Manifest uchovává
SHA-256 scénáře, vstupu a podkladů, rozsah znaků a počet slov každého snímku
a slovník.

## Předchozí nahrávka

Místní nahrávka `kapitola_05_pravdepodobnost_Adam.mp3` z 2026-10-27
(Creative Claw, hlas Adam, 51 minut 16 sekund) patří k **předchozí verzi
scénáře** se slovně ohlašovanými snímky a starším čtením čísel. Její údaje
jsou v manifestu pod klíčem `previous_audio` spolu s SHA-256 předchozího scénáře;
k současnému scénáři neodpovídá. Současnou nahrávku popisuje úvod tohoto dokumentu.
