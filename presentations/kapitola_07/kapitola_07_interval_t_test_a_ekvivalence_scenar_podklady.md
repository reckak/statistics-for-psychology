# Scénář k prezentaci kapitoly 7

## Aktuální revize 2026-12-18

[Scénář](kapitola_07_interval_t_test_a_ekvivalence_scenar.txt) pokrývá snímky 1–32. Má 4 352 slov bez značek při dělení běžnými mezerami (dříve 4 553). Orientačně jde o 35–41 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Směrodatná chyba, návaznost příkladů a společné čtení intervalů a testů. Změněné komentáře mají čísla 1, 4, 6, 10, 12, 14, 17, 18, 23, 29, 30, 32.

[Manifest](kapitola_07_interval_t_test_a_ekvivalence_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 479 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po poslechu seznamu výslovnosti autorem čte scénář na snímku 32 zkratku CI česky, „cé​í“ místo „sí​aj“ ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)). Starší záznamy níže mají původní zápis.

Slovo „studie“ má scénář od 2026-12-18 v běžném pravopisu, na snímcích 18, 25, 27, 29, 30, 31 a 32 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie-pravopis)). Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-11-09, převedeno podle R97 2026-12-17. Mluvený text je v souboru
[kapitola_07_interval_t_test_a_ekvivalence_scenar.txt](kapitola_07_interval_t_test_a_ekvivalence_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_07_interval_t_test_a_ekvivalence_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–32** [prezentace](kapitola_07_interval_t_test_a_ekvivalence.pptx),
včetně titulku, obsahu, šesti předělů (snímky 3, 8, 15, 20, 24 a 28)
a výkladových řešených příkladů. Vychází z prezentace a
[podrobných poznámek](kapitola_07_poznamky.docx), zkrácených pro poslech.
Vynechává závěrečné procvičování na snímcích 33–40 (předěl, úlohy 1–6 a práci
v Excelu), otázky k zamyšlení a organizační pokyny. Nepřidává nepovinná
rozšíření kapitoly.

Text má **4 553 slov** (slova jednoho čísla spojená nulovou mezerou se počítají
jako jedno slovo; dřívější verze se slovním ohlašováním snímků a běžnými
mezerami v číslech měla podle svého manifestu 4 827 slov). Při tempu 105–125 slov
za minutu vychází odhad na **36–44 minut** bez dalších pauz; stará nahrávka
dřívější verze trvala 38:43. Hlas a nastavení syntézy
popisuje [TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Formát scénáře

Scénář je připraven podle dohody autora z 2026-12-17 ([R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Titulek odpovídá titulku snímku v PPTX. Snímky se slovně
  neohlašují a úvod nevysvětluje čísla snímků (věta „Každý úsek začíná jeho
  číslem“ z dřívější verze je odstraněna).
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků nahrávky jsou v `web_audio.chapter_starts`.
- Desetinná čísla se čtou po číslicích: celá část číslovkou, potom „celá“,
  „celé“ nebo „celých“ a jednotlivé číslice včetně nul, například
  „čtyřicet​dva​celých​nula​osm“, „nula​celá​nula​dva​tři“ nebo
  „minus jedna​celá​osm​jedna​osm“. Tvary „setin“ a „tisícin“ ani „a půl“
  či „čtvrt bodu“ se už nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvacet​pět“, „čtyři​sta“, „třemi​sty​devadesáti​devíti“); mezi číslem
  a jednotkou či jiným slovem zůstává běžná mezera, „minus“ je samostatné
  slovo. Totéž platí pro výslovnostní přepisy se spojovníkem („pé​hodnota“,
  „té​test“, „zed​test“, „kvé​kvé​graf“, „pé​dé​í“) a názvy funkcí Excelu
  („té​tečka​inv“, „té​tečka​dyst​tečka​dva​té“). Do vstupu se už nic nedoplňuje.

## Obsahové úpravy proti verzi z 2026-11-13

- **Jazykové konvence R76:** srovnání s normou zní „průměr pod normou“ místo
  „pokles“ (snímky 1, 6 a 17), „odhadovaný průměr je o čtyři body pod normou“
  (17) a „o jedna​celá​pět bodu nižší než norma“ (32). Vazby „X dává/dal Y“
  jsou nahrazeny: „vedou ke stejnému rozhodnutí“ (2, 22), „ke stejnému
  rozhodnutí vede porovnání“ (16), „u zed​testu vyšla“ (17), „v jiném běhu
  může vyjít jiný počet“ (7), „vychází statystyka“ (18, 32) a „mohou vést ke
  čtyřem kombinacím“ (28).
- **Soulad s aktuálními snímky a poznámkami:** snímek 4 doplňuje, na co test
  neodpověděl (průměr čtyřicet​devět, nebo čtyřicet bodů); snímek 5 příklad
  jiného výběrového průměru a význam šířky intervalu; snímek 11 větu o menším
  výběru a širším intervalu; snímek 12 rozklad rozšíření intervalu na
  nula​celá​čtyři​dva bodu za kvantil a nula​celá​osm​tři bodu za vyšší *s*;
  snímek 14 větu, že nezávislost je důležitější a výpočtem se neopraví;
  snímek 17 závislost příčinného závěru na tom, jak se studenti do skupiny
  dostali; snímek 23 „nejde o rozpor“ a soustředění celé hladiny do jednoho
  chvostu; snímek 26 obecné znění hypotéz s mí s indexem nula a deltou;
  snímek 27 větu, že průměr nemůže být zároveň pod čtyřiceti​sedmi i nad
  padesáti​třemi; snímek 30 závěry z tabulky („statystycky, ale ne věcně
  významný“, „nerozhodnuto“, příliš malé studyje, častý omyl a doložený
  důležitý rozdíl jen u Dé a Há).
- **Čtení po číslicích:** desetinná čísla v nepřímých pádech jsou
  přeformulována do prvního pádu, například „má dolní mez … a horní mez …“
  (12, 17, 18, 22, 32), „nejužší interval měří … nejširší …“ (13),
  „násobíme ji kvantylem přibližně jedna​celá​devět​šest“ (6) a „za mezemi
  minus a plus jedna​celá​devět​šest jen čtyři​celé​osm procenta“ (10).
  „Devadesát sedm a půl procenta“ zní „devadesát​sedm​celých​pět procenta“,
  „čtyři a půl bodu“ přesně „čtyři​celé​pět​čtyři bodu“ (22), „čtyřicet osm
  a půl“ „čtyřicet​osm​celých​pět“ (30, 32), „o čtvrt bodu“
  „o nula​celá​dva​čtyři bodu“ (17) a „pokles o půl bodu“ v úvodu
  „průměr jen nepatrně pod normou“ (1).
- **Vstup bez spojovníků:** „Je-li“ zní „Pokud je“ (5), „té-postupy“
  „postupy založené na té​rozdělení“ (14) a „větší kvantyl té-interval“
  „větší kvantyl interval“ (12). Místo „univerzální“ zní „všeobecně platná“ (14).
- **Skupina sh:** „s​hrnuje“ (19), „s​hoda“ (29) a „s​hody“ (31).

## Místa ke kontrole

- **Délka:** nejdelší úseky mají snímky 30 (260 slov, čtyři kombinace),
  23 (218 slov), 27 (199 slov), 4 (195 slov), 25 (192 slov) a 10 (191 slov).
  Kandidáti na zkrácení bez ztráty hlavní linie: poslední odstavec snímku 30
  (opakuje rozlišení dvou otázek ze snímku 26), poznámka o „centrálním“
  intervalu v literatuře (23) a podrobné zdůvodnění celkové hladiny TOST (27).
- **Čísla v prvním pádě podle R97** znějí místy méně přirozeně: „širší asi
  o jedna​celá​dva​čtyři bodu“ (12), „jen asi o nula​celá​dva​čtyři bodu pod
  normou“ (17) a „o jedna​celá​pět bodu nižší“ (32). Snímek 17 má „o čtvrt
  bodu“; scénář uvádí přesnou hodnotu.
- **Úvod (snímek 1)** místo „o půl bodu“ říká „jen nepatrně pod normou“,
  aby nepotřeboval zlomek ani desetinné číslo v nepřímém pádě.
- **Výslovnostní přepisy** převzaté z verze 2026-11-09 (Hauelovy, studyje,
  té​tečka​dyst, tost, sí​aj) a nový zápis „té​tečka​dyst​tečka​dva​té“ nebyly
  ověřeny poslechem. Samostatná písmena Á, É a Í jsou záměrné názvy studií.

## Číselná kontrola

Hodnoty ve výkladu byly 2026-12-17 přepočteny v Pythonu se SciPy přímo ve
skriptu, který scénář sestavuje, bez rozdílu: 95% interval při známé σ
(42,08; 49,92) a jednostranná pé​hodnota *z*-testu 0,023; šířky 90%, 95%
a 99% intervalu 6,58, 7,84 a 10,30 a pro 100 studentů 3,92; kvantily
*t*<sub>0,975</sub> 2,776, 2,262, 2,064 a 1,984 a normovaný 1,960; interval
s *t*-kvantilem (41,46; 50,54), rozšíření o 1,24 bodu (0,42 kvantil, 0,83
výběrová *s*); pokrytí s násobkem 1,96 93,8 %, 91,8 % a 87,8 %; *t* = −1,818,
plocha vlevo 0,041, vpravo 0,959, oboustranně 0,082, kritická hodnota −1,711,
pé​hodnota při *s* = 10 0,028; 90% interval (42,24; 49,76); oblast nezamítnutí
45,46 až 54,54; PDI: *s*<sub>*m*</sub> 1,682, *t* 2,45, pé​hodnota 0,017
a interval (100,75; 107,50); podíly pod 40 body 15,9 %, 24,2 % a 9,7 %;
studie B (47,52; 49,48), (47,68; 49,32), pé​hodnota 0,003 a TOST 0,001;
studie A 0,057 a F 1; zařazení všech devíti studií do kombinací souhlasí
s prezentací. Výsledky simulací (94 a 96 intervalů ze 100, šířky 5,60 až
12,01, mimo ±1,96 4,79 % a 12,43 %) byly vypsány ze `scripts/kapitola_07.R`
v R 4.5.1 s nastavenými seedy a souhlasí s grafy prezentace.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| statistika, statistický, statisticky | statystyka, statystycký, statystycky a tvary | Tvrdé ti podle R53; převzato z verze 2026-11-09. |
| alternativa, alternativní | alternatyva, alternatyvní a tvary | Tvrdé ti; koncovka ní zůstává měkká. |
| kritický | kritycký a tvary | Tvrdé ti. |
| standardizovaný | standardyzovaný a tvary | Tvrdé di. |
| automaticky, systematický, systematicky, teoretický | automatycky, systematycký, systematycky, teoretycký a tvary | Tvrdé ti. |
| normativní | normatyvní a tvary | Tvrdé ti; koncovka ní zůstává měkká. |
| individuální | indyviduální | Tvrdé di. |
| kvantil | kvantyl a tvary | Závazný požadavek autora (TEXT2SPEECH.md). |
| studie | studyje, studyji, studyjí | Tvrdé di s vyjádřením přechodu mezi samohláskami. |
| Howell, Howellovy | Hauel, Hauelovy | Výslovnostní zápis příjmení. |
| *p*-hodnota, *t*-test, *t*-rozdělení, *z*-test, Q–Q graf | pé​hodnota, té​test, té​rozdělení, zed​test, kvé​kvé​graf a tvary | Spojovník nahrazen U+200B podle TEXT2SPEECH.md. |
| T.INV, T.DIST, T.DIST.2T, T.INV.2T | té​tečka​inv, té​tečka​dyst, té​tečka​dyst​tečka​dva​té, té​tečka​inv​tečka​dva​té | Názvy funkcí Excelu podle TEXT2SPEECH.md. |
| PDI, TOST, APA, *SD*, CI, *M* | pé​dé​í, tost, á​pé​á, es​dé, sí​aj, velké em | Mluvené zkratky; TOST jako slovo, CI anglicky. |
| *m*, *s*, *t*, μ, μ<sub>0</sub>, σ, α, Δ, *H*<sub>0</sub>, *H*<sub>1</sub> | em, es, té, mí, mí s indexem nula, sigma, alfa, delta, há s indexem nula, há s indexem jedna | Mluvené názvy písmen a indexů. |
| studie A až I | Á, Bé, Cé, Dé, É, Ef, Gé, Há, Í | Názvy písmen. |
| shrnuje, shoda, shody | s​hrnuje, s​hoda, s​hody | Pravidlo sh/sch podle TEXT2SPEECH.md. |
| online, Excel | online, Excelu | Anglické výrazy v původním zápisu. |
| víceslovná a desetinná čísla | dvacet​pět, čtyři​sta, nula​celá​nula​dva​tři, čtyřicet​dva​celých​nula​osm, sto​čtyři​celých​jedna​dva​pět, minus jedna​celá​osm​jedna​osm | R97 (2026-12-17). |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány jsou
české měkké skupiny, například ve slovech hladina, podíl, rozdíl, studenti,
deseti, nikdy, odvodit, proti a totiž, a měkké koncovky slov absolutní,
centrální, inverzní, konkrétní, referenční, alternatyvní, normatyvní
a indyviduální. Výpis ponechaných slov je v manifestu.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytvořily skripty
`tmp/k07/build_scenar.py` a `tmp/k07/write_manifest.py` (ignorovaná pracovní
složka, spouštějí se z kořene projektu). Kontrola ověřila, že značky snímků
1–32 jsou právě jednou a v pořadí, odpovídají titulkům v PPTX, za značkou
nenásleduje prázdný řádek, mezi snímky je právě jeden a ve vstupu žádná značka
ani slovní ohlášení snímku nezůstaly. Vstup neobsahuje číslici, matematickou či
typografickou značku včetně spojovníku a uvozovek, řecké písmeno, URL, zkratku
z velkých písmen, původní rizikovou podobu ze slovníku, tvar „tip“, slovo
„univerzální“, tvary „desetin“, „setin“ a „tisícin“, „půl“ ani „čtvrt“,
běžnou mezeru uvnitř čísla, slovo začínající sh/sch bez U+200B ani U+200B
mimo písmena. Samostatná písmena kromě českých předložek a spojek jsou jen
názvy studií Á, É a Í. Ve vstupu je 502 znaků U+200B ve 115 různých slovech;
jejich výpis je v manifestu. Manifest uchovává SHA-256 scénáře, vstupu
a podkladů, rozsah znaků a počet slov každého snímku, grafy na grafových
snímcích a slovník.

## Předchozí nahrávka

Místní nahrávka `kapitola_07_interval_t_test_a_ekvivalence_Adam.mp3`
(Creative Claw, `speech/heygen-voice-1`, hlas Adam, čeština, rychlost 1,
38:43, 32 značek kapitol) vznikla 2026-11-09 na výslovnou žádost autora
z **předchozí verze scénáře** (SHA-256 `1089ce3f…`; dřívější manifest uváděl
hash pracovní kopie s konci řádků CRLF `8d0a0c9a…`, obsah je shodný). Tehdy
proběhly technické kontroly souboru (dekódování, délka, pořadí, úrovně
a pauzy), nikoli poslech. Úprava snímku 23 podle
[R75](../../docs/rozhodnuti/kapitola-07.md#r75-oboustranny-jednostranny-interval)
z 2026-11-13 (SHA-256 `8fae621f…`, v pracovní kopii CRLF `8689ad3b…`) už
syntetizována nebyla. Údaje o nahrávce zůstávají v klíči `previous_audio` manifestu
i s časy kapitol, záznamem o úpravě po nahrávce a údaji předchozího manifestu.
Nahrávka **neodpovídá** tomuto scénáři: liší se úvodem, slovním ohlašováním
snímků, čtením čísel a několika formulacemi.
Současnou nahrávku popisuje úvod tohoto dokumentu. MP3 se necommituje.
