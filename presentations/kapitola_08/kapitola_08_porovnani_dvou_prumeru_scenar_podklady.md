# Scénář k prezentaci kapitoly 8

## Aktuální revize 2026-12-18

[Scénář](kapitola_08_porovnani_dvou_prumeru_scenar.txt) pokrývá snímky 1–31. Má 4 650 slov bez značek při dělení běžnými mezerami (dříve 5 204). Orientačně jde o 37–44 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Párová data, trénink, rozdílné rozptyly, individuální účinky a zpráva o variantě B. Změněné komentáře mají čísla 1, 3, 8, 9, 10, 12, 13, 14, 16, 19, 20, 23, 24, 26, 27, 28, 31.

[Manifest](kapitola_08_porovnani_dvou_prumeru_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 353 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po složených číslovkách končících na 1–4 má scénář jednotně tvar „celých“ ([upřesnění R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-upresneni-2026-12-18)); týká se snímků 14, 18, 19. Starší příklady níže mají původní tvar.

Po poslechu seznamu výslovnosti autorem má scénář na snímcích 2, 19, 20, 21, 30 a 31 přepis „Velčův“, „Velčova“ a „Velčovým“ místo původního pravopisu jména Welch a na snímku 31 čte zkratku CI česky, „cé​í“ místo „sí​aj“ ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)). Starší záznamy níže mají původní zápis.

Slovo „studie“ má scénář od 2026-12-18 v běžném pravopisu, na snímcích 3, 4, 16, 18, 21, 23, 24, 28 a 31 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie-pravopis)). Starší záznamy níže mají původní zápis.

Po poslechu autora mají od 2026-12-18 nový zápis „Kouenovo“ (snímky 2, 9, 23 a 31) a „tréningem“, „tréningu“ (snímky 1, 9 a 27) ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-jmena)); tyto snímky byly znovu nahrány. Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17; nahrazuje scénář z 2026-11-17 s úpravami
z 2026-12-07. Mluvený text je v souboru
[kapitola_08_porovnani_dvou_prumeru_scenar.txt](kapitola_08_porovnani_dvou_prumeru_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_08_porovnani_dvou_prumeru_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–31** [prezentace](kapitola_08_porovnani_dvou_prumeru.pptx),
včetně titulku, obsahu a sedmi předělů (snímky 3, 7, 11, 15, 22, 25 a 29).
Vychází z [podrobných poznámek](kapitola_08_poznamky.docx), zkrácených pro
poslech, a z aktuálního znění snímků. Vynechává závěrečné procvičování na
snímcích 32–39 (úlohy 1–6 a práci v Excelu), otázky k zamyšlení
a organizační pokyny.

Text má **5 204 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**42–50 minut** bez dalších pauz. Předchozí scénář měl 5 030 slov. Nový
doplňuje výpočet s nenulovou testovanou hodnotou (snímek 9), popis nového
rozvržení grafu (snímek 16), riziko opačně zešikmených skupin (snímek 21)
a údaje zprávy o variantě A (snímek 31); slova přidává i čtení desetinných
čísel po číslicích. Hlas a nastavení syntézy popisuje
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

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
  „tři​celé​pět​nula“, „nula​celá​nula​nula​nula​čtyři“ nebo
  „minus jedna​celá​dva​dva“. Po předložce zůstává číslo v základním tvaru
  jako ve scénáři kapitoly 3 („od jedna​celá​devět​osm do pět​celých​nula​dva
  bodu“). Tvary „desetin“, „setin“ a „tisícin“ se nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvaceti​pěti“, „sto​devadesáti​osmi“, „tři​sta​devadesát​osm“); mezi
  číslem a jednotkou či jiným slovem zůstává běžná mezera, „minus“ je
  samostatné slovo. Totéž platí pro mluvené značky (té​test, pé​hodnota,
  kvé​kvé​graf, zed​test), název funkce Excelu, zkratky čtené po písmenech
  a pravidlo sh/sch („s​chéma“, „s​hodné“, „s​hrnutí“). Do vstupu se už nic
  nedoplňuje.

## Změny proti předchozímu scénáři

