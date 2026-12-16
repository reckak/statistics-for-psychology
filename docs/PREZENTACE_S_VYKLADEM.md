# Prezentace s výkladem na webu

Tento dokument načti před tvorbou, úpravou nebo rozšířením stránek části
„Prezentace s výkladem“, jejich generátoru a přehrávače, před převodem
nahrávky do webové verze a před jejím zveřejněním ve vydání na GitHubu.
Platí společně s [AGENTS.md](../AGENTS.md). Podobu slidů a poznámek určuje
[PREZENTACE.md](PREZENTACE.md), scénáře a syntézu řeči
[TEXT2SPEECH.md](TEXT2SPEECH.md). Doklad schválení je
[R96](rozhodnuti/postupy-a-dokumentace.md#r96-prezentace-s-vykladem),
příkazy a závislosti jsou v [provozním návodu](provoz/prezentace-s-vykladem.md).

## Účel a kdy stránky vytvářet

- Stránka slouží studentům, kteří se učí z prezentací. Ukazuje snímek,
  vedle něj podrobné poznámky a ovládání zvukového výkladu. Snímek
  i poznámky se přepínají podle nahrávky. Přechod na jiný snímek posune
  nahrávku na jeho výklad.
- Stránky vznikají jen na výslovné vyžádání a po kapitolách. Pilotem je
  kapitola 10; zařazení další kapitoly je samostatný úkol.
- Výklad kapitoly obstojí bez stránky. Stránka nezavádí nové pojmy ani
  výklad. Není součástí PDF ani balíčku AI tutora.

## Předpoklady

- **Soulad s učebnicí.** Před vytvořením nebo obnovou stránky porovnej
  snímky a obě podoby poznámek s aktuálním textem kapitoly. Prověř zejména
  změny kapitoly od verze, ze které vycházel scénář (hash v manifestu), a od
  poslední úpravy prezentace. Prověř také změny registru terminologie
  a značení. Rozpory oprav v PPTX i DOCX podle PREZENTACE.md a změněné snímky
  vizuálně zkontroluj.
- **Nahrávka s časy snímků.** Manifest scénáře musí obsahovat
  `audio.chapter_starts` se začátkem výkladu každého snímku. Starší manifesty
  (kapitoly 5–8) mají časy v jiném tvaru a před použitím se sjednotí.
  Kapitola 4 manifest nemá a časy se vyčtou ze značek kapitol v MP3.
- **Webová verze nahrávky** podle oddílu níže.

## Obsah a podoba stránky

- Stránka obsahuje všechny snímky prezentace. Výkladové snímky mají zvuk,
  závěrečné procvičování je bez zvuku.
- **Text vedle snímku** pochází z podrobných poznámek v DOCX, které jsou
  hlavním místem jejich znění. Nepoužívej scénář ve výslovnostním zápisu
  ani heslovité poznámky z PPTX.
- **Organizační pokyny** pro výuku (odrážky začínající „*Organizace:*“) se
  na webu pro samostudium vynechávají.
- **Řešení úloh** procvičování jsou ve výchozím stavu sbalená v bloku
  „Ukázat řešení“. Úvodní snímek procvičování blok nemá.
- **Doprovodný sešit** k procvičování je na stránce ke stažení. Jeho cestu
  doplň mezi `resources` v `_quarto.yml`.
- **Úvod stránky** odkazuje na kapitolu a uvádí:
  - ovládání a rozsah zvukového výkladu;
  - že jde o syntetický hlas;
  - odkazy ke stažení.
- **Stránku generuje skript.** Soubor `quarto/prezentace_NN.qmd` neupravuj
  ručně. Změnu textu udělej v DOCX nebo PPTX, změnu šablony úvodu
  v generátoru.
- **Umístění v knize.** Stránka má ID `#sec-prezentace-NN` a patří do části
  „Prezentace s výkladem“ za statistickými aplikacemi a před přehledy;
  v nabídce je sbalená. Název souboru záměrně neobsahuje `kapitola_`:
  kontrola webu podle něj rozpoznává výkladové kapitoly.

## Přehrávač

- **Ovládání:** přehrát a pozastavit, posun o 10 s, předchozí a další
  snímek, osnova s titulky snímků, rychlost 0,75–2× a časová osa se značkami
  začátků snímků. Mezerník spouští a pozastavuje, šipky přecházejí mezi
  snímky. Popisky ovládání jsou české.
- **Uložení pozice:** prohlížeč si pamatuje snímek, pozici a rychlost.
  Odkaz `#snimek-NN` otevře daný snímek. Data neopouštějí prohlížeč.
- **Rozložení:** snímek a poznámky stojí vedle sebe, pokud je přehrávač
  široký aspoň 880 px; jinak jsou pod sebou. Lze přepnout na celou
  obrazovku. Bez JavaScriptu zůstane čitelný sled snímků s poznámkami.
- **Obnova nahrávky:** podepsaná adresa nahrávky ve vydání po čase vyprší.
  Po chybě načtení nebo po 8 s zaseknutého přehrávání přehrávač nastaví zdroj
  znovu a pokračuje na stejném místě.

## Nahrávka na webu

- **Originál zůstává.** Původní MP3 ze syntézy se nemění.
- **Webová verze** je převod originálu do mono se zachovanými značkami
  kapitol. Datový tok vybírá autor. Ukládá se vedle originálu jako
  `<základ>_<hlas>_<tok>k.mp3` a její údaje zapisuje generátor do manifestu
  (`web_audio`).
- **Úložiště.** Nahrávky se necommitují. Kvůli velikosti nepatří do
  repozitáře (limit souboru 100 MiB) ani na GitHub Pages (web do 1 GB);
  ukládají se do vydání `prezentace-audio` na GitHubu.
- **Zveřejnění** nahrávky ve vydání proveď jen na výslovný pokyn autora.
  Stránka odkazuje na stabilní adresu
  `releases/download/prezentace-audio/<soubor>`. Nahrazením souboru téhož
  názvu se změní nahrávka na webu bez nového renderu. Nahrávka má být ve
  vydání dřív, než se stránka zveřejní sloučením do `main`; jinak přehrávač
  hlásí chybu načtení (Safari a WebKit hned po otevření stránky).

## Nesoulad nahrávky s upravenými snímky

- Úprava snímků nebo poznámek po syntéze nevyvolá automaticky placené
  přegenerování; o něm rozhoduje autor podle TEXT2SPEECH.md.
- Dotčené snímky zapiš do manifestu (`post_audio_presentation_edits`:
  snímek, změna, dopad na nahrávku) a do autorské historie.
- Pokud se v rozsahu nahrávky změní počet nebo pořadí snímků, časy
  přestanou platit. Generátor pak skončí chybou a stránku nelze obnovit bez
  nové nahrávky nebo dohody s autorem. Změněný titulek snímku generátor jen
  ohlásí.

## Ověření před předáním

- **Generátor** ověřuje:
  - že obrázky odpovídají aktuálnímu PPTX;
  - shodu počtu a titulků snímků v PPTX a DOCX;
  - že časy snímků rostou a nepřesahují délku nahrávky.
- **Uložená stránka:** `--kontrola` ověří, že odpovídá zdrojům.
- **Kniha:** po zařazení stránky vykresli celou knihu a spusť
  `check-html.cjs`.
- **Přehrávač:** spusť `check-prehravac.cjs` v Chromiu i ve WebKitu
  s místní webovou verzí MP3. Po zveřejnění nahrávky spusť kontrolu ještě
  s volbou `--github`.
- **Vizuální kontrola:** prohlédni stránku na počítači i na mobilu.
- **Omezení:** WebKit pro Windows není Safari. Chování na iPhonu
  a v Safari uváděj jako neověřené, dokud neproběhne skutečná zkouška.
