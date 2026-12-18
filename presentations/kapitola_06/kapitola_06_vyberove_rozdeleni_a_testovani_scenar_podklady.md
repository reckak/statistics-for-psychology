# Scénář k prezentaci kapitoly 6

## Aktuální revize 2026-12-18

[Scénář](kapitola_06_vyberove_rozdeleni_a_testovani_scenar.txt) pokrývá snímky 1–31. Má 5 101 slov bez značek při dělení běžnými mezerami (dříve 5 331). Orientačně jde o 41–49 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Předpoklady modelu, oba směry rozdílu, porovnání testů po řádcích a více testů. Změněné komentáře mají čísla 1, 4, 5, 6, 10, 14, 16, 17, 21, 23, 25, 26, 29, 30, 31.

[Manifest](kapitola_06_vyberove_rozdeleni_a_testovani_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 391 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Slovo „studie“ má scénář od 2026-12-18 na snímcích 1, 12 a 16 v běžném pravopisu ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie-pravopis)); tyto snímky byly po poslechu znovu nahrány. Na snímcích 4, 7, 10, 19, 23, 26, 27, 29 a 31 zůstává zápis „s​tudyje“, podle kterého vznikla jejich nahrávka. Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-11-02, převedeno podle R97 2026-12-17. Mluvený text je v souboru
[kapitola_06_vyberove_rozdeleni_a_testovani_scenar.txt](kapitola_06_vyberove_rozdeleni_a_testovani_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_06_vyberove_rozdeleni_a_testovani_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–31** [prezentace](kapitola_06_vyberove_rozdeleni_a_testovani.pptx),
včetně titulku, obsahu, šesti předělů (snímky 3, 9, 13, 18, 24 a 28)
a výkladových řešených příkladů. Vychází z prezentace a
[podrobných poznámek](kapitola_06_poznamky.docx), zkrácených pro poslech.
Vynechává závěrečné procvičování na snímcích 32–38 (úlohy a práci v Excelu),
otázky k zamyšlení a organizační pokyny.

Text má **5 331 slov** (slova jednoho čísla spojená nulovou mezerou se počítají
jako jedno slovo; dřívější verze se slovním ohlašováním snímků a běžnými mezerami
v číslech měla 5 714 slov). Při tempu 105–125 slov za minutu vychází odhad na
**43–51 minut** bez dalších pauz; stará nahrávka dřívější verze trvala 46:07.
Nová syntéza nebyla spuštěna; hlas a nastavení popisuje
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Formát scénáře

Scénář je připraven podle dohody autora z 2026-12-17 ([R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Titulek odpovídá titulku snímku v PPTX. Snímky se slovně
  neohlašují a úvod nevysvětluje čísla snímků (věta „Na začátku každého úseku
  uslyšíte jeho číslo“ z dřívější verze je odstraněna).
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků nové nahrávky vzniknou až z časování slov po syntéze.
- Desetinná čísla se čtou po číslicích: celá část číslovkou, potom „celá“,
  „celé“ nebo „celých“ a jednotlivé číslice včetně nul, například
  „šest​celých​osm​osm“, „nula​celá​nula​nula​jedna​dva“ nebo
  „minus jedna​celá​devět​šest“. Tvary „desetin“, „setin“, „tisícin“
  a „desetitisícin“ ani „jedna a půl“ či „tři čtvrtiny“ se už nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvě​stě“, „třicet​pět“, „deset​tisíc“, „čtyřem​stům​devadesáti​sedmi“);
  mezi číslem a jednotkou či jiným slovem zůstává běžná mezera, „minus“
  je samostatné slovo. Totéž platí pro výslovnostní přepisy se spojovníkem
  („pé​hodnota“, „zed​skór“, „té​test“) a názvy funkcí Excelu
  („norm​tečka​dyst“, „norm​tečka​es​tečka​dyst“). Do vstupu se už nic nedoplňuje.

## Obsahové úpravy proti verzi z 2026-11-02

- **Snímek 19** pojmenovává populační průměry jako na snímku: „mí s indexem
  čeká“ a „mí s indexem nečeká“ (dříve mí s indexem jedna a dvě).
- Formulace podle jazykových konvencí R76 a aktuálních snímků: „rozdíl průměrů“
  na snímcích 4, 17, 20, 21, 22, 23 a 27; „vede ke stejnému průměru“ (6),
  „vede k přesnějšímu odhadu“ (9), „jaké výsledky by z něj vycházely“ (18),
  „v jiné dvojici výběrů by rozdíl mohl vyjít o několik sekund větší či menší“
  (23), „průměr skupiny je o čtyři body nižší než norma“ místo „pokles“ (30)
  a „z levého chvostu vychází pé​hodnota“ (30).
- Kvůli čtení po číslicích jsou přeformulována místa s desetinnými čísly
  v nepřímých pádech, například „vydělíme hodnotou jedna​celá​pět“ (16),
  „součin hodnot jedna​celá​devět​šest a jedna​celá​pět“ (16, 30) nebo „na
  každý připadá dvě​celé​pět procenta“ (22). Pravděpodobnost 0,25 zní jako
  „nula​celá​dva​pět“ (5, 30), jak ji uvádějí snímky.
- Vstup je bez spojovníků: „Ptáme-li se“ a „Je-li“ zní nyní „Pokud se ptáme“
  a „Pokud je“. Místo „univerzální hranice“ zní „všeobecně platná hranice“.

## Místa ke kontrole

- **Snímek 16:** věta „vyjde přibližně u dvě​celé​tři procenta výběrů“ drží
  číslo v prvním pádě podle R97; v běžné řeči by zazněl tvar „u dvou celých
  tří procent“.
- **Délka:** nejdelší úseky mají snímky 30 (433 slov, dva testy vedle sebe),
  16 (268 slov, řešený výpočet), 31 (263 slov) a 10 (253 slov). Kandidáti na
  zkrácení bez ztráty hlavní linie: příklad s vyloučením dvou možností u
  binomického testu (30), opakované vysvětlení kritického oboru s hranicí osmi
  správných odpovědí (30) a poslední shrnující odstavec snímku 31.
- **Snímek 21** čte přibližnou pé​hodnotu jako „nula​celá​nula​nula​jedna​dva“
  a připomíná, že přesný normální výpočet dává 0,001 18.
- **Výslovnostní přepisy** převzaté z verze 2026-11-02 (Hauelovy, studyje,
  skrínyng, typování a norm​tečka​es​tečka​dyst) nebyly ověřeny poslechem.

## Číselná kontrola

Hodnoty ve výkladu byly 2026-12-17 přepočteny v Pythonu přímo ve skriptu,
který scénář sestavuje (math, `statistics.NormalDist`, `scipy.stats`), bez
rozdílu: rozdíl průměrů 6,88 s; σ tří dob 12,25 s; součet devíti průměrů 315
a směrodatná chyba 8,66 s; směrodatné chyby podílu 0,097 a 0,048; směrodatné
chyby průměru 3, 1,5 a 0,75 s a odhad 1,46 s; plochy 0,9772 a 0,0228 (asi jeden
výběr ze 44); podíl řidičů nad 38 s v modelu gama 0,37; meze 32,06 a 37,94 s;
směrodatná chyba rozdílu 2,12 s; *z* = 1,41, jeden chvost 0,0786 a oba 0,157;
směr testu u rozdílu 4 s 0,059, 0,030 a 0,970; *z* = 3,24, jeden chvost
0,0006 a pé​hodnota 0,0012 (asi jedna dvojice z 833); kritické hodnoty
±1,96 a ±4,16 s; síla 0,29, 0,65 a 0,96 a pro 400 řidičů 0,81; smyšlený
rozdíl 2,9 s s *z* = 1,37 a pé​hodnotou 0,17; stejný rozdíl jednoho bodu
s pé​hodnotou 0,62 a směrodatnou chybou 0,2 bodu; binomické pravděpodobnosti
0,014, 0,041 a 0,102; *z*-test s *z* = −2, pé​hodnotou 0,023, kvantilem 1,645
a kritickou hodnotou 46,71; 1 − 0,95<sup>20</sup> ≈ 0,64. Výsledky simulací
(6,77; 2,74; 1,51 s; 34, 73 a 95 %; 2,3, 3,6, 0,5, 2,4 a 2,2 %; 0,02 s;
497 zamítnutí; výběr s průměrem 36,5 s) jsou převzaty z kapitoly 6 a ze
skriptu `scripts/kapitola_06-prezentace-grafy.R`; simulace se znovu nespouštěla.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| statistika, statistický, statisticky | statystyka, statystycký, statystycky a tvary | Tvrdé ti podle R53; převzato z verze 2026-11-02. |
| alternativní, alternativa | alternatyvní, alternatyva a tvary | Tvrdé ti; koncovka ní zůstává měkká. |
| standardizovaný | standardyzovaný a tvary | Tvrdé di. |
| systematický, automaticky, praktický, kritický, problematický | systematycký, automatycky, praktycký, kritycký, problematycký a tvary | Tvrdé ti. |
| relativní, pozitivní, negativní | relatyvní, pozityvní, negatyvní a tvary | Tvrdé ti; koncovky zůstávají měkké. |
| medián | medyán | Tvrdé di. |
| kvantil | kvantyl a tvary | Závazný požadavek autora (TEXT2SPEECH.md). |
| studie | studyje, studyji, studyjích | Tvrdé di s vyjádřením přechodu mezi samohláskami. |
| tipování, tipoval, tipů | typování, typoval, typů | Účelový přepis tvrdého ti. |
| screening | skrínyng a tvary | Účelový český zápis anglického výrazu. |
| Howellovy | Hauelovy | Výslovnostní zápis příjmení. |
| *p*-hodnota, *z*-skór, *z*-test, *t*-test | pé​hodnota, zed​skór, zed​test, té​test a tvary | Spojovník nahrazen U+200B podle TEXT2SPEECH.md. |
| NORM.DIST, NORM.S.DIST | norm​tečka​dyst, norm​tečka​es​tečka​dyst | Názvy funkcí Excelu podle TEXT2SPEECH.md. |
| H<sub>0</sub>, H<sub>1</sub>, μ<sub>čeká</sub>, μ<sub>nečeká</sub> | há s indexem nula, há s indexem jedna, mí s indexem čeká, mí s indexem nečeká | Mluvené názvy značek a indexů; indexy podle snímku 19. |
| μ, σ, σ<sub>*m*</sub>, *s*<sub>*m*</sub>, π, α, β, *m*, *n*, *s*, *p* | mí, sigma, sigma s indexem em, es s indexem em, pí, alfa, beta, em, en, es, pé | Mluvené názvy písmen. |
| víceslovná a desetinná čísla | dvě​stě, třicet​pět, deset​tisíc, šest​celých​osm​osm, nula​celá​nula​nula​jedna​dva, minus jedna​celá​devět​šest | R97 (2026-12-17). |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány jsou
české měkké skupiny, například ve slovech řidiči, hodina, hladina, tisíc, podíl,
třetí, ani a nikoli, a měkké koncovky slov normální, centrální, limitní,
konkrétní, informační a alternatyvní. Výpis ponechaných slov je v manifestu.
Slova se skupinou sh/sch scénář neobsahuje.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytváří skript
`tmp/k06/build_scenar.py` (ignorovaná pracovní složka, spouští se z kořene
projektu; převzat ze skriptu kapitoly 3). Skončí chybou, pokud značky snímků
1–31 nejsou právě jednou a v pořadí, liší se od titulků v PPTX nebo zůstanou
ve vstupu, a pokud vstup obsahuje číslici, matematickou či typografickou
značku včetně spojovníku, řecké písmeno, URL, zkratku z velkých písmen,
samostatné písmeno latinky mimo předložky a spojky, původní rizikovou podobu
ze slovníku, tvar „tip“, tvary „desetin“, „setin“ a „tisícin“, slovní
„a půl“ či „tři čtvrtiny“ u čísla, běžnou mezeru uvnitř čísla, slovo
začínající sh/sch bez U+200B nebo U+200B mimo písmena. Ve vstupu je 435
znaků U+200B ve 107 různých slovech; jejich výpis je v manifestu. Manifest
uchovává SHA-256 scénáře, vstupu a podkladů, rozsah znaků a počet slov
každého snímku, grafy na grafových snímcích a slovník.

## Nahrávka

Místní nahrávka `kapitola_06_vyberove_rozdeleni_a_testovani_Adam.mp3`
(Creative Claw, `speech/heygen-voice-1`, hlas Adam, čeština, rychlost 1,
46:07, 31 značek kapitol) vznikla 2026-11-02 na výslovnou žádost autora
z **předchozí verze scénáře** (SHA-256 `bfda3274…`; dřívější manifest uváděl
hash pracovní kopie s konci řádků CRLF `c24a0528…`, obsah je shodný). Tehdy
proběhly technické kontroly souboru (dekódování, délka, pořadí, úrovně
a pauzy), nikoli poslech. Údaje o ní zůstávají v klíči `audio` manifestu
i s časy kapitol. Nahrávka **neodpovídá** tomuto scénáři: liší se úvodem,
slovním ohlašováním snímků, čtením čísel a několika formulacemi. Novou syntézu
je třeba spustit jen na výslovnou žádost; MP3 se necommituje.