- **Formát podle R97:** vypuštěna slovní oznámení „Snímek …“ i pokyn
  postupovat podle čísel snímků; desetinná čísla se čtou po číslicích
  (dříve například „tři celé pět desetin“ nebo „nula celých šest set
  devadesát jedna tisícin“).
- **Výslovnost:** jména Welch, Cohen, Howell a slovo online mají původní
  pravopis podle [doplnění R53 z 2026-12-01](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-doplneni-2026-12-01)
  o výrazech k anglické výslovnosti (dříve Velčův, Kouenovo, Hauel, onlajn;
  shodně s Pearsonem a Cohenem ve scénáři kapitoly 10). Nově se uplatňuje
  pravidlo sh/sch a přepis „trénynk“ podle kapitoly 10. Slovo „definice“
  nový text nepoužívá; předchozí scénář měl na snímku 24 „definici“ bez
  přepisu, který by podle scénáře kapitoly 1 zněl „definyci“.
- **Obsah podle aktuálních snímků a poznámek:** snímek 9 přidává výpočet
  testu s nenulovou hodnotou (*t* ≈ 1,17; *p* ≈ 0,26); snímky 12, 17, 19
  a 27 mluví o odhadu směrodatné chyby; snímek 13 doplňuje, že i u příkladu
  s trojnásobnými hodnotami je párový odhad přesnější (2,31 proti 3,65);
  snímek 16 popisuje tři panely vedle sebe; snímek 19 krabicové grafy
  a opravenou hodnotu 3,41 (dříve 3,42); snímek 20 odkazuje na prostřední
  a pravý panel; snímek 21 řádek o normalitě; snímek 27 Gelmana a Sterna;
  snímek 31 náležitosti zprávy o variantě A.

## Místa ke kontrole

- **Délka.** Nejdelší úseky mají snímky 31 (347 slov), 16 (301), 9 (293),
  28 (288) a 27 (286). Kandidáti na zkrácení bez ztráty hlavní linie: údaje
  zprávy o variantě A (snímek 31), výpočet s nenulovou testovanou hodnotou
  (snímek 9) a popis pravého panelu (snímek 16).
- **Jména** Howell, Everitt, Gelman a Stern a slovo online mají původní
  pravopis, Welch a Cohen přepis (Velčův, Kouenovo). Nahrávku s nimi
  po poslechu schválil autor 2026-12-18.
- **Zkratky APA** na snímku 31 zní „velké em“, „es​dé“, „sí​aj“
  a „á​pé​á“ (velké em podle scénáře kapitoly 3).
- **Snímek 18** čte dva zlomky pod odmocninou slovy („jedna děleno sto plus
  jedna děleno sto“), aby nezazněl tvar „setina“.
- **Hodnoty s nulou za čárkou** (3,50, 50,00, 1,00, 4,0 aj.) zní se všemi
  číslicemi podle pravidla o zachování číslic; slovní shrnutí bez desetinné
  čárky („o dva body víc“) zůstávají celými čísly.

## Číselná kontrola

