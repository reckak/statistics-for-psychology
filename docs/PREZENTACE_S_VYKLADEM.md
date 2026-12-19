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
- Stránky vznikají jen na výslovné vyžádání a po kapitolách. Hotové jsou
  kapitoly 1–10; zařazení další kapitoly je samostatný úkol.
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
  `audio.chapter_starts` se začátkem výkladu každého snímku. Zapisují je
  skripty webové verze nahrávky spolu s `web_audio.chapter_starts`.
- **Webová verze nahrávky** podle oddílu níže.

## Obsah a podoba stránky

- Stránka obsahuje všechny snímky prezentace. Výkladové snímky mají zvuk,
  závěrečné procvičování je bez zvuku.
- **Text vedle snímku** pochází z podrobných poznámek v DOCX, které jsou
  hlavním místem jejich znění. Nepoužívej scénář ve výslovnostním zápisu
  ani heslovité poznámky z PPTX.
- **Organizační pokyny** pro výuku se na webu pro samostudium vynechávají.
  Generátor je pozná jen podle začátku odrážky „Organizace:“ nebo
  „Doporučený postup:“ (kurziva není nutná).
- **Řešení úloh** procvičování jsou ve výchozím stavu sbalená v bloku
  „Ukázat řešení“. Týká se snímků s titulkem „Úloha N“ a „Práce v Excelu“.
  Poznámky ostatních snímků procvičování (úvod, popis cvičné studie) řešení
  nemají a zůstávají vidět.
