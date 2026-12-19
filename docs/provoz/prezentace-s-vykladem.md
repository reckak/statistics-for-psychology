# Prezentace s výkladem: sestavení, nahrávka a kontroly

[Zpět na provozní návody](../PROVOZ.md#prezentace-s-vykladem)

Pravidla obsahu a podoby stránek určuje [PREZENTACE_S_VYKLADEM.md](../PREZENTACE_S_VYKLADEM.md),
doklad [R96](../rozhodnuti/postupy-a-dokumentace.md#r96-prezentace-s-vykladem). Příkazy spouštějte
z kořene repozitáře; příklady jsou pro kapitolu 10.

## Závislosti

- **Desktopový PowerPoint** pro export snímků (COM; skript ho ukončí, jen pokud ho sám spustil).
- **pandoc** pro převod poznámek z DOCX: na `PATH`, nebo cesta v proměnné `PANDOC`.
- **ffmpeg a ffprobe** pro webovou verzi nahrávky (`winget install Gyan.FFmpeg`); generátor
  najde `ffprobe` na `PATH`, nebo podle proměnné `FFPROBE`.
- **Node** s Playwrightem z `node_modules` pro kontrolu; WebKit doinstaluje
  `npx playwright install webkit`.
- **GitHub CLI** (`gh`) pro nahrání nahrávky do vydání.

## Postup

1. **Soulad s učebnicí.** Porovnejte prezentaci a poznámky s aktuální kapitolou, opravte PPTX
   i DOCX a změny zapište podle [PREZENTACE_S_VYKLADEM.md](../PREZENTACE_S_VYKLADEM.md#předpoklady).
2. **Obrázky snímků a PDF export prezentace.**

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File scripts/prezentace-snimky.ps1 -Kapitola 10 -Pdf
   ```

   Vytvoří `assets/prezentace/kapitola_10/snimek-NN.png` (1600 × 900 px) a `snimky.json`
   s titulky, textem snímků a SHA-256 PPTX. Výstup nejdřív sestaví v `tmp/prezentace-snimky/`.
3. **Webová verze nahrávky** (jen poprvé nebo po nové syntéze). Nahrávku po snímcích
   sestavte podle [oddílu níže](#nahravky-po-snimcich). Následující skript je jen pro starší
   nahrávky s oznámeními snímků (kapitola 10): ověří SHA-256
   originálu podle manifestu, vystřihne oznámení snímků a uvedené věty z prvního snímku,
   zakóduje mono MP3 se zvoleným datovým tokem a přepočtenými značkami kapitol a zapíše
   `web_audio` do manifestu (adresa ve vydání, velikost, SHA-256, délka, časy snímků
   a vystřižené úseky).
   Cesty k nástrojům předává proměnná `FFPROBE` (případně `FFMPEG`):

   ```powershell
   $env:FFPROBE = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffprobe.exe"
   ```

   ```powershell
   node scripts/prezentace-web-audio.cjs --kapitola 10 --tok 96 --vynechat "Otevřete si prezentaci desáté kapitoly o korelaci a postupujte podle čísel snímků." --ukazky
   ```

   Oznámení najde podle pauz v řeči u času snímku z manifestu (ten bývá o desetiny sekundy
   posunutý). Délku každého vystřiženého úseku porovná s odhadem podle počtu slabik a tempa
   řeči snímku a při nesouladu skončí chybou. Pauzu na přechodu snímků ponechá aspoň 0,6 s.
   Volba `--vynechat` přijme jen věty, které ve scénáři následují hned za oznámením prvního
   snímku; u jiných kapitol je vyberte podle jejich úvodu. `--ukazky` vytvoří
   `tmp/prezentace-audio/kapitola_NN_prechody.mp3` se všemi místy střihu k poslechu.
4. **Stránka.** Po každé změně PPTX, DOCX nebo manifestu:

   ```powershell
   node scripts/prezentace-prehravac.cjs --kapitola 10
   ```

   Skript skončí chybou, když obrázky neodpovídají aktuálnímu PPTX, titulky v PPTX a DOCX se
   liší, chybí poznámky, časy snímků nerostou nebo přesahují délku nahrávky. Chybou je i odkaz
   na neexistující vizualizaci a druhý odkaz na tutéž; adresy vizualizací na webu převede na
   odkazy uvnitř knihy. Změněný titulek proti nahrávce a vizualizaci kapitoly, která v poznámkách
   chybí, jen ohlásí. Volba `--kontrola` nic nezapisuje a ověří, že uložená stránka
   odpovídá zdrojům.
5. **Kniha.** Novou stránku zařaďte do části „Prezentace s výkladem“ v `_quarto.yml` a doplňte
   v `check-html.cjs` seznam stránek této části. Soubory ke stažení zahrnují vzory mezi
   `resources`. Pak vykreslete celou knihu.
6. **Zveřejnění nahrávky** (jen na výslovný pokyn autora). Poprvé vytvořte vydání, potom
   soubory nahrávejte či nahrazujte:

   ```powershell
   gh release create prezentace-audio --title "Prezentace s výkladem: nahrávky" --notes "Zvukový výklad ke stránkám části Prezentace s výkladem." --latest=false --target main
   ```

   ```powershell
   gh release upload prezentace-audio presentations/kapitola_10/kapitola_10_korelace_Adam_96k.mp3 --clobber
   ```

   `--latest=false` je nutné ze stejného důvodu jako u [PDF učebnice](pdf.md): odkazy tutora
   `releases/latest/download/…` musí dál vést na vydání `tutor-v…`. Po založení ověřte, že
   `gh release view --json tagName` stále vrací štítek tutora.

   GitHub soubor podává jako `application/octet-stream` s podporou rozsahů (HTTP 206) přes
   přesměrování na podepsanou adresu, která po čase vyprší; přehrávač to zvládá
   (viz [pravidla přehrávače](../PREZENTACE_S_VYKLADEM.md#přehrávač)).

<a id="nahravky-po-snimcich"></a>

## Nahrávky po snímcích

Pravidla určuje [TEXT2SPEECH.md](../TEXT2SPEECH.md#nahravky-po-snimcich). Surové nahrávky jsou
v místní složce `audio/kapitola_NN/` (Git ji ignoruje, zálohujte ji zvlášť):

- `slide_NN.txt`: přesný text snímku pro syntézu;
- `slide_NN.mp3`: výstup služby beze změny, předchozí verze opravených snímků ve `stare/`;
- `zaznam.json`: číslo úlohy, kredity, nastavení a otisky textu a MP3 každého snímku.

Příkazy skriptu `scripts/prezentace-audio-snimky.cjs` přijmou i více kapitol oddělených čárkou.
Potřebují ffmpeg a ffprobe na `PATH`, nebo v proměnných `FFMPEG` a `FFPROBE`:

1. **Vstupy.** Ověří otisky scénáře podle manifestu a rozdělí ho na snímky:

   ```powershell
   node scripts/prezentace-audio-snimky.cjs --kapitola 1 --vstupy
   ```

2. **Syntéza** každého `slide_NN.txt` ve službě (placená, jen podle
   [pravidel](../TEXT2SPEECH.md#příprava-před-placenou-syntézou)). Výstup uložte jako
   `slide_NN.mp3` a doplňte `zaznam.json`.
3. **Kontrola.** Nic nemění. Chybou je chybějící snímek, jiné znění, nastavení nebo poškozený
   soubor. Nezvyklé tempo, dlouhé pauzy, náhlý konec, přebuzení a odlišnou hlasitost vypíše jako
   místa k poslechu. Výslovnost neověřuje:

   ```powershell
   node scripts/prezentace-audio-snimky.cjs --kapitola 1 --kontrola
   ```

4. **Sloučení.** Sjednotí hlasitost snímků stálým zesílením, pauzu mezi nimi upraví na 0,8 s,
   vloží značky kapitol, uloží mono MP3 do složky prezentace a zapíše `audio` a `web_audio`
   do manifestu. Údaje o starší nahrávce přesune do `previous_audio`:

   ```powershell
   node scripts/prezentace-audio-snimky.cjs --kapitola 1 --sloucit --tok 96
   ```

Až autor nahrávku po poslechu schválí, zapište to ručně do manifestu (`audio.listening_performed`,
`audio.listening`) a upravte `limitations`. Nové sloučení tyto údaje vrátí na neověřený stav.

Po opravě snímku změňte scénář a jeho manifest, spusťte znovu `--vstupy`, nechte syntetizovat jen
dotčený snímek a zopakujte kontrolu a sloučení. Tím se změní časy snímků: stránku kapitoly, pokud
existuje, obnovte a nahrávku ve vydání nahraďte současně.

## Kontroly

- Po renderu knihy `node quarto/_verification/check-html.cjs` (společné kontroly všech stránek;
  řešení na skrytých snímcích zobrazí událostí `prez-zobraz`).
- Přehrávač s místní webovou verzí nahrávky v obou jádrech:

  ```powershell
  node scripts/check-prehravac.cjs --kapitola 10 --prohlizece chromium,webkit
  ```

  Více kapitol oddělte čárkou; bez `--kapitola` skript zkontroluje postupně všechny stránky
  této části (tak běží v CI).

  Testovací server podává nahrávku zpomaleně a s „podepsanými“ adresami jako GitHub a ověří
  shodu se zdroji, odkazy na vizualizace, synchronizaci, ovládání, procvičování, konec nahrávky, obnovu po HTTP 403,
  shodu délky nahrávky se stránkou a varování při jiné délce, uloženou pozici a rozložení
  na počítači i mobilu. Vzácné souběhy při obnově zdroje (pozastavení těsně před obnovou,
  neprovedený posun po ní) vyvolá uměle. Snímky obrazovky ukládá do `tmp/verification/`.
  Bez místní MP3 (CI) ověří vše kromě přehrávání.
- Po zveřejnění nahrávky totéž se skutečným vydáním: přidejte `--github` (vyžaduje síť;
  obnovu po 403 tato varianta nesimuluje). Selže-li na délce nahrávky, je ve vydání jiná
  verze, než pro jakou je stránka vytvořena.
