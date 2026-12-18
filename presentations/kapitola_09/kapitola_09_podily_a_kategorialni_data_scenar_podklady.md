# Scénář k prezentaci kapitoly 9

## Aktuální revize 2026-12-18

[Scénář](kapitola_09_podily_a_kategorialni_data_scenar.txt) pokrývá snímky 1–30. Má 5 016 slov bez značek při dělení běžnými mezerami (dříve 5 172). Orientačně jde o 40–48 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Wilsonův interval, vzdálenosti k mezím, očekávané četnosti, rezidua, poměr šancí a párová data. Změněné komentáře mají čísla 5, 7, 8, 9, 10, 11, 16, 17, 18, 19, 21, 22, 23, 24, 25, 27, 28, 29, 30.

[Manifest](kapitola_09_podily_a_kategorialni_data_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 425 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po složených číslovkách končících na 1–4 má scénář jednotně tvar „celých“ ([upřesnění R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-upresneni-2026-12-18)); týká se snímků 23. Starší příklady níže mají původní tvar.

Po poslechu seznamu výslovnosti autorem má scénář na snímku 24 zápis „pla​cebem“ s nulovou mezerou místo „placebem“ ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)). Starší záznamy níže mají původní zápis.

Slovo „studie“ má scénář od 2026-12-18 v běžném pravopisu, na snímcích 11, 22, 23, 24, 25, 29 a 30 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie-pravopis)). Starší záznamy níže mají původní zápis.