- **Odkazy na interaktivní vizualizace** jsou v podrobných poznámkách
  v odrážce „Vyzkoušejte si:“ podle
  [PREZENTACE.md](PREZENTACE.md#odkazy-na-vizualizace). Na stránce vedou
  na stránku vizualizace v knize.
- **Soubory ke stažení:** vedle nahrávky stránka nabízí doprovodný sešit
  k procvičování (`*_cviceni.xlsx`), grafy k jeho řešení
  (`*_cviceni_grafy.pdf`), sešit výkladu (`*_vyklad.xlsx`) a grafy k řešení
  jednotlivé úlohy prezentace (`*_uloha_N_*_grafy.pdf`), pokud je kapitola
  má. Na web je kopírují vzory v `resources` souboru `_quarto.yml`.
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
  snímek, osnova s titulky snímků, rychlost a časová osa se značkami začátků
  snímků. Mezerník spouští a pozastavuje, šipky přecházejí mezi snímky.
  Popisky ovládání jsou české.
- **Rychlost:** číselné pole 0,75–2× s tlačítky po 0,01 (podržené tlačítko
  krokuje dál). Hodnotu lze i zapsat, s čárkou nebo tečkou. V poli fungují
  šipky nahoru a dolů po 0,01 a Page Up a Page Down po 0,1. Hodnota mimo
  rozmezí se upraví na mez, nečitelný zápis se vrátí na platnou rychlost.
- **Šipky pod snímkem:** v pruhu pod obrázkem jsou dvě stejně široká
  tlačítka jen se šipkou na předchozí a další snímek. Zbylou šířku mezi
  nimi zabírá ukazatel postupu s číslem snímku (hlavně pro procvičování
  a prohlížení bez zvuku); obrázek nezakrývají. Stejně jako
  tlačítka nahoře posunou nahrávku na výklad cílového snímku a nemění, zda
  hraje; snímek procvičování nahrávku pozastaví, protože k němu výklad není.
- **Otázky k zamyšlení:** v poznámkách zůstane vidět otázka, odpověď se
  zobrazí až po kliknutí na „Zobrazit odpověď“.
- **Uložení pozice:** prohlížeč si pamatuje snímek, pozici a rychlost.
  Odkaz `#snimek-NN` otevře daný snímek. Data neopouštějí prohlížeč.
- **Rozložení:** stránka má širší hlavní sloupec (1200 px místo 800 px,
  nastavení `grid` v její hlavičce), takže přehrávač zůstává s nabídkou
  na středu okna; úvodní text drží běžnou šířku. Snímek a poznámky stojí
  vedle sebe, pokud je přehrávač široký aspoň 880 px; jinak jsou pod sebou.
  Na celé obrazovce se snímek zvětší podle šířky i výšky okna. Bez
  JavaScriptu zůstane čitelný sled snímků s poznámkami.
- **Obnova nahrávky:** podepsaná adresa nahrávky ve vydání po čase vyprší.
  Po chybě načtení, po 8 s zaseknutého přehrávání nebo po posunu, který
  neskončil v cíli, přehrávač nastaví zdroj znovu a pokračuje na zvoleném
  místě.
- **Jiná verze nahrávky:** časy snímků platí jen pro verzi nahrávky, pro
  kterou byla stránka vytvořena (její délka je v `data-delka`). Liší-li se
  délka načtené nahrávky o víc než 2 s, přehrávač zobrazí varování, že se
  snímky nemusí přepínat současně s výkladem.

## Nahrávka na webu

- **Originál zůstává.** Původní MP3 ze syntézy se nemění.
- **Webová verze** je převod originálu do mono s datovým tokem podle volby
  autora (dohodnuto 96 kb/s). Ukládá se do složky prezentace jako
  `<základ>_<hlas>_<tok>k.mp3`; časy snímků zapisuje skript do manifestu
  (`web_audio`).
- **Nahrávky po snímcích:** scénáře podle
  [R97](rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni)
  čísla snímků nevyslovují a každý snímek se syntetizuje zvlášť
  ([pravidlo](TEXT2SPEECH.md#nahravky-po-snimcich)). Originálem jsou surové
  snímky v místní složce `audio/kapitola_NN/`. Webovou verzi z nich bez střihu
  řeči sestaví `scripts/prezentace-audio-snimky.cjs` a zapíše časy snímků
  do manifestu. Sloučená nahrávka v plném datovém toku nevzniká.
- **Starší nahrávky s oznámeními** (kapitoly 4–10 do 2026-12-17): na webu
  se snímky přepínají samy, proto se z webové verze vystřihnou oznámení
  snímků („Snímek dvacet tři.“) a na prvním snímku i věty, které vysvětlují
  postup podle čísel snímků. Originál je zachovává. Vystřižené úseky zapisuje
  skript do manifestu.
- **Kontrola střihu:** skript ověří délku každého vystřiženého úseku proti
  textu scénáře a tempu řeči a vytvoří ukázku všech míst střihu za sebou.
  Před zveřejněním ji předej autorovi k poslechu.
- **Úložiště.** Nahrávky se necommitují. Kvůli velikosti nepatří do
  repozitáře (limit souboru 100 MiB) ani na GitHub Pages (web do 1 GB);
  ukládají se do vydání `prezentace-audio` na GitHubu.
- **Zveřejnění** nahrávky ve vydání proveď jen na výslovný pokyn autora.
  Stránka odkazuje na stabilní adresu
  `releases/download/prezentace-audio/<soubor>`. Nahrazením souboru téhož
  názvu se změní nahrávka na webu bez nového renderu; to je bezpečné jen
  při stejných časech snímků (např. jiný datový tok). Nová verze s jinými
  časy (jiný střih nebo syntéza) patří do vydání současně se zveřejněním
  stránky s novými časy: na dosud zveřejněné stránce by se snímky
  přepínaly jinde než výklad a přehrávač by hlásil jinou délku nahrávky.
  Nahrávka má být ve vydání dřív, než se stránka zveřejní sloučením do
  `main`; jinak přehrávač hlásí chybu načtení (Safari a WebKit hned po
  otevření stránky).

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
  - že časy snímků rostou a nepřesahují délku nahrávky;
  - že odkazy na vizualizace vedou na existující stránky a žádná se
    neopakuje. Vizualizaci, na kterou odkazuje kapitola a poznámky ne,
    jen ohlásí.
- **Uložená stránka:** `--kontrola` ověří, že odpovídá zdrojům.
- **Kniha:** po zařazení stránky vykresli celou knihu a spusť
  `check-html.cjs`.
- **Přehrávač:** spusť `check-prehravac.cjs` v Chromiu i ve WebKitu
  s místní webovou verzí MP3. Po zveřejnění nahrávky spusť kontrolu ještě
  s volbou `--github`; ověří i to, že ve vydání je verze, pro kterou je
  stránka vytvořena.
- **Vizuální kontrola:** prohlédni stránku na počítači i na mobilu.
- **Omezení:** WebKit pro Windows není Safari. Chování na iPhonu
  a v Safari uváděj jako neověřené, dokud neproběhne skutečná zkouška.