Hodnoty ve výkladu byly dne 2026-12-17 přepočteny v Pythonu se SciPy přímo
ve skriptu, který scénář sestavuje, bez rozdílu: párový test varianty A
z rozdílů na snímku 10, chybná analýza jako dvou nezávislých skupin,
příklad s trojnásobnými hodnotami, test s nenulovou testovanou hodnotou,
anorexie, směrodatné chyby v grafu poměru velikostí skupin, parkovací
studie a její *d*, klasický i Welchův test varianty B včetně korigovaných
stupňů volnosti a *d*, obě standardizace u anorexie, překrývající se
intervaly, změny ve dvou skupinách a obě studie ekvivalence. Průměry
sloupců 50,54 a 46,83, směrodatné odchylky 7,34 a 6,42, hmotnosti 37,75
a 41,05 kg, rozpětí skórů 23–59 a interval pro *d* [−0,13; 2,13] jsou
převzaty z kapitoly. Přepočet odhalil chybu zaokrouhlení v prezentaci:
klasický odhad směrodatné chyby varianty B je 3,4148 (kapitola: 3,415),
na dvě desetinná místa tedy 3,41, nikoli 3,42; tabulka na snímku 19 i obě
podoby poznámek byly opraveny.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| kvantil | kvantyl a tvary | Závazný požadavek autora (TEXT2SPEECH.md). |
| statistika, statistický, statisticky | statystyka, statystycký, statystycky a tvary | Tvrdé ti podle R53; návaznost na scénáře kapitol 1, 3 a 6–10. |
| studie | studyje, studyji, studyjí, studyí | Tvrdé di; návaznost na scénáře kapitol 1, 2 a 6–10. |
| standardizace, standardizovaný | standardyzace, standardyzovaný a tvary | Tvrdé di; návaznost na předchozí scénář. |
| identifikační | identyfikační | Tvrdé di; návaznost na scénáře kapitol 1 a 8. |
| trénink | tréningem, tréningu | V tvarech s koncovkou se vyslovuje g; volba autora po poslechu 2026-12-18. |
| aktivní, praktický | aktyvní, praktycký a tvary | Tvrdé ti; měkké koncovky zachovány. |
| Cohen | Kouenovo, Kouenova | Volba autora po poslechu 2026-12-18; původní pravopis četl hlas se znělým h. |
| Welch, Howell, Everitt, Gelman, Stern | původní pravopis s českými koncovkami (Welchův, Howellovy) | Doplnění R53 z 2026-12-01; nahrazuje přepisy Velčův, Kouenovo a Hauel. |
| online | online | Doplnění R53 z 2026-12-01; nahrazuje přepis onlajn. |
| *t*-test, *t*-rozdělení, *t*-postup, *z*-test | té​test, té​rozdělení, té​postup, zed​test | Mluvené značky s U+200B. |
| *p*-hodnota, Q–Q graf | pé​hodnota, kvé​kvé​graf | Mluvené značky s U+200B. |
| *d*, *t*, *m*<sub>D</sub>, *s*<sub>D</sub>, μ<sub>0</sub>, *n*, *s*<sub>p</sub>, σ | dé, té, em s indexem dé, es s indexem dé, mí s indexem nula, en, es s indexem pé, sigma | Mluvené názvy písmen a indexů. |
| varianty A a B | Á, Bé | Mluvené názvy písmen. |
| T.DIST.2T | té​tečka​dyst​tečka​dva​té | Pravidlo pro funkce Excelu v TEXT2SPEECH.md. |
| *M*, *SD*, CI, APA | velké em, es​dé, sí​aj, á​pé​á | Názvy písmen. |
| schéma, shodný, shoda, shrnutí | s​chéma, s​hodný, s​hoda, s​hrnutí a tvary | Pravidlo sh/sch; U+200B ověřen kódem znaku. |
| víceslovná a desetinná čísla | dvaceti​pěti, sto​devadesáti​osmi, tři​celé​pět​nula, minus jedna​celá​dva​dva | R97 (2026-12-17). |

Slovo diagnostika výklad nevyslovuje (snímek 28 mluví o dalším vyšetření).
Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny, například ve slovech rozdíl, podíl, deseti, ani,
lidi, totiž, matice, technickou a učebnice, a měkké koncovky slov
kontrolní, normální, mentální, populační či testováni. Výpis ponechaných
slov je v manifestu.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytváří skript
`tmp/chapter08-presentation/build_scenar.py` ze šablony
`tmp/chapter08-presentation/scenar_sablona.txt` (ignorovaná pracovní složka,
spouští se z kořene projektu). Skončí chybou, pokud značky snímků 1–31 nejsou
právě jednou a v pořadí, liší se od titulků v PPTX nebo zůstanou ve vstupu,
pokud je za značkou prázdný řádek, a pokud vstup obsahuje číslici,
matematickou či typografickou značku (kromě spojovníku u částice „-li“),
řecké písmeno, URL, zkratku z velkých písmen, samostatné písmeno latinky mimo
předložky a spojky, původní rizikovou podobu ze slovníku (i uvnitř složených
slov), tvary „desetin“, „setin“ a „tisícin“, běžnou mezeru uvnitř čísla,
slovo začínající sh/sch bez U+200B nebo U+200B mimo písmena. Ve vstupu je
487 znaků U+200B ve 133 různých slovech; jejich výpis je v manifestu.
Manifest uchovává SHA-256 scénáře, vstupu a podkladů, rozsah znaků a počet
slov každého snímku, slovník a výsledky přepočtu.

