"""Snímky obrazovky JASP pro kapitolu 11: ořez, značky a zápis do SVG.

Surové snímky okna pořizuje scripts/jasp-snimek.ps1 do tmp/jasp-snimky/<zdroj>.png.
Tento skript z nich podle deklarací SNIMKY vyřízne potřebnou část, vloží ji do SVG
a přidá vektorové značky: červený rámeček, žlutou šipku s tmavým obrysem a číslo kroku.
Výsledek je assets/chapter-11/<nazev>.svg a ukládá se do Gitu.

Pokud surový snímek v tmp/ chybí, skript použije PNG vložené v existujícím SVG, takže
značky lze upravit bez nového snímku (ořez se pak měnit nesmí). Stačí standardní knihovna.

    py -I scripts/kapitola_11-snimky.py            vytvoří nebo aktualizuje všechna SVG
    py -I scripts/kapitola_11-snimky.py --jen a b  jen uvedené snímky
    py -I scripts/kapitola_11-snimky.py --check    ověří, že SVG odpovídají deklaracím

Souřadnice ořezu i značek jsou v pixelech celého surového snímku (okna JASP).
"""

import argparse
import base64
import re
import struct
import sys
import zlib
from pathlib import Path
from xml.sax.saxutils import escape

KOREN = Path(__file__).resolve().parent.parent
ZDROJ = KOREN / "tmp" / "jasp-snimky"
CIL = KOREN / "assets" / "chapter-11"

CERVENA = "#d7191c"
ZLUTA = "#ffd60a"
OBRYS = "#1f1f1f"


def R(x0, y0, x1, y1):
    """Červený rámeček kolem prvku."""
    return ("ramecek", x0, y0, x1, y1)


def S(x0, y0, x1, y1):
    """Žlutá šipka z bodu (x0, y0) hrotem do bodu (x1, y1)."""
    return ("sipka", x0, y0, x1, y1)


def C(x, y, text):
    """Číslo kroku v kroužku se středem v (x, y)."""
    return ("cislo", x, y, str(text))


def Z(x0, y0, x1, y1, barva):
    """Zakrytí plochou barvou (osobní údaje mimo učivo, např. složky v navigačním panelu)."""
    return ("zakryti", x0, y0, x1, y1, barva)


def P(x, y, text, kam=None):
    """Poznámka v rámečku s levým horním rohem v (x, y); řádky odděluje \\n.

    kam=(x, y) přidá šipku od nejbližšího okraje poznámky k danému bodu.
    """
    return ("poznamka", x, y, text, kam)


# Deklarace: název výsledného SVG, surový snímek, ořez (x0, y0, x1, y1) a značky.
SNIMKY = []

# Každé číslo kroku vysvětlí poznámka ve snímku (řádek „1  …“, další položky lze na řádku oddělit
# třemi mezerami). Nevejde-li se poznámka bez překrytí důležitých prvků, vysvětlí čísla text přímo pod
# obrázkem v kapitole: tabulka voleb či položek výstupu s očíslovanými řádky nebo číslovaný seznam kroků
# (upřesnění R91 z 2026-12-08). Takové snímky vyjmenovává tato množina; --check ostatní ověří.
VYSVETLENO_POD_OBRAZKEM = {
    "ttest1-volby", "ttest1-tabulka", "kontingence-volby", "vypocet-dialog", "parovy-volby",
    "parovy-tabulka", "znamenko-volby", "nezavisle-volby", "nezavisle-tabulka", "multinom-volby",
    "dva-podily-volby", "dva-podily-vystup", "rocnik-strategie-volby", "pearson-volby",
}


def snimek(nazev, zdroj, orez, *znacky):
    SNIMKY.append({"nazev": nazev, "zdroj": zdroj, "orez": orez, "znacky": list(znacky)})


# Oddíl Jak otevřít data: nabídka ☰ → Open → Computer → Browse (seznam složek je pod výřezem).
snimek("otevrit-nabidka", "otevrit-computer", (0, 0, 962, 238),
       R(3, 36, 60, 110), C(50, 47, 1),
       R(8, 176, 142, 213), C(104, 194, 2),
       R(166, 186, 292, 236), C(262, 211, 3),
       R(312, 167, 374, 206), C(396, 186, 4),
       P(425, 140, "1  hlavní nabídka   2  Open   3  Computer\n4  Browse: otevře okno pro výběr souboru"))

# Okno Open systému Windows; navigační panel se složkami uživatele je zakrytý.
snimek("otevrit-dialog", "otevrit-dialog", (0, 0, 1266, 723),
       Z(0, 128, 386, 630, "#191919"),
       R(401, 192, 1063, 222), C(1090, 207, 1),
       R(1039, 674, 1136, 704), C(1016, 689, 2),
       P(470, 465, "1  zvolený soubor; otevře jej\n    také dvojklik na název\n2  Otevřít: otevře soubor"))

# Datová matice 01_pilotni_studie po otevření (bez titulku okna s cestou k souboru).
snimek("data-pohled", "data-pilot", (0, 113, 1000, 480),
       R(43, 116, 449, 145), C(22, 129, 1),
       R(106, 146, 238, 177), C(192, 161, 2),
       R(449, 116, 482, 145), C(502, 130, 3),
       P(545, 170, "1  název proměnné a ikona\n    úrovně měření\n2  popisek kategorie,\n    šedě její kód\n3  přidání nového sloupce"))

# Nastavení proměnné skupina (dvojklik na záhlaví sloupce).
snimek("promenna-okno", "promenna-skupina", (0, 118, 1000, 614),
       R(118, 138, 340, 161), C(316, 149, 1),
       R(426, 138, 1000, 161), C(960, 149, 2),
       R(118, 171, 340, 195), C(285, 183, 3),
       R(426, 171, 1000, 221), C(960, 196, 4),
       R(160, 342, 1000, 407), C(600, 374, 5),
       R(102, 240, 210, 271), C(226, 255, 6),
       P(430, 418, "1  Name: krátký název pro analýzy\n2  Long name: celý název proměnné\n3  Column type: úroveň měření\n4  Description: popis proměnné\n5  kódy (Value) a jejich popisky (Label)\n6  vlastní kódy chybějících údajů"))


# Nabídka Column type: volba úrovně měření.
snimek("promenna-typ", "promenna-typ", (0, 118, 760, 300),
       R(116, 170, 342, 240),
       P(420, 168, "Scale: číselná proměnná\nOrdinal: kategorie s pořadím\nNominal: kategorie bez pořadí", kam=(344, 205)))

# Preferences → Data: seznam kódů chybějících údajů.
snimek("nastaveni-data", "pref-data", (0, 113, 962, 993),
       R(10, 555, 142, 593), C(118, 574, 1),
       R(166, 121, 292, 178), C(250, 150, 2),
       R(368, 694, 698, 860), C(672, 708, 3),
       R(376, 867, 692, 893), C(714, 880, 4),
       R(376, 898, 690, 933), C(714, 915, 5),
       P(750, 700, "1  Preferences\n2  Data\n3  kódy chybění\n4  nový kód a +\n5  platí i pro\n    otevřená data"))

# Preferences → Results: přesné p-hodnoty a pevný počet desetinných míst.
snimek("nastaveni-vysledky", "pref-results", (0, 113, 962, 820),
       R(10, 555, 142, 593), C(118, 574, 1),
       R(166, 185, 292, 242), C(262, 214, 2),
       R(364, 214, 532, 241), C(556, 227, 3),
       R(364, 271, 692, 307), C(716, 289, 4),
       R(404, 387, 622, 424), C(646, 405, 5),
       P(560, 545, "1  Preferences\n2  Results\n3  přesné p-hodnoty: vypnuto\n4  3 desetinná místa\n5  rozlišení grafů 300 PPI"))

