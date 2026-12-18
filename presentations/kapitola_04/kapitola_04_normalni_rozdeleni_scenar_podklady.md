# Scénář k prezentaci kapitoly 4

## Aktuální revize 2026-12-18

[Scénář](kapitola_04_normalni_rozdeleni_scenar.txt) pokrývá snímky 1–33. Má 3 687 slov bez značek při dělení běžnými mezerami (dříve 3 715). Orientačně jde o 29–35 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Standardizace, modelové percentilové pořadí, odečítání z grafů a pravý chvost. Změněné komentáře mají čísla 6, 14, 17, 18, 19, 20, 21, 23, 27, 28, 30, 32.

[Manifest](kapitola_04_normalni_rozdeleni_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 367 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17. Mluvený text je v souboru
[kapitola_04_normalni_rozdeleni_scenar.txt](kapitola_04_normalni_rozdeleni_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_04_normalni_rozdeleni_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–33** [prezentace](kapitola_04_normalni_rozdeleni.pptx),
včetně titulku, obsahu a pěti předělů (snímky 3, 7, 13, 19 a 23).
Vychází z [podrobných poznámek](kapitola_04_poznamky.docx), zkrácených pro
poslech. Vynechává závěrečné procvičování na snímcích 34–41 (předěl, úlohy 1–6
a práci v Excelu), otázky k zamyšlení a organizační pokyny.

Text má **3 715 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**30–35 minut** bez dalších pauz. Pro srovnání: scénář kapitoly 1 má
3 954 slov, kapitoly 2 3 913 slov a kapitoly 3 5 045 slov. Syntéza nebyla
spuštěna; hlas a nastavení popisuje [TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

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
  „nula​celá​osm​čtyři​jedna“, „jedna​celá​devět​šest​nula“ nebo
  „šedesát​dva​celých​osm​dva“. Tvary „desetin“, „setin“ a „tisícin“ se
  nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („čtyřicet​dva“, „devadesátý​devátý“, „dvou​set“); mezi číslem a jednotkou
  či jiným slovem zůstává běžná mezera, „minus“ je samostatné slovo. Totéž
  platí pro názvy funkcí Excelu („norm​tečka​es​tečka​dyst“), výrazy
  „zed​skór“, „té​skór“, „í​kvé​skór“ a „kvé​kvé​graf“ a pravidlo sh/sch
  („s​hrnuli“, „s​hoda“, „s​chopnost“, „S​chéma“). Do vstupu se už nic nedoplňuje.

## Rozsah a místa ke kontrole

Výklad sleduje pořadí snímků a jejich grafy: u každého grafu pojmenuje osy
či části a řekne, čeho si všimnout. Autor by měl zkontrolovat zejména:

- **Délku.** Nejdelší úseky mají snímky 21 (190 slov, steny a staniny),
  5 (185 slov, *z*-skór a testy A a B), 18 (175 slov, hodnoty k zapamatování)
  a 10 (165 slov, plocha a hustota). Kandidáti na zkrácení: druhý odstavec
  snímku 21 (podíly v pásmech) a závěrečný příklad prostředních 99 % na
  snímku 18.
- **Snímek 18** nečte celou tabulku devíti hodnot. Vyjmenuje čtyři nejčastěji
  používané hodnoty (0,674; 1,645; 1,960; 2,576), odkáže na hodnoty 1, 2 a 3
  z orientačního pravidla a doplní 2,326 a 3,291.
- **Snímek 9** zápis *N*(μ, σ) nečte znak po znaku. Popisuje jej slovy
  („velkým písmenem en a v závorce oba parametry“) a model *N*(50, 10) uvádí
  průměrem a směrodatnou odchylkou.
- **Snímek 20** má na snímku zkratku SD, scénář říká „směrodatná odchylka“.
- **Snímky 27–32** zmiňují barevně zvýrazněné percentily jen na prvním
  z nich. U dalších uvádějí hodnoty, které by model odhadl špatně, podle
  poznámek.
- **Výslovnost** přepisů stanyn, leptokurtycké, platykurtycké, mezokurtycké,
  dyagnostycký a norm​tečka​es​tečka​inv je jazykovým návrhem bez poslechu.

Starší nahrávka `kapitola_04_normalni_rozdeleni_Adam.mp3` v hlavní pracovní
složce (mimo Git) vznikla z dřívější podoby prezentace a tomuto scénáři
neodpovídá.

## Slovník výslovnosti a kontroly

Slovník výslovnosti, posouzená slova s di/ti/ni, nezávislý přepočet hodnot
a výsledky textových kontrol jsou v [manifestu](kapitola_04_normalni_rozdeleni_scenar_manifest.json).
Kontrola je pouze textová: scénář neobsahuje číslice, matematické značky,
řecká písmena, zkratky, URL ani značky snímků ve vstupu pro syntézu; žádné
slovo jednoho čísla neodděluje běžná mezera a každá nulová mezera stojí mezi
písmeny. Poslech ani syntéza nebyly její součástí.