## Předchozí nahrávka

Současnou nahrávku popisuje úvod tohoto dokumentu. Místní MP3
`kapitola_08_porovnani_dvou_prumeru_Adam.mp3` z 2026-11-17 patří
k předchozímu scénáři s vyslovovanými oznámeními snímků (SHA-256
`d6e1765026f0376547b99d1350d6cc5da85ea6906a5fc3edf54cb525d16e50c0`)
a novému scénáři neodpovídá. Manifest ji eviduje v části `previous_audio`: údaje
o nahrávce, částech a značkách kapitol (`previous_audio.recording`), nastavení
syntézy, předchozí plán a neúspěšné pokusy, technické kontroly a revize
scénáře z 2026-12-07. Klíče, které oddíly níže uvádějí bez předpony
(například `revisions` nebo `audio.script_revised_after_audio`), jsou nyní
v `previous_audio.revisions_after_recording` a `previous_audio.recording`. Úplné znění
předchozího scénáře, manifestu a tohoto dokumentu je v historii Gitu.

## Historie předchozího scénáře

Následující oddíly jsou ponechány beze změny jako záznam o nahrávce
a úpravě předchozího scénáře. Popisují tehdejší znění s oznámeními snímků
a tehdejší výslovnostní přepisy.

<a id="audio-kapitoly-8-20261117"></a>

## Úplná nahrávka — 2026-11-17

Na výslovnou žádost autora převeden celý nezměněný scénář snímků 1–31
přes Creative Claw. Původně zadaný hlas HeyGen nebyl službou přijat;
požadavek byl odmítnut před syntézou bez účtování kreditů.
Následně autor výslovně zvolil `speech/elevenlabs-v4`, veřejné
`voice_id` `uYFJyGaibp4N2VwYQshk`, hlas **Adam – Velvety and Conversational**
a češtinu (`extras.language_code: cs`). Podle aktuálně načteného
`get_model_params` byly použity podporované parametry časových značek
a výstupu MP3 44,1 kHz / 192 kb/s. Rychlost, expressiveness boost,
SSML ani jiné nepodporované ovladače nebyly posílány. Uložené náhrady
služby vypnuty, protože požadované přepisy již obsahuje scénář.

Limit 10 000 znaků vyžadoval čtyři části na hranicích snímků:
1–11, 12–18, 19–26 a 27–31. Jejich text po spojení přesně odpovídá
scénáři. Všechny části byly dokončeny a spojeny přes Creative Claw
do jednoho WAV, bez prolínání a bez změny hlasitosti jednotlivých částí.
Nevznikla pouze dílčí sestava: operace zahrnula všechny čtyři vstupy.
Z WAV bylo lokálně vytvořeno jediné MP3 se společnou úpravou hlasitosti
celé nahrávky a 31 značkami snímků. Značky vycházejí z časů slov
poskytovatele a skutečných délek dekódovaných částí, nikoli z počtu slov.

Výstup: `presentations/kapitola_08/kapitola_08_porovnani_dvou_prumeru_Adam.mp3`.
Skutečná délka je přibližně **43:09**. MP3 zůstává místním souborem
ignorovaným Gitem; nebylo přidáno do prezentace ani publikováno na webu.
Scénář, slovník a veřejné údaje o výstupu uchovává manifest. Přesné
požadavky, identifikátory úloh, adresy médií, časované tokeny a pracovní
kontroly jsou v ignorovaném `tmp/ch08-audio-elevenlabs/`.

Technická kontrola ověřila dekódování bez chyb, všechny značky snímků,
shodu délky se součtem částí a nezkrácený začátek i konec časovaného textu.
Dekódovaný spojený WAV má přesně stejné vzorky jako čtyři vstupy
dekódované ve stejném formátu a seřazené za sebou. Tím je ověřeno pořadí,
úplnost i neexistence překrytí ve spoji. Slova vrácená v časových značkách
odpovídají celému scénáři po sjednocení mezer, interpunkce a velikosti
písmen. Nejde o nezávislou transkripci zvuku. Zkontrolována také hlasitost
a pauzy; přesné výsledky jsou v manifestu. **Poslech ani ověření
skutečné výslovnosti nebyly provedeny.**