# Zapnutí modulu Classical Tests tlačítkem + na pravém konci lišty.
snimek("moduly", "moduly", (880, 33, 1586, 680),
       R(1530, 38, 1582, 108), C(1556, 128, 1),
       R(1192, 461, 1342, 496), C(1366, 479, 2),
       R(930, 38, 1048, 108),
       P(900, 300, "Zapnutý modul se objeví\nna horní liště", kam=(988, 110)),
       P(895, 420, "1  + otevře seznam\n    modulů\n2  zaškrtnutím modul\n    zapnete"))

# Okno JASP při analýze: lišta analýz, volby, výstup a skrytá datová matice.
snimek("okno-casti", "descriptives-zaklad", (0, 33, 1586, 870),
       R(190, 38, 1500, 110), C(1530, 76, 1),
       R(28, 120, 734, 780), C(400, 470, 2),
       R(768, 120, 1558, 440), C(1180, 470, 3),
       R(2, 520, 24, 585), C(60, 552, 4),
       P(60, 795, "1 nabídky analýz   2 volby analýzy   3 výstup   4 zobrazení dat"))

# Descriptive Statistics: proměnná do Variables, skupina do Split.
snimek("descriptives-promenne", "descriptives-zaklad", (0, 113, 736, 610),
       R(40, 182, 300, 230), C(270, 194, 1),
       R(346, 194, 394, 222), C(420, 180, 2),
       R(437, 197, 705, 230), C(680, 212, 3),
       R(437, 535, 705, 566), C(680, 520, 4),
       P(48, 245, "1  seznam proměnných;\n    označte kliknutím\n2  šipka nebo přetažení\n    myší přesune do pole\n3  Variables: popisované\n    proměnné\n4  Split: výstup zvlášť\n    pro každou skupinu"))

# Descriptive Statistics → Statistics: zaškrtnuté ukazatele.
snimek("descriptives-statistiky", "descriptives-statistiky", (0, 296, 720, 815),
       R(30, 302, 706, 327), C(130, 314, 1),
       R(48, 533, 122, 557), C(144, 545, 2),
       R(48, 730, 106, 754), C(130, 742, 3),
       R(412, 505, 548, 559), C(572, 532, 4),
       R(412, 560, 548, 585), C(572, 572, 5),
       P(400, 620, "1  rozbalí oddíl Statistics\n2  medián\n3  mezikvartilové rozpětí\n4  šikmost a exces\n5  Shapirův–Wilkův test:\n    jen doplněk ke grafům"))

# Výstup Descriptive Statistics rozdělený podle skupiny.
snimek("descriptives-tabulka", "descriptives-statistiky", (780, 185, 1450, 556),
       R(792, 472, 1146, 512),
       P(1190, 440, "Shapirův–Wilkův test:\njen doplňková\ninformace", kam=(1148, 492)))

# Preferences → Interface: zvětšení písma a čísla v anglickém formátu.
snimek("nastaveni-rozhrani", "pref-interface", (0, 113, 962, 993),
       R(10, 555, 142, 593), C(118, 574, 1),
       R(166, 250, 292, 306), C(262, 278, 2),
       R(366, 896, 620, 934), C(644, 915, 3),
       P(560, 380, "Česká verze JASP zatím není;\nvolby a výstupy jsou anglicky", kam=(656, 497)),
       P(715, 715, "1  Preferences\n2  Interface\n3  Zoom: zvětšení"))

# Nabídka Descriptives na horní liště.
snimek("descriptives-nabidka", "descriptives-menu", (0, 33, 860, 250),
       R(200, 37, 305, 111), R(204, 117, 370, 141),
       P(490, 150, "Descriptives →\nDescriptive Statistics", kam=(372, 129)))

# Descriptive Statistics → Basic Plots: histogram a Q–Q graf.
snimek("descriptives-grafy-volby", "descriptives-grafy-volby", (0, 455, 720, 640),
       R(36, 500, 166, 522), C(20, 511, 1),
       R(428, 582, 516, 605), C(412, 594, 2),
       P(560, 525, "1  histogram\n2  Q–Q graf"))

# Descriptive Statistics → Customizable Plots: krabicový graf.
snimek("descriptives-boxplot-volby", "descriptives-boxplot", (0, 375, 720, 560),
       R(36, 376, 705, 398), C(20, 387, 1),
       R(38, 454, 118, 476), C(20, 465, 2),
       P(380, 425, "1  rozbalí Customizable Plots\n2  Boxplots: krabicový graf;\n    Boxplot element nechte\n    zaškrtnutý"))

# Výstup: histogramy úzkosti v obou skupinách.
snimek("descriptives-histogram", "descriptives-histogram", (770, 140, 1560, 968),
       P(1340, 250, "Counts: kolik lidí\nmá hodnotu\nv intervalu", kam=(1184, 262)))

# Výstup: krabicové grafy úzkosti podle skupiny.
snimek("descriptives-boxplot", "descriptives-boxplot", (770, 345, 1560, 775),
       P(1300, 410, "vous: nejzazší hodnota\ndo 1,5 IQR od krabice", kam=(1228, 428)),
       P(1300, 530, "krabice: 1. až 3. kvartil\nčára v ní: medián", kam=(1249, 567)))

# Výstup: normální Q–Q graf úzkosti ve skupině intervence.
snimek("descriptives-qq", "descriptives-qq", (770, 150, 1560, 700),
       P(1250, 420, "body blízko přímky:\nbez výrazné odchylky\nod normálního tvaru", kam=(1160, 380)),
       P(1250, 540, "obě osy v z-skórech:\nsvisle pozorované hodnoty,\nvodorovně normální model"))

# Tabulka četností: proměnná zlepseni a volba Tables → Frequency tables.
snimek("cetnosti-volby", "cetnosti-zlepseni", (0, 113, 736, 910),
       R(440, 268, 700, 292), C(420, 280, 1),
       R(36, 811, 705, 835), C(20, 823, 2),
       R(38, 851, 166, 874), C(20, 862, 3),
       P(55, 350, "1  Variables: zlepseni\n2  rozbalí oddíl Tables\n3  tabulka četností"))

# Výstup: tabulka četností proměnné zlepseni.
snimek("cetnosti-tabulka", "cetnosti-zlepseni", (780, 400, 1560, 600),
       R(972, 478, 1040, 590), C(1006, 440, 1),
       R(1048, 478, 1146, 590), C(1097, 440, 2),
       P(1305, 470, "1  Percent: ze všech\n    případů\n2  Valid Percent: jen\n    z platných hodnot"))

# Tlačítka u názvu analýzy v panelu voleb.
snimek("analyza-tlacitka", "cetnosti-zlepseni", (0, 113, 736, 440),
       R(560, 192, 734, 228),
       P(445, 300, "R: zápis v jazyce R\ntužka: přejmenuje analýzu\nzelená: zkopíruje analýzu\ni: nápověda k analýze\nkřížek: odstraní analýzu", kam=(647, 230)))

# Nabídka u názvu výstupu (šipka vedle nadpisu analýzy).
snimek("vystup-nabidka", "vystup-nabidka", (770, 113, 1560, 400),
       S(1100, 139, 1006, 139),
       R(998, 157, 1133, 342),
       P(1150, 170, "Copy: zkopíruje výstup\npro vložení do textu\nAdd Note: vlastní poznámka\nDuplicate: kopie analýzy\nRemove: odstraní analýzu"))

# Nabídka ☰: uložení a export výsledků; seznam naposledy použitých složek je zakrytý.
snimek("export-vysledku", "export-vysledku", (0, 113, 962, 600),
       Z(312, 236, 952, 532, "#f4f6f7"),
       R(8, 338, 142, 376), C(150, 357, 1),
       R(166, 122, 292, 178), C(262, 150, 2),
       R(314, 168, 372, 204), C(396, 186, 3),
       P(480, 140, "1  Export Results\n2  Computer\n3  Browse: zvolte složku, název\n    souboru a formát HTML nebo PDF"),
       R(8, 230, 142, 268),
       P(330, 380, "Save uloží data i analýzy\ndo souboru .jasp", kam=(144, 249)))

