# Scénář k prezentaci kapitoly 10

Připraveno 2026-11-30, zkráceno 2026-12-01. Pro syntézu použijte
[mluvený text v UTF-8](kapitola_10_korelace_scenar.txt).
Tento dokument ani [manifest](kapitola_10_korelace_scenar_manifest.json)
se nepředčítají.

Scénář doprovází **snímky 1–47** [prezentace](kapitola_10_korelace.pptx),
včetně titulku, obsahu, pěti předělů (snímky 3, 11, 17, 24 a 39) a řešených
příkladů. Vychází z [poznámek v DOCX](kapitola_10_poznamky.docx).
Vynechává závěrečné procvičování na snímcích 48–55, otázky k zamyšlení,
organizační pokyny a bibliografické zápisy.

Text má **4 172 slov** oproti původním 8 249. Při tempu 105–125 slov za
minutu vychází odhad na **33–40 minut** bez dalších pauz. Pro srovnání,
scénáře kapitol 7–9 mají 4 827 až 5 002 slov. Kapitola 10 má více snímků,
proto jsou úseky kratší. Hlas a nastavení popisuje
[TEXT2SPEECH.md](../../docs/TEXT2SPEECH.md).

## Rozsah a obsahová kontrola

Zkrácený výklad zachovává orientaci v grafech, význam koeficientů a řešené
výpočty kovariance, Pearsonova korelačního koeficientu, průměrných pořadí,
Kendallova tau, testu nulové korelace, Fisherova intervalu, permutačního
testu a percentilového intervalu metodou bootstrap. Druhé přepočty,
doplňkové hodnoty z tabulek a podrobnosti jednotlivých grafů lze najít
ve [snímcích](kapitola_10_korelace.pptx) a [poznámkách](kapitola_10_poznamky.docx).
Návaznost na výklad, terminologii a schválené konvence uvádí
[karta kapitoly](../../docs/kapitoly/10-korelace.md).

Při zkrácení se současně zpřesnil výklad heteroskedasticity (26), zadání
absolutní hodnoty testové statistiky do Excelu (28), nulová hypotéza
a interpretace permutačního testu (34–36) a znaménko testové statistiky
podle pořadí skupin (45). Snímek 45 uvádí kladnou hodnotu pro skupinový
kontrast z kapitoly 8. Narace vysvětluje i zápornou hodnotu při uvedeném
kódování pro výpočet korelace. Původní prezentace a poznámky zůstávají
jako samostatné podklady.

Desetinná čísla se čtou po jednotlivých číslicích za desetinnou čárkou,
například „nula celá nula šest sedm“. U jednoduchých množství a jednotek
se používá přirozený zápis, například „tři a půl bodu“. Z funkcí Excelu
zůstaly ve scénáři CORREL, RANK.AVG, T.DIST.2T, FISHER, FISHERINV
a PERCENTIL.INC.

## Číselná kontrola

Přepočet s daty prezentace v R 4.5.1 dne 2026-12-01 ověřil 90 skupin hodnot
bez rozdílu. Kontrola používala `tmp/chapter10-presentation/check.R`;
tvorba grafů byla při přepočtu v paměti vypnuta. Samostatný přepočet všech
720 přiřazení u příkladu se šesti studenty potvrdil 48 krajních výsledků
pro Kendallovo tau i Spearmanův korelační koeficient. Na snímku 45 vychází
statistika pro korelaci −2,34275 a pro kontrast běžný minus krátký spánek
+2,34275. Oba testy mají oboustrannou pé-hodnotu 0,02420.

## Slovník výslovnosti