Creative Claw vykázal 688 kreditů za čtyři převody a 2 kredity za spojení.

<a id="zmena-snimku-31-20261207"></a>

## Změna snímku 31 — 2026-12-07

Ukázka zprávy pro variantu B na snímku 31 nově uvádí podle
[R92](../../docs/rozhodnuti/kapitola-08.md#r92-interval-d-nestejne-rozptyly)
*d* = 1,00 (95% CI [−0,13; 2,13]) místo [0,29; 1,72], shodně
s [kapitolou](../../quarto/kapitola_08.qmd#sec-ukazka-sdeleni-08).
Na pokyn autora byly sladěny i poznámky ke snímku 31 v PPTX a DOCX:
snímek obsahuje *d* s intervalem už od autorských úprav z 2026-11-27,
podrobné poznámky však ukázku dosud popisovaly jako zkrácenou, k níž
*d* připojuje až kapitola. Nové poznámky uvádějí *d* s jmenovatelem
a intervalem a vysvětlují, že oba intervaly zahrnují nulu.

Na výslovný pokyn autora byl potom upraven i úsek
[scénáře](kapitola_08_porovnani_dvou_prumeru_scenar.txt) ke snímku 31;
nová syntéza spuštěna nebyla. Úsek už ukázku nepopisuje jako zkrácenou,
k níž úplnější zpráva teprve připojí Kouenovo dé. Po výsledku
Velčova testu nově čte *d* s jmenovatelem a mluveně zapsaný interval
(od minus nuly celých třinácti setin do dvou celých třinácti setin).
Shodně s podrobnými poznámkami vysvětluje, že oba intervaly jsou široké,
zahrnují nulu a jsou v souladu s testem, a že výpočet intervalu pro *d*
prezentace neprobírá. Věta o párových datech se přesunula do shrnutí
náležitostí zprávy. Úseky snímků 1–30 se nezměnily.

Scénář má nyní **5 030 slov** (dříve 4 934), tedy odhadem **40–48 minut**
při tempu 105–125 slov za minutu. Ověřeno: 31 oznámení snímků právě
jednou a ve správném pořadí, žádné číslice ani nezpracované značky,
kódování UTF-8 bez BOM s konci řádků LF. Mezi nově použitými slovy je
jediné se skupinou di/ti/ni/dí/tí/ní, „znění“, s měkkou výslovností,
a proto bez přepisu. Kouenovo dé a Velčův test používají přepisy
ze slovníku výše.

Následně byly na pokyn autora v celém scénáři nahrazeny spojovníky
uvnitř výslovnostních přepisů znakem U+200B podle
[doplnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-doplneni-2026-12-01-bez-spojovniku):
42 výskytů ve tvarech té​test, té​rozdělení, té​postup, pé​hodnota,
kvé​kvé​graf, té​tečka​dyst​tečka​dva​té, es​dé, sí​aj a á​pé​á.
Spojovník u částice „-li“ (například „Je-li“) je běžný pravopis,
nikoli výslovnostní přepis, a zůstal stejně jako ve scénáři kapitoly 10.
Ve scénáři nezůstal jiný spojovník; délka textu, hranice úseků i počty
slov se nezměnily. Tabulka slovníku výše zachovává zápis z 2026-11-17;
aktuální zápis s U+200B uvádí manifest.

[Manifest](kapitola_08_porovnani_dvou_prumeru_scenar_manifest.json)
uvádí nový otisk scénáře, počty slov a znaků a hranici úseku snímku 31.
Záznam `revisions` obsahuje předchozí otisk a otisky podkladů této
revize i převodu spojovníků; záznam `audio.script_revised_after_audio`
uvádí, že místní nahrávka MP3 odpovídá předchozímu znění. Nahrávka
nebyla změněna. Původní otisky PPTX a DOCX v oddílu `sources` popisují
stav podkladů z 2026-11-17, od něhož se oba soubory liší už po autorských
úpravách z 2026-11-27. Před případnou novou syntézou je proto třeba
ověřit soulad všech dotčených úseků, nejen snímku 31. Záznam o úpravě je
v [autorské historii](../../quarto/README.md#prezentace-08-2026-12-07).