# Nabídka T-Tests: klasický jednovýběrový t-test.
snimek("ttest-nabidka", "ttest-menu", (0, 33, 760, 400),
       R(306, 37, 404, 111), R(314, 210, 440, 231),
       P(520, 300, "One Sample T-Test\nve skupině Classical;\nBayesian nepoužíváme", kam=(442, 222)))

# Častá chyba: výchozí testovaná hodnota 0.
snimek("ttest-vychozi", "ttest-vychozi", (0, 113, 1140, 640),
       R(40, 552, 180, 575), R(790, 250, 1128, 306),
       P(770, 520, "Test value 0: průměr se\nporovnává s nulou,\nt = 31,8 nedává smysl", kam=(182, 563)))

# One Sample T-Test: volby podle oddílu kapitoly.
snimek("ttest1-volby", "ttest1-volby", (0, 150, 736, 965),
       R(440, 233, 700, 256), C(420, 244, 1),
       R(40, 552, 180, 574), C(200, 563, 2),
       R(398, 469, 650, 520), C(675, 494, 3),
       R(398, 525, 650, 575), C(675, 550, 4),
       R(398, 580, 500, 602), C(520, 591, 5),
       R(48, 754, 190, 805), C(210, 779, 6),
       R(398, 810, 520, 832), C(540, 821, 7))

# Výstup: tabulka jednovýběrového t-testu.
snimek("ttest1-tabulka", "ttest1-tabulka", (60, 350, 1000, 570),
       R(190, 452, 325, 527), C(255, 415, 1),
       R(335, 452, 648, 527), C(495, 415, 2),
       R(652, 452, 994, 527), C(815, 415, 3))

# Výstup: Shapirův–Wilkův test a Q–Q graf reziduí.
snimek("ttest1-predpoklady", "ttest1-volby", (785, 375, 1340, 980),
       P(1080, 430, "Shapirův–Wilkův test:\njen doplněk ke grafu"),
       P(1120, 830, "body blízko přímky:\nbez výrazné odchylky"))

# Výstup: popisné statistiky a raincloud graf.
snimek("ttest1-popis", "ttest1-vystup", (60, 360, 1000, 950),
       P(660, 600, "body: jednotlivé hodnoty\nkrabice: krabicový graf\nkřivka: odhad hustoty"),
       P(700, 760, "přerušovaná čára:\ntestovaná hodnota 20", kam=(628, 798)))

# Nabídka Frequencies: kontingenční tabulka (za nabídkou je zakrytý výstup, aby nemátl).
snimek("kontingence-nabidka", "frequencies-menu", (560, 33, 1340, 490),
       Z(918, 113, 1340, 490, "#ffffff"),
       R(722, 37, 826, 111), R(728, 209, 912, 232),
       P(960, 190, "Contingency Tables\nve skupině Classical", kam=(914, 220)))

# Contingency Tables: skupina do Rows, zlepseni do Columns.
snimek("kontingence-promenne", "fisher-promenne", (0, 320, 736, 780),
       R(437, 399, 704, 484), C(415, 441, 1), R(437, 512, 704, 597), C(415, 554, 2),
       P(52, 470, "1  Rows: řádky\n    tabulky\n2  Columns:\n    sloupce tabulky"))

# Contingency Tables → Statistics a Cells: volby pro Fisherův test.
snimek("kontingence-volby", "fisher-volby-vystup", (0, 315, 736, 975),
       R(36, 357, 80, 380), C(100, 369, 1),
       R(362, 357, 515, 380), C(345, 369, 2),
       R(390, 385, 510, 408), C(530, 397, 3),
       R(398, 461, 568, 484), C(590, 472, 4),
       R(48, 760, 133, 784), C(152, 772, 5),
       R(48, 848, 104, 871), C(122, 860, 6))

# Výstup: kontingenční tabulka s očekávanými četnostmi a řádkovými procenty.
snimek("kontingence-tabulka", "fisher-volby-vystup", (780, 190, 1575, 485),
       R(1100, 295, 1152, 313), R(1100, 364, 1152, 382),
       R(1004, 314, 1070, 332), R(1004, 383, 1070, 401),
       P(1265, 270, "Expected count:\nočekávané četnosti;\ndvě jsou 4,5, pod 5"),
       P(1265, 380, "% within row:\npodíl zlepšených\nv každé skupině"))

# Výstup: poměr šancí a Fisherův exaktní test.
snimek("kontingence-pomer-sanci", "fisher-volby-vystup", (780, 510, 1575, 760),
       R(797, 596, 1260, 614), R(797, 618, 1260, 636),
       P(1285, 518, "Odds Ratio: poměr šancí\nz četností tabulky", kam=(1260, 605)),
       P(1285, 650, "Fisher's exact test:\npodmíněný odhad,\ninterval a p-hodnota", kam=(1260, 627)))

# Datová matice 02_spanek_tiz_studenti: student 9 bez druhého měření a tlačítko + pro nový sloupec.
snimek("parovy-data", "data-spanek", (0, 113, 700, 575),
       R(0, 404, 264, 437), R(266, 114, 298, 145),
       P(330, 150, "+ přidá nový sloupec", kam=(300, 130)),
       P(330, 370, "tečka: chybějící údaj;\nstudent 9 nepřišel\nna druhé měření", kam=(266, 420)))

# Create Computed Column: název, zápis v R, typ Scale.
snimek("vypocet-dialog", "vypocet-novy", (600, 375, 1000, 665),
       R(726, 435, 898, 475), C(650, 455, 1),
       R(738, 493, 788, 543), C(712, 518, 2),
       R(681, 554, 742, 581), C(650, 567, 3),
       R(724, 590, 862, 625), C(945, 607, 4))

# Vypočítaný sloupec rozdil: vzorec v R a výsledek (bublina nápovědy je zakrytá).
snimek("vypocet-rozdil", "vypocet-hotovo", (0, 113, 900, 993),
       Z(650, 535, 820, 568, "#ffffff"),
       R(116, 137, 341, 223), C(375, 210, 1),
       R(20, 284, 165, 306), C(190, 295, 2),
       R(700, 574, 890, 602), C(672, 588, 3),
       R(266, 642, 366, 990), C(392, 700, 4),
       P(430, 320, "1  název, typ Scale, zápis v R\n2  vzorec: běžný minus krátký\n3  spočítá hodnoty sloupce\n4  hotový sloupec; student 9\n    má tečku, rozdíl chybí"))

# Vypočítaný sloupec znamenko: funkce ifelse a nominální typ (snímek z okna s nižším titulkem).
snimek("vypocet-znamenko", "vypocet-znamenko-2", (0, 105, 900, 984),
       R(116, 163, 341, 186), C(374, 201, 1),
       R(20, 276, 830, 298), C(855, 287, 2),
       R(368, 634, 498, 982), C(522, 692, 3),
       P(40, 332, "ifelse(podmínka, ano, jinak):\n„běžný > krátký“, když bezny > kratky;\njinak „běžný < krátký“, když bezny < kratky;\njinak NA, tedy chybějící údaj"),
       P(40, 462, "1  typ Nominal\n2  vzorec s funkcí ifelse\n3  nový sloupec znamenko"))

# Descriptive Statistics pro bezny, kratky a rozdil: chybějící údaj a průměr rozdílů.
snimek("parovy-descriptives", "parovy-popis", (770, 113, 1560, 380),
       R(1040, 261, 1150, 280), R(1100, 281, 1150, 299), R(940, 281, 1070, 299),
       P(1190, 165, "Missing: student 9\nnemá kratky ani rozdil", kam=(1152, 270)),
       P(1190, 290, "průměr rozdílů 3,500\nproti rozdílu průměrů\n50,538 − 46,833 = 3,705", kam=(1152, 290)))

