# Scénář k prezentaci kapitoly 1

## Aktuální revize 2026-12-18

[Scénář](kapitola_01_od_otazky_k_datum_scenar.txt) pokrývá snímky 1–33. Má 3 837 slov bez značek při dělení běžnými mezerami (dříve 3 954). Orientačně jde o 31–37 minut při tempu 105–125 slov za minutu, bez dalších pauz. Čísla spojená nulovými mezerami mohou odhad prodloužit.

Přechod od pozorování k experimentu, vymezení měřené vlastnosti, reliabilita a datová matice. Změněné komentáře mají čísla 2, 4, 9, 12, 13, 19, 22, 23, 24, 30, 32, 33.

[Manifest](kapitola_01_od_otazky_k_datum_scenar_manifest.json) obsahuje aktuální slovník, kontrolní součty, počty slov a pozice všech snímků. Ověřeno pořadí značek, návaznost rozsahů a 67 nulových mezer. Číselné kontroly níže se vztahují k původnímu výkladu. Nahrávka podle tohoto scénáře vznikla 2026-12-18 po snímcích ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)); údaje jsou v manifestu (`audio`, `web_audio`), po poslechu ji 2026-12-18 schválil autor.

Po poslechu seznamu výslovnosti autorem má scénář na snímcích 9, 11 a 12 zápis „mechanyzmus“ místo „mechanysmus“ ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)). Starší záznamy níže mají původní zápis.

Slovo „studie“ má scénář od 2026-12-18 zapsané s nulovou mezerou za „s“, „s​tudyje“, na snímcích 1, 4, 8, 9, 11, 12, 14, 15 a 29 ([upřesnění R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie)). Tyto snímky byly po úpravě znovu nahrány. Starší záznamy níže mají původní zápis.

## Podklady k verzi ze 17. 12. 2026

Následující záznam popisuje dřívější rozsah, přepisy a výsledky kontrol. Pro syntézu platí aktuální scénář a slovník v manifestu.

Připraveno 2026-12-17. Mluvený text je v souboru
[kapitola_01_od_otazky_k_datum_scenar.txt](kapitola_01_od_otazky_k_datum_scenar.txt)
(UTF-8, konce řádků LF, bez BOM). Tento dokument ani
[manifest](kapitola_01_od_otazky_k_datum_scenar_manifest.json) se nepředčítají.

Scénář doprovází **snímky 1–33** [prezentace](kapitola_01_od_otazky_k_datum.pptx),
včetně titulku, obsahu a sedmi předělů (snímky 3, 6, 10, 17, 20, 26 a 31).
Vychází z [podrobných poznámek](kapitola_01_poznamky.docx), zkrácených pro
poslech. Vynechává závěrečné procvičování na snímcích 34–45, otázky
k zamyšlení, organizační pokyny a bibliografické údaje; jména autorů citovaných
studií v mluveném výkladu nezaznějí.

Text má **3 954 slov**. Při tempu 105–125 slov za minutu vychází odhad na
**32–38 minut** bez dalších pauz (scénář kapitoly 10 má 4 172 slov).
Hlas a nastavení syntézy popisuje
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Formát scénáře

Scénář je připraven podle dohody autora z 2026-12-17 ([R97](../../docs/rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)):

- Každý snímek uvádí samostatný řádek `[Snímek N: titulek]`, který se
  nevyslovuje. Snímky se slovně neohlašují a úvod nevysvětluje čísla snímků.
- **Vstup pro syntézu** je scénář bez řádků se značkami (řádek značky se
  vynechá i se svým koncem řádku). Manifest u každého snímku uvádí značku
  (`marker`) a rozsah znaků `start_character`–`end_character` v tomto vstupu;
  časy snímků vzniknou až z časování slov po syntéze.
- Desetinná čísla se čtou po číslicích: celá část číslovkou, potom „celá“,
  „celé“ nebo „celých“ a jednotlivé číslice, například „jedna​celá​tři​šest“
  nebo „šest​celých​osm“. Tvary „desetin“, „setin“ a „tisícin“ se nepoužívají.
- Slova jednoho čísla spojuje přímo ve scénáři nulová mezera U+200B
  („dvacet​pět“, „sto​pět“, „čtyř​set​osmdesáti“); mezi číslem a jednotkou či
  jiným slovem zůstává běžná mezera, „minus“ je samostatné slovo. Totéž platí
  pro kódy účastníků („pé​nula​jedna“), „í​kvé“ a pravidlo sh/sch
  („s​chéma“, „s​hrnout“). Do vstupu se už nic nedoplňuje.

## Rozsah a místa ke kontrole

Výklad sleduje pořadí snímků a jejich grafy: u každého schématu pojmenuje
osy či části a řekne, čeho si všimnout. Autor by měl zkontrolovat zejména:

- **Snímek 12** (společná příčina a společný následek) patří k nepovinnému
  rozšíření; scénář to říká a úsek lze při syntéze vynechat.
- **Snímek 9** zmiňuje převahu studií ze západních, vzdělaných a bohatých
  společností bez jména autorů; **snímek 30** popisuje záměrně nesmyslný test
  bez odkazu na Borsbooma a Mellenbergha; **snímek 19** schéma bez odkazu
  na Billieta. Zdroje jsou uvedeny v poznámkách a na snímcích.