| Odborný zápis | Zápis pro syntézu | Původ a stav |
|---|---|---|
| kvantil | kvantyl | Závazný požadavek autora podle R53. Správný přednes potvrdil autor dne 2026-12-01. |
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
| trénink | trénynk a tvary | Tvrdé ni v přejatém slově; jazykové posouzení. |
| Pearson, Spearman, Kendall | Pearsonův, Spearmanův, Kendallův a další české tvary | Původní pravopis jmen podle pokynu autora z 2026-12-01. |
| Anscombe, Anscombův kvartet | Anscombe, Anscombův kvartet | Původní pravopis podle pokynu autora. |
| Fisher, McNemar, Cohen | Fisherův, McNemarův, Cohenův a další české tvary | Původní pravopis jmen podle pokynu autora. |
| bootstrap, jitter | bootstrap, jitter | Původní anglický zápis podle pokynu autora. |
| p-hodnota, t-test, t-rozdělení, z-skór | pé-hodnota, té-test, té-rozdělení, zed-skór | Mluvené názvy se spojovníky podle R53. |
| *r*, *r*s, ρ | er, er s indexem es, ró | Mluvené názvy písmen a indexu. |
| τ, τ*a*, τ*b* | tau, tau á, tau bé | Název řeckého písmene a indexu. |
| *z*r, *z* | zed s indexem er (dále zed er), zed | Mluvený zápis „zed“ jako ve scénáři kapitoly 9. |
| φ | fí | Mluvená značka podle kapitoly 9. |
| tvar obráceného U | tvar obráceného ú | Název písmene, aby nezaznělo jako předložka. |
| A, B (hodnotitelé) | Á, Bé | Názvy písmen. |
| CORREL | korel | Čtení souvislého názvu funkce. |
| FISHER, FISHERINV | Fisher, Fisher-inv | Původní pravopis jména a mluvené členění druhé funkce. |
| RANK.AVG | rank-tečka-á-vé-gé | Zkratka AVG hláskována; projektová volba, bez poslechového ověření. |
| T.DIST.2T | té-tečka-dyst-tečka-dva-té | Návaznost na scénáře kapitol 7 a 8. |
| PERCENTIL.INC | percentyl-tečka-ink | Tvrdé ti a čtení souvislých částí; bez poslechového ověření. |

Zbývající výskyty di/ti/ni a dí/tí/ní byly posouzeny v kontextu. Ponechány
jsou české měkké skupiny, například ve slovech rozdíl, podíl, tisíc, titíž,
hodnotitel, hvězdičky, matici, hladině, nikoli a jejich tvarech, a měkké
koncovky slov lineární, monotónní, normální, konkordantní, absolutní, korelační a permutační. Slovo univerzální bylo nahrazeno
obratem „obecně platná“. Nejde o plošnou náhradu skupin písmen. Výpis
ponechaných slov je v manifestu.

## Kontroly textu

Manifest vytváří skript `tmp/chapter10-presentation/scenar-manifest.cjs`
(spouští se z kořene projektu). Ověřuje všech 47 oznámení snímků právě
jednou a ve správném pořadí a skončí chybou, pokud text obsahuje číslici,
matematickou či typografickou značku, řecké písmeno, URL, samostatné písmeno
latinky jako nepřepsaný symbol nebo nežádoucí variantu ze slovníku výslovnosti. Konce řádků jsou LF bez BOM (`.gitattributes`).
Manifest uchovává SHA-256 scénáře a podkladů, rozsah znaků a počet slov
každého snímku, soubor grafu u grafových snímků a slovník.

## Nahrávka 2026-12-01

Soubor `kapitola_10_korelace_Adam.mp3` v této složce má délku 35 minut
11 sekund a obsahuje značky pro všech 47 výkladových snímků. Vytvořil ho
Creative Claw modelem ElevenLabs v4, hlasem Adam – Velvety and
Conversational, s jazykem `cs`. Scénář se rozdělil před snímky 20 a 35.
Do skutečného vstupu pro syntézu se podle
[R53](../../docs/rozhodnuti/postupy-a-dokumentace.md#r53-doplneni-2026-12-01)
na 12 místech doplnil znak U+200B. Přesný vstup a pracovní výstupy
jsou místně v `tmp/chapter10-audio-elevenlabs/`.

Text vrácený službou a její časování slov pokrývají celý vstup.
Délka MP3 odpovídá součtu délek úseků, dekódování proběhlo bez chyb
a kontrola nezjistila úseky ticha o délce alespoň tří sekund pod
hranicí −50 dB. Poslech ani nezávislý přepis neproběhly. Podrobné
výsledky a časy značek jsou v [manifestu](kapitola_10_korelace_scenar_manifest.json).