# Nabídka Frequencies: binomický test.
snimek("binomicky-nabidka", "frequencies-menu", (560, 33, 1340, 490),
       Z(918, 113, 1340, 490, "#ffffff"),
       R(722, 37, 826, 111), R(728, 163, 912, 186),
       P(960, 190, "Binomial Test\nve skupině Classical", kam=(914, 174)))

# Nabídka T-Tests: párový t-test.
snimek("parovy-nabidka", "ttest-menu-02", (0, 33, 760, 400),
       R(306, 37, 404, 111), R(314, 186, 460, 208),
       P(520, 255, "Paired Samples T-Test\nve skupině Classical", kam=(462, 197)))

# Paired Samples T-Test: volby podle oddílu kapitoly.
snimek("parovy-volby", "parovy-raincloud", (0, 118, 736, 993),
       R(437, 198, 704, 224), C(415, 211, 1),
       R(398, 437, 650, 487), C(675, 462, 2),
       R(398, 492, 650, 542), C(675, 517, 3),
       R(426, 547, 585, 570), C(610, 558, 4),
       R(398, 574, 505, 597), C(530, 586, 5),
       R(48, 662, 185, 712), C(210, 687, 6),
       R(398, 717, 585, 767), C(610, 742, 7),
       R(48, 970, 210, 992), C(235, 981, 8))

# Výstup: tabulka párového t-testu.
snimek("parovy-tabulka", "parovy-vystup", (60, 170, 1240, 330),
       R(290, 240, 445, 295), C(368, 196, 1),
       R(455, 240, 878, 295), C(667, 196, 2),
       R(882, 240, 1220, 295), C(1050, 196, 3))

# Výstup: Shapirův–Wilkův test a Q–Q graf rozdílů.
snimek("parovy-qq", "parovy-vystup", (80, 355, 700, 975),
       P(450, 400, "Shapirův–Wilkův test\nrozdílů: jen doplněk"),
       P(440, 800, "body blízko přímky:\nbez výrazné odchylky"))

# Výstup: popisné statistiky úplných dvojic a raincloud graf obou měření.
snimek("parovy-popis", "parovy-raincloud", (770, 113, 1560, 700),
       P(1365, 400, "čáry spojují\nobě hodnoty\ntéhož studenta"))

# Výstup: raincloud graf rozdílů.
snimek("parovy-rozdily", "parovy-raincloud-rozdil", (80, 525, 1000, 910),
       P(640, 600, "každý bod je rozdíl\njednoho studenta;\nkrabice a křivka\npopisují rozdíly"))

# Binomial Test: znaménkový test na sloupci znamenko.
snimek("znamenko-volby", "znamenkovy", (0, 300, 736, 790),
       R(437, 331, 704, 362), C(415, 346, 1),
       R(106, 550, 219, 573), C(242, 562, 2),
       R(408, 610, 560, 660), C(585, 635, 3),
       R(48, 725, 265, 775), C(290, 750, 4))

# Výstup: binomický test znamének a graf podílů.
snimek("znamenko-vystup", "znamenkovy-2", (780, 182, 1450, 822),
       R(795, 289, 1405, 307),
       P(1205, 470, "bod: podíl ve výběru\núsečka: 95% interval\nčárkovaně: testovaná\nhodnota 0,5"))

# Oddíl Dva nezávislé výběry (03_spanek_dve_skupiny): data v dlouhém formátu.
snimek("nezavisle-data", "data-skupiny", (0, 113, 760, 993),
       R(106, 116, 368, 145),
       R(43, 571, 368, 636),
       P(420, 150, "skupina: kam student patří\n(kód 1 nebo 2 s popiskem)\npozornost: jeho skór", kam=(340, 147)),
       P(420, 560, "zde končí skupina\nběžný spánek a začíná\nkrátký spánek", kam=(370, 603)))

# Nabídka T-Tests (snímek z 02_spanek_tiz_studenti; seznam proměnných mimo výřez).
snimek("nezavisle-nabidka", "ttest-menu-02", (200, 33, 760, 380),
       R(306, 37, 404, 111), R(312, 163, 498, 185),
       P(520, 255, "Independent Samples\nT-Test ve skupině\nClassical", kam=(500, 174)))

# Volby Independent Samples T-Test.
snimek("nezavisle-volby", "nezavisle-volby", (0, 118, 736, 993),
       R(437, 198, 704, 226), C(415, 212, 1),
       R(437, 369, 704, 399), C(415, 384, 2),
       R(48, 437, 125, 489), C(145, 463, 3),
       R(398, 437, 655, 487), C(680, 462, 4),
       R(398, 492, 655, 625), C(680, 558, 5),
       R(398, 630, 505, 653), C(530, 641, 6),
       R(48, 717, 210, 850), C(235, 783, 7),
       R(398, 772, 525, 795), C(550, 783, 8))

# Výstup: řádky Student a Welch.
snimek("nezavisle-tabulka", "nezavisle-vystup", (60, 170, 1210, 320),
       R(172, 262, 232, 303), C(202, 219, 1),
       R(240, 232, 420, 305), C(330, 219, 2),
       R(430, 232, 852, 305), C(560, 219, 3),
       R(856, 232, 1196, 305), C(900, 219, 4))

# Kontrola předpokladů: Shapirův–Wilkův test reziduí, Leveneův test a Q–Q graf reziduí.
snimek("nezavisle-predpoklady", "nezavisle-qq", (780, 120, 1480, 830),
       P(1065, 135, "Shapirův–Wilkův test\nreziduí: jen doplněk"),
       P(1225, 290, "Leveneův test:\nrozptyly skupin\nse liší; doplněk"),
       P(1000, 395, "rezidua: odchylky od\nprůměru vlastní skupiny"))

# Popisné statistiky skupin a raincloud graf.
snimek("nezavisle-popis", "nezavisle-popis", (80, 340, 900, 950),
       R(460, 447, 520, 484),
       P(420, 550, "krátký spánek: menší skupina,\nhodnoty víc rozptýlené", kam=(360, 700)))

# Automatická poznámka u p-hodnoty, když je zaškrtnutý jen Studentův test.
snimek("nezavisle-poznamka", "nezavisle-jen-student", (780, 125, 1570, 345),
       R(988, 275, 1024, 293), R(790, 316, 1342, 334),
       P(1180, 128, "Welch vypnutý: JASP\nk p-hodnotě připojí\npoznámku a"))

# Oddíl Rozdíl změn (04_trenink_pozornosti): vypočítaný sloupec zmena (bublina nápovědy zakrytá).
snimek("zmena-vypocet", "zmena-hotovo", (0, 113, 900, 993),
       Z(650, 535, 820, 568, "#ffffff"),
       R(116, 137, 341, 223), C(375, 210, 1),
       R(20, 284, 120, 306), C(145, 295, 2),
       R(360, 642, 470, 990), C(500, 700, 3),
       P(530, 760, "1  název, typ Scale, zápis v R\n2  vzorec: po minus pred\n3  kladná změna = zlepšení"))

# Výstup t-testu pro změny.
snimek("zmena-tabulka", "zmena-vystup", (60, 240, 1190, 385),
       R(220, 300, 405, 372), R(410, 300, 832, 372))

# Popisné statistiky změn ve skupinách a raincloud graf.
snimek("zmena-popis", "zmena-popis", (80, 340, 900, 950),
       R(340, 447, 400, 484),
       P(650, 640, "obě skupiny se\nv průměru zlepšily;\nprůměrné změny\nse liší o 2 body"))

# Oddíl Jeden podíl a dobrá shoda (05_ochutnavka_caje): data.
snimek("caj-data", "data-caj", (0, 113, 760, 500),
       R(106, 116, 308, 145),
       P(400, 170, "volba: pozice vybraného\nvzorku (1. až 4. zleva)\npoznal: určil(a) odlišný\nčaj (ano = 1, ne = 0)", kam=(310, 132)))

