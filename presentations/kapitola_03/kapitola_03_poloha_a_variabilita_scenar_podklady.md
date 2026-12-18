# Scénář k prezentaci kapitoly 3

## Aktuální revize 2026-12-18

[Scénář](kapitola_03_poloha_a_variabilita_scenar.txt) pokrývá snímky 1–36. Má 5 091 slov bez značek při dělení běžnými mezerami (dříve 5 045). Orientačně jde o 41–48 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Průměr pěti časů, losování s vracením, odchylky, interpretace šikmosti a excesu. Změněné komentáře mají čísla 4, 5, 7, 8, 9, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22, 24, 29, 31, 34, 35, 36.

[Manifest](kapitola_03_poloha_a_variabilita_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 205 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po složených číslovkách končících na 1–4 má scénář jednotně tvar „celých“ ([upřesnění R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-upresneni-2026-12-18)); týká se snímků 10, 15. Starší příklady níže mají původní tvar.

Po poslechu seznamu výslovnosti autorem má scénář na snímku 24 zápis „med á​dé“ s běžnou mezerou za „med“ a na snímku 25 „vinsorizace“ a „vinsorizovaný“ místo „vinzorizace“ a „vinzorizovaný“ ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)). Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17. Mluvený text je v souboru
[kapitola_03_poloha_a_variabilita_scenar.txt](kapitola_03_poloha_a_variabilita_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_03_poloha_a_variabilita_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–36** [prezentace](kapitola_03_poloha_a_variabilita.pptx),
včetně titulku, obsahu a šesti předělů (snímky 3, 12, 17, 23, 28 a 32).
Vychází z [podrobných poznámek](kapitola_03_poznamky.docx), zkrácených pro
poslech. Vynechává závěrečné procvičování na snímcích 37–45 (úlohy 1–7
a práci v Excelu), otázky k zamyšlení a organizační pokyny.

Text má **5 045 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**40–48 minut** bez dalších pauz. Pro srovnání: scénář kapitoly 1 má
3 954 slov, kapitoly 10 4 172 slov a kapitol 7–9 4 827 až 5 002 slov.
Kapitola 3 zavádí mnoho ukazatelů a výklad provádí řadou dosazení, proto je
scénář na horní hranici dosavadních kapitol. Hlas
a nastavení syntézy popisuje [TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Formát scénáře

Scénář je připraven podle dohody autora z 2026-12-17 ([R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Titulek odpovídá titulku snímku v PPTX. Snímky se slovně
  neohlašují a úvod nevysvětluje čísla snímků.
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků vzniknou až z časování slov po syntéze.
- Desetinná čísla se čtou po číslicích: celá část číslovkou, potom „celá“,
  „celé“ nebo „celých“ a jednotlivé číslice včetně nul, například
  „dvě​celé​tři​pět“, „pět​celých​osm​sedm​pět“ nebo „osm​celých​nula​nula“.
  Tvary „desetin“, „setin“ a „tisícin“ se nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvacet​dva“, „dvě​stě​čtyřicet“, „devatenáct​tisíc​osm​set“,
  „dvacátý​pátý“); mezi číslem a jednotkou či jiným slovem zůstává běžná
  mezera, „minus“ je samostatné slovo. Totéž platí pro názvy funkcí Excelu,
  zkratky čtené po písmenech, oblast buněk („á​dva“) a pravidlo sh/sch
  („s​hrnout“, „s​chéma“, „nes​hoduje“). Do vstupu se už nic nedoplňuje.

## Rozsah a místa ke kontrole

Výklad sleduje pořadí snímků a jejich grafy: u každého grafu pojmenuje osy
či části a řekne, čeho si všimnout. Autor by měl zkontrolovat zejména:

- **Délku.** Nejdelší úseky mají snímky 21 (257 slov, korekce *n* − 1
  a simulace), 14 (213 slov, interpolace), 35 (196 slov, exces) a 4
  (195 slov). Kandidáti na zkrácení bez ztráty hlavní linie: simulace
  průměru směrodatných odchylek na snímku 22 (2,73 oproti 2,83 minuty),
  zmínka o programech násobících MedAD konstantou (24) a druhý příklad
  přiřazených úrovní na snímku 14.
- **Snímek 10** uvádí protipříklad k pořadí průměru a mediánu (počty pokusů
  u 100 lidí: průměr 1,82 < medián 2) jen hodnotami, bez četností; ty jsou
  v poznámkách.
- **Snímky 13, 14 a 36** čtou funkci PERCENTIL.INC jako
  „percentyl​tečka​ink“ (podle kapitoly 10). Snímek 36 čte také VAR.S,
  SMODCH.VÝBĚR.S, SKEW a KURT; funkce POČET, MIN, MAX, MODE.SNGL a COUNTIFS
  zůstávají jen na snímcích a v poznámkách.
- **Snímek 31** čte značky APA 7 po písmenech (velké em, es​dé, em​dé​en,
  velké en, malé en) a všechny hodnoty doby spánku včetně koncových nul.
- **Procenta s nulou za čárkou** (40,0 % na snímku 5, 50,0 % na snímku 15)
  zní „čtyřicet​celých​nula procenta“ podle pravidla o zachování číslic;
  celá procenta bez desetinné části (60 %, 80 %) zní jako celá čísla.
- **Snímek 21** nečte titulek „dělíme *n* − 1“ (značka se nevyslovuje),
  výklad mluví o dělení „počtem pozorování zmenšeným o jedna“.
- **Nové výslovnostní přepisy** (arytmetycký, vinzorizace, mezikvartylové,
  charakteristyce, med​á​dé, smodch​tečka​výběr​tečka​es, skjú) nebyly
  ověřeny poslechem.

## Číselná kontrola

Hodnoty ve výkladu byly dne 2026-12-17 přepočteny v Pythonu přímo ve
skriptu, který scénář sestavuje, bez rozdílu: průměr, medián a modus dob
4, 5, 5, 6, 10; odchylky, jejich absolutní hodnoty a čtverce (součty 0, 8
a 22), rozptyly 4,4 a 5,5 a směrodatná odchylka 2,35; směrodatné odchylky
0,71 a 3,16 na snímku 4; změna 10 → 30 (průměr 10, rozpětí 26,
mezikvartilové rozpětí 1, MedAD 1, *s* ≈ 11,20); vážený průměr 7 a prostý 6;
pozice 2,7 a kvantil 6,4 u jedenácti časů, 2/11 ≈ 18,2 %, 90. percentil
8,4 interpolací; kumulativní podíly odpočatosti 50,0 % a 83,3 %;
percentilová pořadí 60, 20 a 40; MedAD souboru 5, 5, 5, 8, 10 rovný nule;
ořezaný průměr 5,875 a winsorizovaný 5,9; meze krabicového grafu 10 a 90;
převod na sekundy 360 s, 140,71 s a 19 800 s². Hodnoty modelových rozdělení
(71,4, 73,6, 80 a 20, 26,4, 28,6), protipříklad 1,82 < 2, výsledky simulace
(6,41, 7,62, 7,93 a 8,01, 8,02, 8,01; průměr *s* 2,73), plochy chvostů
(0,27 %, 0,73 %, 1,17 %), konce vousů a odlehlé body (15, 85; 2, 5, 95, 98)
a koeficienty tvaru v Excelu (1,74, 3,32 a 4,92) jsou převzaty z výstupu
skriptu `scripts/kapitola_03-prezentace-grafy.R` a z kapitoly.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| statistika | statystyka a tvary | Tvrdé ti podle R53; návaznost na scénáře kapitol 1 a 6–10. |
| medián, funkce MEDIAN | medyán a tvary | Tvrdé di; návaznost na scénář kapitoly 6. |
| kvantil | kvantyl a tvary | Závazný požadavek autora (TEXT2SPEECH.md). |
| kvartil, mezikvartilové | kvartyl, mezikvartylové a tvary | Tvrdé ti; obdoba závazného přepisu kvantyl. |
| percentil, percentilový | percentyl, percentylový a tvary | Tvrdé ti; návaznost na scénář kapitoly 10. |
| kumulativní | kumulatyvní a tvary | Tvrdé ti; obdoba relatyvní a alternatyvní. |
| ordinální | ordynální a tvary | Tvrdé di; návaznost na scénáře kapitol 1 a 10. |
| definice | definyce | Tvrdé ni; návaznost na scénář kapitoly 1. |
| aritmetický | arytmetycký | Tvrdé ri a ti v přejatém slově; jazykové posouzení. |
| charakteristika | charakteristyce a tvary | Tvrdé ti; obdoba statystyka. |
| automaticky, praktický | automatycky, praktycké | Tvrdé ti; návaznost na předchozí scénáře. |
| parametrický, neparametrický | parametrycký, neparametrycký | Tvrdé ti; obdoba praktycký a kritycký. |
| winsorizace, winsorizovaný | vinzorizace, vinzorizovaný | Fonetický přepis odvozeniny ze jména Winsor; jazykové posouzení. |
| MedAD | med​á​dé | Souvislá část a názvy písmen podle TEXT2SPEECH.md; zazní jednou. |
| APA, *M*, *SD*, *Mdn*, *N*, *n* | á​pé​á, velké em, es​dé, em​dé​en, velké en, malé en | Názvy písmen; návaznost na předchozí scénáře. |
| *m*, *s*, *s*², *n*, *x*, *x*<sub>*i*</sub>, *x̃*, *y*, *a*, *b*, *p*, *q*<sub>*p*</sub> | em, es, es na druhou, en, iks, iks s indexem í, iks s vlnovkou, ypsilon, á, bé, pé, kvé s indexem pé | Mluvené názvy písmen a indexů. |
| μ, σ, σ², Σ | mí, sigma, sigma na druhou, velké řecké písmeno sigma | Návaznost na předchozí scénáře. |
| PRŮMĚR, PERCENTIL.INC | průměr, percentyl​tečka​ink | TEXT2SPEECH.md; přepis PERCENTIL.INC podle kapitoly 10. |
| VAR.S, SMODCH.VÝBĚR.S | var​tečka​es, smodch​tečka​výběr​tečka​es | Souvislé části jako slova, samostatné písmeno názvem. |
| SKEW, KURT | skjú, kurt | Anglická výslovnost SKEW; KURT jako slovo. |
| A2:A6 | buňky á​dva až á​šest | Mluvený zápis oblasti buněk. |
| shrnout, schéma, shodný, neshoduje | s​hrnout, s​chéma, s​hodný, nes​hoduje a tvary | Pravidlo sh/sch v TEXT2SPEECH.md; U+200B ověřeno kódem znaku. |
| víceslovná a desetinná čísla | dvacet​dva, dvě​stě​čtyřicet, devatenáct​tisíc​osm​set, dvacátý​pátý, nula​celá​sedm​jedna, sto​čtyřicet​celých​sedm​jedna, minus jedna | R97 (2026-12-17). |

Slova minimum, maximum, univerzální, unimodální, zkratky IQR a MeanAD ani
jméno Shannon výklad nevyslovuje; obchází je jiným vyjádřením (nejmenší
a největší hodnota, anglická zkratka na snímku, entropie). Zbývající výskyty
di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány jsou české měkké
skupiny, například ve slovech rozdíl, deseti, tisíc, nic, ani, rozmanitě
a mocnina, a měkké koncovky slov konkrétní, nominální, lineární, absolutní,
robustní, inkluzivní a procentních. Výpis ponechaných slov je v manifestu.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytváří skript
`tmp/chapter03-presentation/build_scenar.py` (ignorovaná pracovní složka,
spouští se z kořene projektu; převzat ze skriptu kapitoly 1). Skončí chybou,
pokud značky snímků 1–36 nejsou právě jednou a v pořadí, liší se od titulků
v PPTX nebo zůstanou ve vstupu, a pokud vstup obsahuje číslici, matematickou
či typografickou značku, řecké písmeno, URL, zkratku z velkých písmen,
samostatné písmeno latinky mimo předložky a mluvené názvy písmen á a í,
původní rizikovou podobu ze slovníku (i uvnitř složených slov), tvary
„desetin“, „setin“ a „tisícin“, běžnou mezeru uvnitř čísla, slovo
začínající sh/sch bez U+200B nebo U+200B mimo písmena. Ve vstupu je 254
znaků U+200B v 96 různých slovech; jejich výpis je v manifestu. Manifest
uchovává SHA-256 scénáře, vstupu a podkladů, rozsah znaků a počet slov
každého snímku, grafy na grafových snímcích a slovník.

## Nahrávka

Současnou nahrávku popisuje úvod tohoto dokumentu a manifest (`audio`, `web_audio`).