- **Snímek 14** nečte tabulku po řádcích, ale shrnuje, které dvojice názvů
  učebnice používá.
- **Snímek 23** obsahuje nejvíc čísel (převod stupňů Celsia na stupně
  Fahrenheita, poměr jedna celá tři šest, minuty); zápis je vhodné poslechem
  ověřit jako první.
- Nové výslovnostní přepisy (dyskrétní, definyce, motyvace, mechanysmus,
  predyktor) nebyly ověřeny poslechem.

## Číselná kontrola

Hodnoty ve výkladu byly dne 2026-12-17 přepočteny v Pythonu proti kapitole
a prezentaci bez rozdílu: převod 10, 15, 20 a 25 °C na 50, 59, 68 a 77 °F,
rozdíl 5 °C = 9 °F, poměry 20/10 = 2 a 68/50 = 1,36; 8 h = 480 min
a 4 h = 240 min; výběr 100 z 1 000 studentů s pravděpodobností 10 %;
2, 3 a 4 podporovatelé ze 6 ve schématu výběrové variability; hodnoty
datové matice (P01, P05, P06) a oprava P04 z 50 na 5 hodin podle formuláře;
zaokrouhlení 6,8 i 7,2 h na 7 h; kód chybění −99 mimo přípustný rozsah
0–24 h.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| statistika, statistický, statisticky | statystyka, statystický, statystické a tvary | Tvrdé ti podle R53; návaznost na scénáře kapitol 6–10. |
| studie, studijní | studyje, studyji, studyí; studyjní | Tvrdé di; návaznost na předchozí scénáře. |
| validita | validyta a tvary | Tvrdé di; návaznost na scénář kapitoly 10. |
| ordinální | ordynální a tvary | Tvrdé di; návaznost na scénář kapitoly 10. |
| diskrétní, diskrétnost | dyskrétní, dyskrétnost | Tvrdé di v přejatém slově; jazykové posouzení. Ve scénáři kapitoly 5 zůstal původní pravopis. |
| definice | definyce a tvary | Tvrdé ni; jazykové posouzení. Ve scénáři kapitoly 8 zůstal tvar definici. |
| motivace, motivovaný | motyvace, motyvovaný a tvary | Tvrdé ti v přejatém slově; jazykové posouzení. |
| mechanismus | mechanysmus a tvary | Tvrdé ni v přejatém slově; jazykové posouzení. |
| prediktor | predyktor a tvary | Tvrdé di; jazykové posouzení. Ve scénáři kapitoly 5 zůstal tvar prediktivní. |
| identifikační, identifikátor | identyfikační, identyfikátor | Tvrdé ti; návaznost na scénář kapitoly 9. |
| reprezentativnost, reprezentativní | reprezentatyvnost, reprezentatyvní | Tvrdé ti; obdoba relatyvní a alternatyvní. |
| teoreticky, automaticky, systematický | teoretycky, automatycky, systematycké | Tvrdé ti; návaznost na předchozí scénáře. |
| schéma, schopnost, shrnout, shrnuje, shora, shodně | s​chéma, s​chopnost, s​hrnout, s​hrnuje, s​hora, s​hodně | Pravidlo sh/sch v TEXT2SPEECH.md; U+200B ověřeno kódem znaku. |
| P01, P04, P05, P06 | pé​nula​jedna a obdobně | Jeden mluvený celek kódu (R53). |
| IQ | í​kvé | Podle ukázky v TEXT2SPEECH.md. |
| víceslovná a desetinná čísla | dvacet​pět, sto​pět, šedesát​osm, jedna​celá​tři​šest, minus devadesát​devět | R97 (2026-12-17). |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny, například ve slovech rozdíl, ticho, tisíce, nic,
rodina, studenti, deseti a jejich tvarech, a měkké koncovky slov konkrétní,
nominální, kauzální, laboratorní a operacionální. Slova diakritika, politický,
respondenti a alternativní výklad obchází jiným vyjádřením. Výpis
ponechaných slov je v manifestu.

## Kontroly textu

Scénář, vstup pro syntézu a manifest vytváří skript
`tmp/chapter01-presentation/build_scenar.py` (ignorovaná pracovní složka,
spouští se z kořene projektu). Skončí chybou, pokud značky snímků 1–33
nejsou právě jednou a v pořadí, liší se od titulků v PPTX nebo zůstanou ve
vstupu, a pokud vstup obsahuje číslici, matematickou či typografickou
značku, řecké písmeno, URL, samostatné písmeno latinky, původní rizikovou
podobu ze slovníku, tvary „desetin“, „setin“ a „tisícin“, běžnou mezeru
uvnitř čísla, slovo začínající sh/sch bez U+200B nebo U+200B mimo písmena.
Ve vstupu je 55 znaků U+200B v 27 různých slovech; jejich výpis je
v manifestu. Manifest uchovává SHA-256 scénáře, vstupu a podkladů, rozsah
znaků a počet slov každého snímku, grafy na grafových snímcích a slovník.

## Nahrávka

Současnou nahrávku popisuje úvod tohoto dokumentu a manifest (`audio`, `web_audio`).