# Binomial Test: podíl lidí, kteří poznali odlišný čaj, proti 0,25.
snimek("binom-caj-volby", "binom-caj", (0, 118, 736, 660),
       R(437, 198, 704, 226), C(415, 212, 1),
       R(104, 412, 221, 440), C(245, 426, 2),
       R(408, 476, 560, 526), C(585, 501, 3),
       R(48, 590, 265, 640), C(290, 615, 4),
       P(50, 240, "1  Variables: poznal\n2  testovaná hodnota\n    0.25 s tečkou\n3  interval spolehlivosti\n4  graf podílu\n    s intervalem"))

snimek("binom-caj-vystup", "binom-caj", (780, 240, 1460, 890),
       R(795, 333, 1350, 352),
       P(1200, 560, "řádek ne testuje\npodíl neúspěchů\nproti 0,25; pro naši\notázku jej nečteme", kam=(1356, 362)))

# Multinomial Test: test dobré shody pro zvolenou pozici.
snimek("multinom-volby", "multinom-caj", (0, 180, 736, 740),
       R(437, 264, 704, 294), C(415, 279, 1),
       R(48, 494, 290, 516), C(310, 505, 2),
       R(48, 582, 300, 632), C(320, 607, 3),
       R(424, 582, 520, 632), C(545, 607, 4),
       R(424, 668, 640, 718), C(660, 693, 5))

snimek("multinom-vystup", "multinom-caj", (780, 120, 1570, 960),
       R(797, 243, 1122, 262),
       P(1290, 330, "Observed: podíl ve výběru\nExpected: podíl podle\nnulové hypotézy"))

# Vlastní očekávané podíly: tabulka vah kategorií.
snimek("multinom-vlastni", "multinom-vlastni", (0, 470, 736, 720),
       R(48, 521, 300, 543),
       R(206, 550, 377, 712),
       P(400, 575, "váhy kategorií; JASP je\npřepočte na podíly:\n1, 1, 1, 1 = po 0,25", kam=(379, 630)))

# Oddíl Dva podíly a kontingenční tabulky (06_dotaznik_studentu): data.
snimek("dotaznik-data", "data-dotaznik", (0, 113, 1000, 545),
       R(122, 116, 640, 145),
       R(440, 178, 640, 209), R(440, 405, 640, 436),
       P(700, 150, "kategorie s popisky;\nšedé číslo je kód", kam=(642, 130)),
       P(700, 330, "tečka: student na otázku\no strategii neodpověděl", kam=(642, 420)))

# Nabídka Classical Tests (modul): Two Proportions.
snimek("dva-podily-nabidka", "classical-menu", (650, 33, 1400, 720),
       R(927, 37, 1049, 111), R(934, 317, 1045, 338),
       P(1130, 300, "Two Proportions:\ndva nezávislé podíly", kam=(1047, 327)))

# Volby Two Proportions.
snimek("dva-podily-volby", "dva-podily", (0, 118, 736, 920),
       R(437, 197, 704, 227), C(415, 212, 1),
       R(437, 255, 704, 285), C(415, 270, 2),
       R(437, 313, 704, 342), C(415, 328, 3),
       R(48, 425, 192, 447), C(215, 436, 4),
       R(48, 541, 118, 563), C(140, 552, 5),
       R(414, 541, 640, 617), C(660, 579, 6),
       R(48, 738, 148, 760), C(170, 749, 7),
       R(48, 798, 300, 848), C(320, 823, 8),
       P(45, 268, "stres (2): úspěch = kód 1;\nhvězdička: JASP převedl\nproměnnou na číselnou"))

# Výstup Two Proportions.
snimek("dva-podily-vystup", "dva-podily", (780, 190, 1470, 710),
       R(795, 280, 1212, 318), C(1232, 299, 1),
       R(795, 456, 1107, 477), C(1127, 466, 2),
       R(795, 622, 1178, 642), C(1198, 632, 3),
       R(795, 643, 1178, 682), C(1198, 662, 4),
       P(1250, 400, "Group 1 = žena,\nGroup 2 = muž:\nrozdíl a poměry\nženy vůči mužům"))

# Contingency Tables pohlavi × stres: test a phi.
snimek("pohlavi-stres-tabulka", "pohlavi-stres-statistics", (780, 190, 1300, 650),
       R(795, 455, 1107, 474), R(795, 597, 980, 635),
       P(1125, 420, "stejné χ² jako\nv Two Proportions", kam=(1109, 464)),
       P(1000, 560, "φ = V = 0,105", kam=(982, 606)))

# Contingency Tables rocnik × strategie: proměnné.
snimek("rocnik-strategie-promenne", "rocnik-strategie-promenne", (0, 300, 736, 720),
       R(437, 331, 704, 417), C(415, 400, 1),
       R(437, 444, 704, 530), C(415, 487, 2),
       P(45, 420, "hvězdička u rocnik:\npořadovou proměnnou\nJASP v tabulce použije\njako nominální", kam=(455, 347)),
       P(45, 545, "1  Rows: řádky\n    tabulky\n2  Columns:\n    sloupce tabulky"))

# Volby Statistics a Cells pro tabulku 3 × 3.
snimek("rocnik-strategie-volby", "rocnik-strategie-volby", (0, 310, 736, 975),
       R(40, 358, 82, 380), C(105, 369, 1),
       R(48, 604, 192, 626), C(215, 615, 2),
       R(48, 762, 135, 784), C(155, 773, 3),
       R(266, 790, 490, 812), C(510, 801, 4),
       R(48, 849, 105, 871), C(125, 860, 5))

# Výstup: tabulka 3 × 3 s očekávanými četnostmi, řádkovými procenty a rezidui.
snimek("rocnik-strategie-tabulka", "rocnik-strategie-volby", (780, 190, 1530, 700),
       R(870, 333, 1520, 352), R(870, 509, 1520, 528),
       P(1160, 625, "|reziduum| > 2: četnost buňky\nse výrazně liší od očekávané", kam=(1180, 530)))

# Výstup: test chí-kvadrát a míry souvislosti pro tabulku 3 × 3.
snimek("rocnik-strategie-testy", "rocnik-strategie-volby", (780, 660, 1320, 968),
       R(795, 740, 1107, 758), R(795, 896, 980, 915),
       P(1118, 690, "N = 180: 20 studentů\nbez odpovědi\nanalýza vyřadila", kam=(1109, 749)),
       P(1000, 860, "φ jen pro tabulku\n2 × 2; zde čteme V", kam=(982, 905)))

# Sloupcový graf řádkových podílů (06): Descriptive Statistics s rocnik ve Variables.
snimek("sloupcovy-promenne", "sloupcovy-promenne", (24, 250, 720, 900),
       R(437, 325, 704, 352), C(415, 338, 1),
       R(36, 829, 190, 852), C(212, 840, 2),
       P(50, 450, "1  Variables: rocnik,\n    skupiny na ose x\n2  Customizable Plots:\n    oddíl s grafem"))

# Customizable Plots → Frequency plots: strategie v Separate frequencies, podmíněné podíly.
snimek("sloupcovy-volby", "sloupcovy-volby", (24, 400, 720, 770),
       R(38, 408, 162, 430), C(182, 419, 1),
       R(462, 453, 704, 484), C(440, 468, 2),
       R(484, 627, 652, 650), C(672, 638, 3),
       P(470, 665, "1  sloupcový graf\n2  barvy: strategie\n3  podíly v ročníku"))

# Nabídka grafu: Edit Image.
snimek("sloupcovy-nabidka", "sloupcovy-nabidka", (770, 395, 1400, 660),
       R(797, 443, 866, 466), R(864, 540, 1082, 562),
       P(1120, 462, "šipka ▼ u názvu grafu\notevře nabídku;\nEdit Image upraví\npopisky os", kam=(1084, 551)))

