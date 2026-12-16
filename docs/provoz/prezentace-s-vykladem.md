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
3. **Webová verze nahrávky** (jen poprvé nebo po nové syntéze). Převod z originálu do mono
   se zachováním značek kapitol, datový tok podle volby autora:

   ```powershell
   ffmpeg -i presentations/kapitola_10/kapitola_10_korelace_Adam.mp3 -map 0:a -map_metadata 0 -map_chapters 0 -c:a libmp3lame -b:a 96k -ac 1 -ar 44100 -id3v2_version 3 presentations/kapitola_10/kapitola_10_korelace_Adam_96k.mp3
   ```

   Zápis do manifestu (adresa ve vydání, velikost, SHA-256, datový tok, délka a počet značek)
   a vygenerování stránky:

   ```powershell
   node scripts/prezentace-prehravac.cjs --kapitola 10 --web-audio presentations/kapitola_10/kapitola_10_korelace_Adam_96k.mp3
   ```

   Generátor odmítne nahrávku, jejíž délka se od originálu liší o více než 0,5 s.
4. **Stránka.** Po každé změně PPTX, DOCX nebo manifestu:

   ```powershell
   node scripts/prezentace-prehravac.cjs --kapitola 10
   ```

   Skript skončí chybou, když obrázky neodpovídají aktuálnímu PPTX, titulky v PPTX a DOCX se
   liší, chybí poznámky, časy snímků nerostou nebo přesahují délku nahrávky. Změněný titulek
   proti nahrávce jen ohlásí. Volba `--kontrola` nic nezapisuje a ověří, že uložená stránka
   odpovídá zdrojům.
5. **Kniha.** Novou stránku zařaďte do části „Prezentace s výkladem“ v `_quarto.yml`, doplňte
   doprovodný sešit cvičení mezi `resources` a v `check-html.cjs` seznam stránek této části.
   Pak vykreslete celou knihu.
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

## Kontroly

- Po renderu knihy `node quarto/_verification/check-html.cjs` (společné kontroly všech stránek;
  řešení na skrytých snímcích zobrazí událostí `prez-zobraz`).
- Přehrávač s místní webovou verzí nahrávky v obou jádrech:

  ```powershell
  node scripts/check-prehravac.cjs --kapitola 10 --prohlizece chromium,webkit
  ```

  Testovací server podává nahrávku zpomaleně a s „podepsanými“ adresami jako GitHub a ověří
  shodu se zdroji, synchronizaci, ovládání, procvičování, konec nahrávky, obnovu po HTTP 403,
  uloženou pozici a rozložení na počítači i mobilu. Snímky obrazovky ukládá do `tmp/verification/`.
  Bez místní MP3 (CI) ověří vše kromě přehrávání.
- Po zveřejnění nahrávky totéž se skutečným vydáním: přidejte `--github` (vyžaduje síť;
  obnovu po 403 tato varianta nesimuluje).