Po poslechu autora mají od 2026-12-18 nový zápis „Woldův“ (snímky 7, 8 a 10) a „Denjelsová“ (snímky 23, 25 a 30) ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-jmena)); tyto snímky byly znovu nahrány. Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17 (předchozí verze z 2026-11-24 je v historii Gitu).
Mluvený text je v souboru
[kapitola_09_podily_a_kategorialni_data_scenar.txt](kapitola_09_podily_a_kategorialni_data_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_09_podily_a_kategorialni_data_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–30** [prezentace](kapitola_09_podily_a_kategorialni_data.pptx),
včetně titulku, obsahu a pěti předělů (snímky 3, 6, 12, 20 a 26). Vychází
z [podrobných poznámek](kapitola_09_poznamky.docx) a
[kapitoly 9](../../quarto/kapitola_09.qmd). Vynechává závěrečné procvičování
na snímcích 31–38 (úlohy 1–6 a práci v Excelu), otázky k zamyšlení
a organizační pokyny. Nepovinná rozšíření kapitoly nevykládá; retrospektivní
studii zmiňuje jen jednou větou u poměru šancí, stejně jako poznámky.

Text má **5 172 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**41–49 minut** bez dalších pauz; předchozí scénář měl 5 002 slov. Hlas
a nastavení syntézy popisuje [TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Předchozí nahrávky

Místní nahrávky hlasem Adam (43:03) a Judita (36:21) vznikly z předchozího
scénáře se slovně ohlašovanými snímky. Novému scénáři ani aktualizované
prezentaci neodpovídají a nebyly změněny. Manifest je uchovává beze ztráty
v položkách `previous_audio` a `alternate_audio` spolu s SHA-256 předchozího scénáře
a jeho tehdejšími kontrolami (`previous_script`).
Současnou nahrávku popisuje úvod tohoto dokumentu.

## Formát scénáře

Scénář je připraven podle dohody autora z 2026-12-17 ([R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Titulek odpovídá titulku snímku v PPTX (zalomení řádku
  v titulku snímku 10 je nahrazeno mezerou). Snímky se slovně neohlašují
  a úvod nevysvětluje čísla snímků.
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků vzniknou až z časování slov po syntéze.
- Desetinná čísla se čtou po číslicích včetně nul, například
  „nula​celá​nula​nula​devět​osm“, „deset​celých​jedna​nula“ nebo
  „třicet​tři​celé​nula“. Tvary „desetin“, „setin“ a „tisícin“ se nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvou​set“, „sto​třicet​čtyři“, „sedmdesáti​dvou“); mezi číslem a dalším
  slovem zůstává běžná mezera, „minus“ je samostatné slovo. Totéž platí pro
  mluvené celky se spojovníkem („chí​kvadrát“, „pé​hodnota“, „zed​test“,
  „á​pé​á“) a pravidlo sh/sch („s​hrnout“, „s​hoda“, „nes​hodné“,
  „s​chopnosti“). Do vstupu se už nic nedoplňuje.

## Změny proti předchozímu scénáři

- Oznámení „Snímek …“ a věta o postupu podle čísel snímků nahrazeny
  značkami; úvod jen zmiňuje možnost pozastavit přehrávání.
- Jména určená k anglické výslovnosti mají podle upřesnění R53
  z 2026-12-01 původní pravopis jako ve scénářích kapitol 8 a 10: Wald,
  Wilson, Newcomb, Fisher, McNemar, Howell, Field, Pearson a Danielsová
  (dříve Valdův, Vilsonův, Ňúkomův, Fišerův, Meknemarův, Hauel, Fíld
  a Denjelsová). Švédské příjmení Cramér zůstává přepsané jako
  „Kramérovo“, aby počáteční C nezaznělo jako c.
- Obsah sleduje aktualizovanou prezentaci: snímek 8 ověřuje meze Wilsonova
  intervalu dosazením, vysvětluje hodnotu 1,96 a uvádí pokrytí 64 %
  Waldova intervalu; snímek 10 uvádí vzdálenosti Newcombovy konstrukce;
  snímek 16 je nový výklad jednoho podílu třemi způsoby (přesná *p*-hodnota
  0,017, přibližná 0,0098, překlopení chvostů); snímek 19 počítá
  standardizované reziduum seniorů dosazením; snímek 21 doplňuje
  konzervativní vodítko a hrubost aproximace; snímek 24 převrácený poměr
  rizik a poměr šancí v retrospektivní studii.

## Místa ke kontrole

- **Délka.** Nejdelší úseky mají snímky 8 (345 slov), 16 (334 slov),
  19 (300 slov) a 10 (273 slov). Kandidáti na zkrácení bez ztráty hlavní
  linie: vysvětlení hodnoty 1,96 a hodnota pro π = 0,40 na snímku 8,
  věta o kritických hodnotách 1,96² = 3,84 na snímku 16 a Pearsonovo
  reziduum na snímku 19.
- **Jména** mají původní pravopis kromě přepisů Woldův, Denjelsová
  a Kramérovo. Nahrávku s nimi po poslechu schválil autor 2026-12-18.
- **Desetinná čísla ve větách s předložkou** zůstávají v základním tvaru
  („od nula​celá​tři​nula do nula​celá​sedm​nula“, „činil šest​celých​osm
  procenta“), jak je obvyklé při čtení po číslicích.
- **Snímek 16** popisuje tři vodorovné osy levého grafu a barvy chvostů
  podle vykresleného snímku; hodnoty 0,0139, 0,0032 a 0,017 čte stejně
  jako poznámky.

## Číselná kontrola

Hodnoty ve výkladu byly dne 2026-12-17 nezávisle přepočteny v Pythonu se
SciPy přímo ve skriptu, který scénář sestavuje (`tmp/k09/build_scenar.py`
v ignorované složce): 70 kontrol bez rozdílu. Patří k nim Waldův
a Wilsonův interval a ověření jeho mezí, skórový test, pokrytí 64 %,
přesný binomický test (0,0139; 0,0032; 0,017), normální a chí-kvadrát
aproximace (1,94; 2,58; 6,667; 0,0098), Newcombova konstrukce, test se
společným podílem, test dobré shody, tabulka stresu, rezidua tabulky
zvládání včetně jmenovatele 2,966 (z přesných podílů), příklad
letního času, Fisherův test, míry ve studii Danielsové, McNemarův
a znaménkový test. Simulovaná *p*-hodnota 6,8 % a aspirinová procenta jsou
převzaty z kapitoly a výkladového sešitu.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| kvantil | kvantyl | Závazný požadavek autora podle TEXT2SPEECH.md. |
| statistika | statystyka a tvary | Tvrdé ti podle R53. |
| studie | studyje, studyji | Tvrdé di; návaznost na předchozí scénáře. |
| standardizovaný | standardyzovaný a tvary | Tvrdé di. |
| alternativní, konzervativní, relativně, retrospektivní | alternatyvní, konzervatyvní, relatyvně, retrospektyvní | Tvrdé ti v přejatých slovech. |
| kritická, teoreticky | kritycká, teoretycky a tvary | Tvrdé ti. |
| homogenita | homogenyta a tvary | Tvrdé ni. |
| senioři | senyjoři, senyjory a tvary | Tvrdé ni a přechod mezi samohláskami. |
| Wald, Danielsová | Woldův, Denjelsová a tvary | Volba autora po poslechu 2026-12-18; původní pravopis četl hlas s „a“ a počeštěle. |
| Wilson, Newcomb, Fisher, McNemar, Howell, Field, Pearson | původní pravopis s českými koncovkami | Upřesnění R53 z 2026-12-01; bez poslechového ověření. |
| Cramérovo V | Kramérovo vé | Český přepis švédského příjmení; bez poslechového ověření. |
| chí-kvadrát, p-hodnota, z-test, t-test | chí​kvadrát, pé​hodnota, zed​test, té​test | Spojovník nahrazen U+200B. |
| p, π, π₀, z, N, f, e, q, V, φ | pé, pí, pí s indexem nula, zed, velké en, ef, é, kvé, vé, fí | Mluvené názvy písmen. |
| indexy j+ a +l | „s indexem jé plus“, „s indexem plus el“ | Mluvené indexy. |
| APA | á​pé​á | Návaznost na předchozí scénáře. |
| shrnout, shoda, neshodný, schopnost | s​hrnout, s​hoda, nes​hodný, s​chopnost | Pravidlo sh/sch. |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny a koncovky, například ve slovech rozdíl, podíl,
deseti, lidi, děti, nic, mladí, kontrolní, pilotní, normální, exaktní,
sociální a kategoriální. Výpis ponechaných slov je v manifestu.

## Kontroly textu

Ověřeno všech 30 značek právě jednou, ve správném pořadí a se shodným
titulkem jako v PPTX; za značkou nenásleduje prázdný řádek a mezi snímky
je právě jeden. Vstup pro syntézu neobsahuje značky, číslice, matematické
značky, řecká písmena, spojovníky mimo „-li“, URL, zkratky psané verzálkami,
samostatná písmena, tvary desetin/setin/tisícin, běžné mezery uvnitř
víceslovných čísel ani původní rizikové podoby (kvantil, statisti…, studie,
senior…, dřívější přepisy jmen). Nulové mezery (492) byly ověřeny kódem
znaku; všechny stojí mezi písmeny a text neobsahuje doslovný řetězec
`\u200b`.

## Omezení

Kontrola je pouze textová; syntéza ani poslech nebyly její součástí. Výslovnost
v nahrávce po poslechu schválil autor. Časy snímků
nahrávky jsou v `web_audio.chapter_starts`.