# Okno Edit Image: popisek vodorovné osy na kartě x-axis.
snimek("sloupcovy-upravit", "sloupcovy-upravit", (22, 48, 880, 330),
       R(40, 96, 316, 146), C(335, 121, 1),
       R(95, 55, 153, 88), C(172, 100, 2),
       P(60, 220, "1  Show title, Title: popisek osy x\n2  karta y-axis: popisek osy y\nOK vpravo dole okno zavře\na úpravu uloží"))

# Výsledný sloupcový graf podílů strategií v ročnících.
snimek("sloupcovy-graf", "sloupcovy-graf", (60, 135, 1290, 795),
       P(975, 420, "výška sloupce: podíl\nstrategie v ročníku;\nsloupce ročníku\ndávají dohromady 1"))

# Kontrola chybění: vypočítaný sloupec chybi_strategie.
snimek("chybi-strategie-vypocet", "chybi-hotovo", (0, 113, 900, 993),
       R(116, 137, 341, 223), C(375, 210, 1),
       R(20, 284, 450, 306), C(475, 295, 2),
       R(640, 642, 800, 990), C(830, 700, 3),
       P(490, 360, "is.na(strategie) platí, když údaj chybí;\nifelse pak dá „chybí“, jinak „vyplněno“"),
       P(40, 345, "1  název, typ Nominal, zápis v R\n2  vzorec s funkcemi is.na a ifelse\n3  nový sloupec chybi_strategie"))

# Kontrola chybění: tři proměnné v Rows, chybi_strategie v Columns, řádková procenta.
snimek("chybi-strategie-promenne", "chybi-tabulky", (0, 225, 736, 935),
       R(437, 247, 704, 332), C(415, 290, 1),
       R(437, 360, 704, 445), C(415, 403, 2),
       R(48, 849, 105, 871), C(125, 860, 3),
       P(45, 300, "1  Rows: porovnávané\n    proměnné; každá dá\n    vlastní tabulku\n2  Columns: proměnná\n    chybění\n3  řádková procenta"))

# Kontrola chybění: tabulka pohlaví × chybění.
snimek("chybi-strategie-vystup", "chybi-tabulky", (780, 190, 1430, 570),
       R(965, 280, 1040, 420), R(795, 522, 1107, 542),
       P(1110, 428, "strategii nevyplnilo\n9 % žen a 11 % mužů", kam=(1042, 405)))

# Oddíl McNemarův test (07_nazor_na_statistiku): data.
snimek("nazor-data", "data-nazor", (0, 113, 760, 797),
       R(43, 373, 270, 404), R(43, 762, 270, 793),
       P(330, 140, "pred, po: odpověď na otázku\npřed kurzem a po něm", kam=(272, 130)),
       P(330, 380, "tečka ve sloupci po:\nstudent nevyplnil\ndruhý dotazník", kam=(272, 388)))

# Výchozí výstup Contingency Tables pro pred × po: test nezávislosti.
snimek("nazor-omyl", "nazor-chi-omyl", (780, 240, 1320, 580),
       R(925, 333, 958, 352), R(880, 352, 915, 371), R(795, 527, 1107, 547),
       P(1060, 300, "nesouhlasné\ndvojice: 3 a 11", kam=(960, 343)),
       P(1125, 470, "test nezávislosti,\nnikoli McNemarův\ntest", kam=(1109, 537)))

# Volby tabulky závislých podílů: bez testu, procenta z celku.
snimek("nazor-volby", "nazor-tabulka", (0, 320, 736, 935),
       R(40, 358, 82, 380), C(105, 369, 1),
       R(48, 904, 105, 926), C(125, 915, 2),
       P(515, 845, "1  χ²: vypnout\n2  Total: procenta\n    z celku"))

# Výstup: tabulka závislých podílů s procenty z celku.
snimek("nazor-tabulka", "nazor-tabulka", (780, 240, 1190, 480),
       R(1010, 333, 1090, 370), R(930, 383, 1010, 420))

# Vypočítaný sloupec zmena_nazoru.
snimek("zmena-nazoru", "zmena-nazoru", (0, 113, 1000, 993),
       R(116, 137, 341, 223), C(375, 210, 1),
       R(20, 284, 900, 306), C(925, 295, 2),
       R(270, 642, 428, 990), C(458, 700, 3),
       P(520, 750, "po.scale, pred.scale: kódy 0 a 1 jako čísla;\n„z ne na ano“, když po > pred;\n„z ano na ne“, když po < pred;\njinak NA (beze změny nebo chybí)"),
       P(40, 360, "1  název, typ Nominal, zápis v R\n2  vzorec: směr změny názoru\n3  nový sloupec zmena_nazoru"))

# Binomial Test na sloupci zmena_nazoru: volby a výstup.
snimek("mcnemar-volby", "mcnemar-binom", (0, 180, 736, 720),
       R(437, 264, 704, 292), C(415, 278, 1),
       R(104, 483, 221, 505), C(245, 494, 2),
       R(48, 541, 150, 565), C(170, 553, 3),
       R(408, 541, 560, 591), C(585, 566, 4),
       P(48, 330, "1  proměnná zmena_nazoru\n2  testovaná hodnota 0.5\n3  oboustranný test\n4  interval spolehlivosti"))

snimek("mcnemar-vystup", "mcnemar-binom", (780, 190, 1440, 345),
       R(1000, 281, 1120, 320), R(1222, 281, 1257, 320))

# Oddíl Korelace (08_uzkost_a_vykon): nabídka Regression.
snimek("korelace-nabidka", "korelace-menu", (505, 33, 1100, 400),
       R(621, 37, 719, 111), R(627, 164, 795, 185),
       P(830, 160, "Correlation ve skupině\nClassical", kam=(797, 174)))

# Volby Pearsonova koeficientu.
snimek("pearson-volby", "pearson-volby", (0, 118, 736, 993),
       R(437, 186, 704, 272), C(415, 229, 1),
       R(48, 426, 145, 448), C(168, 437, 2),
       R(336, 426, 460, 448), C(480, 437, 3),
       R(336, 454, 478, 476), C(498, 465, 4),
       R(336, 509, 490, 557), C(510, 533, 5),
       R(336, 647, 440, 669), C(460, 658, 6),
       R(48, 734, 142, 756), C(165, 745, 7),
       R(336, 734, 442, 756), C(465, 745, 8))

# Výstup Pearsonova koeficientu s bodovým grafem.
snimek("pearson-vystup", "pearson-volby", (780, 240, 1460, 890),
       R(795, 309, 1452, 330),
       P(1245, 560, "přímka ukazuje\nlineární trend\nbodů", kam=(1190, 660)))

# Volby pořadových koeficientů s bootstrapovým intervalem.
snimek("poradove-volby", "poradove-volby", (0, 240, 736, 975),
       R(437, 264, 704, 350), C(415, 307, 1),
       R(48, 532, 170, 582), C(190, 557, 2),
       R(336, 588, 560, 668), C(580, 628, 3),
       R(336, 813, 442, 835), C(465, 824, 4),
       P(48, 330, "1  proměnné stres a spanek\n2  Spearman a Kendall\n3  bootstrapový interval\n4  bodový graf"))

# Výstup pořadových koeficientů a bodový graf.
snimek("poradove-vystup", "poradove-vystup", (70, 190, 960, 870),
       R(280, 276, 612, 293), R(620, 276, 952, 293), R(80, 296, 452, 313),
       P(420, 420, "30 studentů, ale 26 bodů:\nshodné dvojice hodnot\nsplývají v jeden bod", kam=(328, 543)))

# Bodový graf s jitterem (08): Descriptives → Plot Builder (týž surový snímek nabídky jako výše).
snimek("plot-builder-nabidka", "descriptives-menu", (0, 33, 860, 250),
       R(200, 37, 305, 111), R(204, 210, 370, 233),
       P(490, 175, "Descriptives →\nPlot Builder", kam=(372, 221)))

# Plot Builder: proměnné na osách.
snimek("plot-builder-promenne", "plot-builder-promenne", (24, 110, 720, 615),
       R(437, 247, 699, 275), C(415, 261, 1),
       R(437, 304, 699, 333), C(415, 318, 2),
       P(55, 330, "1  X-Axis Variable:\n    vodorovná osa x\n2  Y-Axis Variable:\n    svislá osa y"))

# Individual data points: body, jitter a průhlednost.
snimek("plot-builder-body", "plot-builder-body", (24, 585, 720, 770),
       R(42, 662, 195, 683), C(215, 672, 1),
       R(230, 689, 350, 739), C(367, 714, 2),
       R(380, 689, 514, 711), C(530, 700, 3),
       P(262, 613, "1  body pozorování   2  jitter   3  průhlednost"))

# Curve fit and reference lines: přímka s pásem.
snimek("plot-builder-primka", "plot-builder-primka", (24, 520, 720, 680),
       R(42, 594, 145, 615), C(165, 605, 1),
       R(62, 622, 202, 644), C(46, 633, 2),
       R(380, 622, 428, 644), C(445, 633, 3),
       P(480, 560, "1  přidá křivku\n2  Linear: přímka\n3  SE: pás kolem\n    přímky"))

# X-Axis: popisek a rozsah osy.
snimek("plot-builder-osy", "plot-builder-osy", (24, 575, 720, 757),
       R(40, 616, 400, 637), C(420, 626, 1),
       R(48, 676, 132, 724), C(152, 700, 2),
       P(515, 676, "1  popisek osy x\n2  rozsah osy\n    (nepovinné)"))

# Výsledný bodový graf s jitterem, průhledností a přímkou s pásem.
snimek("plot-builder-graf", "plot-builder-promenne", (780, 215, 1420, 720),
       P(955, 525, "pás: nejistota\npolohy přímky,\nne rozptyl bodů", kam=(1060, 452)))

# Korelační matice čtyř proměnných: volby.
snimek("matice-volby", "matice-volby", (0, 118, 736, 700),
       R(437, 186, 704, 272), C(415, 229, 1),
       R(336, 426, 460, 448), C(480, 437, 2),
       R(336, 647, 440, 669), C(460, 658, 3),
       P(45, 240, "spanek: hvězdička,\npořadová proměnná\npoužitá jako číselná", kam=(452, 262)),
       P(40, 530, "1  Variables: čtyři proměnné\n2  Display pairwise: vypnout\n3  Sample size: počet\n    studentů u koeficientu"))

# Korelační matice: počty dvojic při vyřazení po dvojicích.
snimek("matice-vystup", "matice-volby", (780, 190, 1300, 610),
       R(990, 321, 1040, 340), R(990, 390, 1200, 409),
       P(800, 535, "po dvojicích: každý koeficient ze všech\nstudentů s údaji v obou proměnných"))

# Volba omezení na úplné případy a změněná matice.
snimek("listwise-volba", "matice-listwise", (0, 850, 736, 975),
       R(48, 943, 215, 967), C(240, 955, 1),
       P(290, 885, "1  jen studenti s údaji ve\n    všech proměnných analýzy"))

snimek("listwise-vystup", "matice-listwise", (780, 190, 1300, 525),
       R(990, 321, 1040, 360))

# Kontrola chybění u korelací: úzkost a výkon podle chybění stresu.
snimek("chybi-stres-popis", "chybi-stres-popis", (780, 190, 1400, 410),
       R(925, 314, 1057, 333), R(1070, 314, 1210, 333),
       P(1232, 250, "úzkost podobná,\nvýkon vyšší\nu chybějících", kam=(1212, 324)))

# --- PNG bez externích knihoven ----------------------------------------------

def _paeth(a, b, c):
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    return b if pb <= pc else c


def nacti_png(data):
    """Vrátí (šířka, výška, kanály, řádky jako bytearray) pro 8bitové RGB/RGBA PNG bez prokládání."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "není PNG"
    pos, idat, ihdr = 8, [], None
    while pos < len(data):
        delka, typ = struct.unpack(">I4s", data[pos:pos + 8])
        obsah = data[pos + 8:pos + 8 + delka]
        if typ == b"IHDR":
            ihdr = struct.unpack(">IIBBBBB", obsah)
        elif typ == b"IDAT":
            idat.append(obsah)
        pos += 12 + delka
    w, h, hloubka, barvy, _, _, prokladani = ihdr
    assert hloubka == 8 and barvy in (2, 6) and prokladani == 0, f"nepodporované PNG {ihdr}"
    k = 3 if barvy == 2 else 4
    surove = zlib.decompress(b"".join(idat))
    radek = w * k
    radky, predchozi, i = [], bytearray(radek), 0
    for _ in range(h):
        filtr = surove[i]
        r = bytearray(surove[i + 1:i + 1 + radek])
        i += 1 + radek
        if filtr == 1:
            for x in range(k, radek):
                r[x] = (r[x] + r[x - k]) & 255
        elif filtr == 2:
            r = bytearray((a + b) & 255 for a, b in zip(r, predchozi))
        elif filtr == 3:
            for x in range(radek):
                vlevo = r[x - k] if x >= k else 0
                r[x] = (r[x] + ((vlevo + predchozi[x]) >> 1)) & 255
        elif filtr == 4:
            for x in range(radek):
                vlevo = r[x - k] if x >= k else 0
                vlevo_nahore = predchozi[x - k] if x >= k else 0
                r[x] = (r[x] + _paeth(vlevo, predchozi[x], vlevo_nahore)) & 255
        radky.append(r)
        predchozi = r
    return w, h, k, radky


def zapis_png(w, h, k, radky):
    """Zapíše RGB/RGBA PNG; každý řádek filtrem Up (dobře se hodí na plochy rozhraní)."""
    def kus(typ, obsah):
        return struct.pack(">I", len(obsah)) + typ + obsah + struct.pack(">I", zlib.crc32(typ + obsah))
    surove, predchozi = bytearray(), bytearray(w * k)
    for r in radky:
        surove.append(2)
        surove += bytes((a - b) & 255 for a, b in zip(r, predchozi))
        predchozi = r
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2 if k == 3 else 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + kus(b"IHDR", ihdr) + kus(b"IDAT", zlib.compress(bytes(surove), 9)) + kus(b"IEND", b"")


def orizni(png, orez):
    w, h, k, radky = nacti_png(png)
    x0, y0, x1, y1 = orez
    assert 0 <= x0 < x1 <= w and 0 <= y0 < y1 <= h, f"ořez {orez} mimo snímek {w} x {h}"
    # Průhlednost okna nepotřebujeme: RGBA převedeme na RGB.
    vyrez = []
    for r in radky[y0:y1]:
        cast = r[x0 * k:x1 * k]
        if k == 4:
            cast = bytearray(b for i, b in enumerate(cast) if i % 4 != 3)
        vyrez.append(cast)
    return zapis_png(x1 - x0, y1 - y0, 3, vyrez)


# --- SVG ----------------------------------------------------------------------

def _f(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def _sipka(x0, y0, x1, y1, tl):
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    px, py = -uy, ux
    sirka, hrot, kridlo = tl * 2.6, tl * 8, tl * 5.2
    bx, by = x1 - ux * hrot, y1 - uy * hrot
    body = [(x0 + px * sirka, y0 + py * sirka), (bx + px * sirka, by + py * sirka),
            (bx + px * kridlo, by + py * kridlo), (x1, y1),
            (bx - px * kridlo, by - py * kridlo), (bx - px * sirka, by - py * sirka),
            (x0 - px * sirka, y0 - py * sirka)]
    return ('<polygon points="' + " ".join(f"{_f(a)},{_f(b)}" for a, b in body)
            + f'" fill="{ZLUTA}" stroke="{OBRYS}" stroke-width="{_f(tl * 0.7)}" stroke-linejoin="round"/>')


def _sirka_textu(text, fs):
    """Přibližná šířka textu v bezpatkovém písmu (pro velikost rámečku poznámky)."""
    uzke, siroke = set("iljtfrI.,;:'|!()[] "), set("mwMWŽ")
    return sum(0.3 if c in uzke else 0.85 if c in siroke else 0.56 for c in text) * fs


def znacky_svg(znacky, dx, dy, w, h):
    tl = max(3.0, round(min(w, h) / 220, 1))   # tloušťka čáry podle velikosti výřezu
    fs = max(18.0, round(w / 46, 1))           # písmo poznámek: po zmenšení výřezu na šířku textu asi 16 px
    casti = []
    # Zakrytí se kreslí jako první, aby značky zůstaly nad ním.
    for z in [z for z in znacky if z[0] == "zakryti"]:
        x0, y0, x1, y1 = z[1] - dx, z[2] - dy, z[3] - dx, z[4] - dy
        casti.append(f'<rect x="{_f(x0)}" y="{_f(y0)}" width="{_f(x1 - x0)}" height="{_f(y1 - y0)}" fill="{z[5]}"/>')
    for z in znacky:
        if z[0] == "zakryti":
            continue
        if z[0] == "poznamka":
            x, y, text, kam = z[1] - dx, z[2] - dy, z[3], z[4]
            radky = text.split("\n")
            okraj, rozestup = fs * 0.45, fs * 1.25
            sw = max(_sirka_textu(r, fs) for r in radky) + 2 * okraj
            sh = len(radky) * rozestup + 2 * okraj - (rozestup - fs)
            assert 0 <= x and x + sw <= w + 2 and 0 <= y and y + sh <= h + 2, f"poznámka mimo výřez: {z[3]!r}"
            if kam:
                kx, ky = kam[0] - dx, kam[1] - dy
                sx = min(max(kx, x), x + sw)
                sy = min(max(ky, y), y + sh)
                if x < kx < x + sw:   # cíl pod nebo nad rámečkem: šipka ze středu hrany
                    sx = kx
                casti.append(_sipka(sx, sy, kx, ky, tl))
            casti.append(f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(sw)}" height="{_f(sh)}" rx="{_f(tl * 1.5)}" '
                         f'fill="#fff6bf" stroke="{OBRYS}" stroke-width="{_f(tl * 0.6)}"/>')
            for i, r in enumerate(radky):
                ty = y + okraj + fs * 0.8 + i * rozestup
                casti.append(f'<text xml:space="preserve" x="{_f(x + okraj)}" y="{_f(ty)}" font-family="Arial, Helvetica, sans-serif" '
                             f'font-size="{_f(fs)}" fill="{OBRYS}">{escape(r)}</text>')
            continue
        if z[0] == "sipka":
            x0, y0, x1, y1 = z[1] - dx, z[2] - dy, z[3] - dx, z[4] - dy
            for x, y in ((x0, y0), (x1, y1)):
                assert 0 <= x <= w and 0 <= y <= h, f"šipka mimo výřez: {z}"
            casti.append(_sipka(x0, y0, x1, y1, tl))
            continue
        if z[0] == "ramecek":
            x0, y0, x1, y1 = z[1] - dx, z[2] - dy, z[3] - dx, z[4] - dy
            assert -2 <= x0 < x1 <= w + 2 and -2 <= y0 < y1 <= h + 2, f"rámeček mimo výřez: {z}"
            casti.append(f'<rect x="{_f(x0)}" y="{_f(y0)}" width="{_f(x1 - x0)}" height="{_f(y1 - y0)}" '
                         f'rx="{_f(tl * 1.5)}" fill="none" stroke="{CERVENA}" stroke-width="{_f(tl)}"/>')
        elif z[0] == "cislo":
            x, y = z[1] - dx, z[2] - dy
            assert 0 <= x <= w and 0 <= y <= h, f"číslo mimo výřez: {z}"
            r = tl * 4.8
            casti.append(f'<circle cx="{_f(x)}" cy="{_f(y)}" r="{_f(r)}" fill="{CERVENA}" stroke="#ffffff" '
                         f'stroke-width="{_f(tl * 0.7)}"/>'
                         f'<text x="{_f(x)}" y="{_f(y + r * 0.36)}" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
                         f'font-weight="700" font-size="{_f(r * 1.05)}" fill="#ffffff">{z[3]}</text>')
        else:
            raise ValueError(z)
    return casti


def sestav_svg(png_vyrez, s):
    w, h = struct.unpack(">II", png_vyrez[16:24])
    dx, dy = s["orez"][0], s["orez"][1]
    obr = base64.b64encode(png_vyrez).decode("ascii")
    radky = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
             f'<!-- jasp-snimek: {s["nazev"]}; zdroj {s["zdroj"]}; orez {",".join(map(str, s["orez"]))} -->',
             f'<image width="{w}" height="{h}" href="data:image/png;base64,{obr}"/>',
             *znacky_svg(s["znacky"], dx, dy, w, h), "</svg>", ""]
    return "\n".join(radky).encode("utf-8")


def vlozene_png(svg):
    m = re.search(rb'href="data:image/png;base64,([^"]+)"', svg)
    return base64.b64decode(m.group(1)) if m else None


def vyrez_pro(s):
    surovy = ZDROJ / f"{s['zdroj']}.png"
    if surovy.exists():
        return orizni(surovy.read_bytes(), s["orez"])
    cil = CIL / f"{s['nazev']}.svg"
    assert cil.exists(), f"{s['nazev']}: chybí surový snímek {surovy} i dřívější SVG"
    png = vlozene_png(cil.read_bytes())
    x0, y0, x1, y1 = s["orez"]
    assert struct.unpack(">II", png[16:24]) == (x1 - x0, y1 - y0), f"{s['nazev']}: ořez se změnil, chybí surový snímek"
    return png


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--jen", nargs="*")
    a = p.parse_args()
    nazvy = [s["nazev"] for s in SNIMKY]
    assert len(nazvy) == len(set(nazvy)), "duplicitní název snímku"
    vybrane = [s for s in SNIMKY if not a.jen or s["nazev"] in a.jen]
    if a.check:
        for s in vybrane:
            cil = CIL / f"{s['nazev']}.svg"
            assert cil.exists(), f"chybí {cil.name}"
            ulozene = cil.read_bytes()
            assert sestav_svg(vlozene_png(ulozene), s) == ulozene, f"{cil.name} neodpovídá deklaraci"
            cisla = {z[3] for z in s["znacky"] if z[0] == "cislo"}
            poznamky = "\n".join(z[3] for z in s["znacky"] if z[0] == "poznamka")
            chybi = cisla - set(re.findall(r"(?:^|\n| {3})(\d+) ", poznamky))
            assert not chybi or s["nazev"] in VYSVETLENO_POD_OBRAZKEM, \
                f"{s['nazev']}: čísla {sorted(chybi)} nevysvětluje poznámka ve snímku ani text pod obrázkem"
        navic = sorted({f.stem for f in CIL.glob("*.svg")} - set(nazvy))
        assert not navic, f"SVG bez deklarace: {navic}"
        print(f"Snímky kapitoly 11: {len(vybrane)} SVG odpovídá deklaracím.")
        return
    CIL.mkdir(parents=True, exist_ok=True)
    for s in vybrane:
        cil = CIL / f"{s['nazev']}.svg"
        svg = sestav_svg(vyrez_pro(s), s)
        if not cil.exists() or cil.read_bytes() != svg:
            cil.write_bytes(svg)
            print(f"{cil.name}: zapsáno ({len(svg) // 1024} kB)")


if __name__ == "__main__":
    main()
