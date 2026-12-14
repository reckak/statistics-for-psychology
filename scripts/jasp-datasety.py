"""Datasety JASP ke kapitole 11: sestavení, verze s řešením a kontrola.

Vstupní čísla se čtou z vydaných sešitů data/kapitola_07.xlsx až _10.xlsx, aby
neměla druhou kopii. Stačí standardní knihovna Pythonu; verze s řešením navíc
vyžaduje nainstalovaný JASP. Rozsah a důvody: docs/rozhodnuti/kapitola-11.md.

    py -I scripts/jasp-datasety.py             sestaví data/kapitola_11/jasp/*.jasp, spss/*.sav a csv/*.csv
    py -I scripts/jasp-datasety.py --formaty   sestaví jen kopie dat ve formátech SPSS a CSV
    py -I scripts/jasp-datasety.py --check     zkontroluje vydané soubory
    py -I scripts/jasp-datasety.py --reseni    nechá JASP spočítat chybějící data/kapitola_11/jasp/reseni/
    py -I scripts/jasp-datasety.py --reseni --prepsat   přepíše i existující řešení (zahodí ruční úpravy)
    py -I scripts/jasp-datasety.py --ocistit   odstraní místní cestu z řešení uložených v JASP
    py -I scripts/jasp-datasety.py --csv SLOŽKA  vypíše data, vzorce a výsledky z .jasp do CSV (pro R)

Kopie dat bez řešení ve formátech SPSS (.sav) a CSV nesou tytéž kódy jako soubory
.jasp; SPSS navíc popisky proměnných a kategorií a úroveň měření. Zápis .sav
vyžaduje balíček pyreadstat (s pandas), ostatní kroky jen standardní knihovnu.

Datové soubory mají podobu archivu 5 (JASP 0.95.4), novější JASP ji při otevření
převede. Sestavení je opakovatelné: pevná semínka, časová razítka i pořadí řádků.
Verze s řešením autor dále upravuje v JASP (další analýzy, titulky, výstupy .html);
kontrola proto vyžaduje jen analýzy z generátoru, ne jejich titulky ani úplný seznam.
"""

import argparse
import csv
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import time
import zipfile
from pathlib import Path
from xml.etree import ElementTree

KOREN = Path(__file__).resolve().parent.parent
DATA_11 = KOREN / "data" / "kapitola_11"
CIL = DATA_11 / "jasp"
CIL_RESENI = CIL / "reseni"
CIL_SPSS = DATA_11 / "spss"
CIL_CSV = DATA_11 / "csv"
TMP = KOREN / "tmp" / "jasp"
VERZE = {"jaspArchiveVersion": "5", "jaspVersion": "0.95.4"}
SEED = 20261204
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
NSR = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


# --- vstupy ze sešitů -------------------------------------------------------

def list_sesitu(kapitola, nazev):
    """Vrátí slovník {adresa buňky: hodnota} jednoho listu sešitu."""
    with zipfile.ZipFile(KOREN / "data" / f"kapitola_{kapitola:02d}.xlsx") as z:
        sdilene = []
        if "xl/sharedStrings.xml" in z.namelist():
            koren = ElementTree.fromstring(z.read("xl/sharedStrings.xml"))
            sdilene = ["".join(t.text or "" for t in si.iter(NS + "t")) for si in koren]
        vazby = {r.get("Id"): r.get("Target")
                 for r in ElementTree.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sesit = ElementTree.fromstring(z.read("xl/workbook.xml"))
        cesta = next(vazby[s.get(NSR + "id")] for s in sesit.find(NS + "sheets")
                     if s.get("name") == nazev).lstrip("/")
        obsah = ElementTree.fromstring(z.read(cesta if cesta.startswith("xl/") else "xl/" + cesta))
    bunky = {}
    for c in obsah.iter(NS + "c"):
        v = c.find(NS + "v")
        if c.get("t") == "inlineStr":
            bunky[c.get("r")] = "".join(t.text or "" for t in c.iter(NS + "t"))
        elif v is not None:
            bunky[c.get("r")] = sdilene[int(v.text)] if c.get("t") == "s" else float(v.text)
    return bunky


def sloupec(bunky, pismeno, od, do):
    return [bunky.get(f"{pismeno}{i}") for i in range(od, do + 1)]


# --- opakovatelná náhoda ----------------------------------------------------

class Nahoda:
    """Lineární kongruenční generátor; nezávisí na verzi Pythonu."""

    def __init__(self, seed):
        self.x = seed % 2147483647 or 1

    def cislo(self):
        self.x = self.x * 48271 % 2147483647
        return self.x / 2147483647

    def zamichej(self, polozky):
        p = list(polozky)
        for i in range(len(p) - 1, 0, -1):
            j = int(self.cislo() * (i + 1))
            p[i], p[j] = p[j], p[i]
        return p


def chi2(dvojice):
    """Statistika chí-kvadrát tabulky četností; None se vynechává."""
    d = [(a, b) for a, b in dvojice if a is not None and b is not None]
    soucet = 0.0
    for a in sorted({x for x, _ in d}):
        for b in sorted({y for _, y in d}):
            f = sum(1 for x in d if x == (a, b))
            e = sum(1 for x in d if x[0] == a) * sum(1 for x in d if x[1] == b) / len(d)
            soucet += (f - e) ** 2 / e
    return soucet


def prumer(x):
    return sum(x) / len(x)


def korelace(x, y):
    mx, my = prumer(x), prumer(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5


# --- sestavení dat ----------------------------------------------------------

def radky_caje():
    pozice = sloupec(list_sesitu(9, "Pozice"), "B", 2, 5)
    volba = [k for k, f in enumerate(pozice, 1) for _ in range(int(f))]
    poznal = [1] * 30 + [0] * 50
    nahoda = Nahoda(SEED)
    while True:
        a, b = nahoda.zamichej(volba), nahoda.zamichej(poznal)
        if chi2(zip(a, b)) < 2.4:  # bez nápadné vedlejší souvislosti (df = 3)
            return [[i + 1, x, y] for i, (x, y) in enumerate(zip(a, b))]


def radky_dotazniku():
    stres = list_sesitu(9, "Stres")
    uceni = list_sesitu(9, "U07_uceni")
    osoby = []
    for pohlavi, r in ((1, 2), (2, 3)):
        osoby += [(pohlavi, 1)] * int(stres[f"B{r}"]) + [(pohlavi, 0)] * int(stres[f"C{r}"])
    studium = []
    for rocnik in (1, 2, 3):
        for strategie, s in enumerate("BCD", 1):
            studium += [(rocnik, strategie)] * int(uceni[f"{s}{rocnik + 1}"])
    studium += [(1, None)] * 7 + [(2, None)] * 7 + [(3, None)] * 6
    nahoda = Nahoda(SEED + 1)
    while True:
        a, b = nahoda.zamichej(osoby), nahoda.zamichej(studium)
        vedlejsi = [chi2([(x[i], y[j]) for x, y in zip(a, b)]) for i in (0, 1) for j in (0, 1)]
        chybi = sum(1 for x, y in zip(a, b) if y[1] is None and x[0] == 1)
        if max(vedlejsi) < 1.6 and 9 <= chybi <= 11:
            return [[i + 1, x[0], y[0], x[1], y[1]] for i, (x, y) in enumerate(zip(a, b))]


def radky_pilotu():
    pilot = list_sesitu(9, "Pilot")
    uzkost = [int(x) for x in sloupec(list_sesitu(7, "U07_uzkost"), "A", 2, 21)]
    osoby = []
    for skupina, r in ((1, 2), (2, 3)):
        osoby += [(skupina, 1)] * int(pilot[f"B{r}"]) + [(skupina, 0)] * int(pilot[f"C{r}"])
    nahoda = Nahoda(SEED + 2)
    while True:
        a, b = nahoda.zamichej(osoby), nahoda.zamichej(uzkost)
        rozdil = prumer([u for o, u in zip(a, b) if o[0] == 1]) - prumer([u for o, u in zip(a, b) if o[0] == 2])
        zlepseni = prumer([u for o, u in zip(a, b) if o[1]]) - prumer([u for o, u in zip(a, b) if not o[1]])
        if abs(rozdil) < 0.5 and abs(zlepseni) < 0.7:
            return [[i + 1, o[0], u, o[1]] for i, (o, u) in enumerate(zip(a, b))]


def radky_nazoru():
    t = list_sesitu(9, "U11_nazor")
    osoby = ([(1, 1)] * int(t["B2"]) + [(1, 0)] * int(t["C2"]) + [(0, 1)] * int(t["B3"])
             + [(0, 0)] * int(t["C3"]) + [(1, None)] * 4)
    return [[i + 1, *o] for i, o in enumerate(Nahoda(SEED + 3).zamichej(osoby))]


def cele(x):
    return None if x is None else int(x)


def radky_spanku_paru():
    t = list_sesitu(8, "Spanek_par")
    return [[cele(x) for x in r] for r in zip(*(sloupec(t, s, 2, 14) for s in "ABC"))]


def radky_spanku_skupin():
    t = list_sesitu(8, "Spanek_skupiny")
    skory = [(1, x) for x in sloupec(t, "A", 2, 31)] + [(2, x) for x in sloupec(t, "B", 2, 13)]
    return [[i + 1, s, cele(x)] for i, (s, x) in enumerate(skory)]


def radky_treninku():
    t = list_sesitu(8, "Trenink")
    kody = {"trénink": 1, "kontrola": 2}
    return [[cele(a), kody[b], cele(c), cele(d)]
            for a, b, c, d in zip(*(sloupec(t, s, 2, 33) for s in "ABCD"))]


def radky_uzkosti():
    u = list_sesitu(10, "Uzkost")
    s = list_sesitu(10, "Stres_spanek")
    vykon = [(cele(a), cele(b), cele(c)) for a, b, c in zip(*(sloupec(u, p, 2, 41) for p in "ABC"))]
    spanek = [(cele(a), cele(b)) for a, b in zip(*(sloupec(s, p, 2, 31) for p in "BC"))]
    nahoda = Nahoda(SEED + 4)
    while True:
        vybrani = sorted(nahoda.zamichej(range(40))[:30])
        podle_uzkosti = sorted(vybrani, key=lambda i: vykon[i][1] + 14 * nahoda.cislo())
        podle_stresu = sorted(spanek, key=lambda x: x[0] + 9 * nahoda.cislo())
        dvojice = dict(zip(podle_uzkosti, podle_stresu))
        r = korelace([vykon[i][1] for i in vybrani], [dvojice[i][0] for i in vybrani])
        if 0.40 <= r <= 0.48:  # úzkost a stres souvisejí středně silně kladně
            return [[a, b, c, *dvojice.get(i, (None, None))] for i, (a, b, c) in enumerate(vykon)]


# --- popis datasetů ---------------------------------------------------------

ANO_NE = [(1, "ano"), (0, "ne")]


def prom(nazev, titulek, popis, typ, popisky=None):
    return {"nazev": nazev, "titulek": titulek, "popis": popis, "typ": typ, "popisky": popisky}


def ident():
    return prom("id", "Číslo osoby", "Pořadové číslo osoby v souboru; slouží jen k rozlišení řádků.", "nominal")


PUVOD = "Autorská ilustrační data k učebnici Základy statistiky pro psychology; řádek je jeden člověk. "

DATASETY = [
    {
        "soubor": "05_ochutnavka_caje",
        "popis": PUVOD + "Každý z 80 lidí nejprve vybral ze čtyř stejných vzorků čaje vystavených vedle sebe ten "
                 "nejlepší (pokus z kapitoly 9, oddíl o testu dobré shody). V druhé, samostatné části "
                 "dostal čtyři šálky, z nichž jeden obsahoval jiný čaj, a měl určit, který to je; při hádání je "
                 "pravděpodobnost úspěchu 0,25 (výsledek 30 z 80 uvádí kapitola 9 ve srovnání postupů pro jeden podíl).",
        "radky": radky_caje,
        "promenne": [
            ident(),
            prom("volba", "Zvolená pozice vzorku",
                 "Pozice vzorku, který osoba vybrala jako nejlepší. Všechny čtyři vzorky byly stejné.", "nominal",
                 [(1, "1. zleva"), (2, "2. zleva"), (3, "3. zleva"), (4, "4. zleva")]),
            prom("poznal", "Poznal/a odlišný čaj",
                 "Určila osoba správně, který ze čtyř šálků obsahuje jiný čaj? 1 = ano, 0 = ne.", "nominal", ANO_NE),
        ],
    },
    {
        "soubor": "06_dotaznik_studentu",
        "popis": PUVOD + "Dotazník 200 studentů: pohlaví a stres podle kapitoly 9 (oddíl o dvou podílech a testu "
                 "nezávislosti), ročník a hlavní strategie učení podle cvičení 7 téže kapitoly. Otázku na strategii "
                 "nevyplnilo 20 studentů. Spojení obou částí u týchž osob je vytvořeno pro tento soubor.",
        "radky": radky_dotazniku,
        "promenne": [
            ident(),
            prom("pohlavi", "Pohlaví", "Pohlaví studenta. 1 = žena, 2 = muž.", "nominal",
                 [(1, "žena"), (2, "muž")]),
            prom("rocnik", "Ročník studia", "Ročník studia (1–3).", "ordinal",
                 [(1, "1. ročník"), (2, "2. ročník"), (3, "3. ročník")]),
            prom("stres", "Zvýšený stres", "Uvádí student zvýšený stres? 1 = zvýšený, 0 = nízký.", "nominal",
                 [(1, "zvýšený"), (0, "nízký")]),
            prom("strategie", "Hlavní strategie učení",
                 "Strategie, kterou student při učení používá nejčastěji. 1 = opakované čtení, "
                 "2 = procvičování úloh, 3 = vysvětlování druhým; prázdná buňka = nevyplněno.", "nominal",
                 [(1, "opakované čtení"), (2, "procvičování úloh"), (3, "vysvětlování druhým")]),
        ],
        "vypocty": [
            {"nazev": "chybi_strategie", "titulek": "Chybí strategie", "typ": "nominal",
             "popis": "Rozlišuje studenty, kteří otázku na strategii učení nevyplnili (chybí), od ostatních (vyplněno).",
             "r": 'ifelse(is.na(strategie), "chybí", "vyplněno")', "i_chybejici": True,
             "hodnota": lambda id, pohlavi, rocnik, stres, strategie: "chybí" if strategie is None else "vyplněno"},
        ],
    },
    {
        "soubor": "01_pilotni_studie",
        "popis": PUVOD + "Malá pilotní studie programu proti zkouškové úzkosti: 10 osob s intervencí a 10 v kontrolní "
                 "skupině, výsledek zlepšení podle kapitoly 9 (oddíl o Fisherově testu). Skóry zkouškové úzkosti "
                 "před studií jsou z cvičení 7 kapitoly 7 (norma pro studenty je 20 bodů); jejich přiřazení osobám "
                 "pilotní studie je vytvořeno pro tento soubor.",
        "radky": radky_pilotu,
        "promenne": [
            ident(),
            prom("skupina", "Skupina", "Náhodně přiřazená skupina. 1 = intervence, 2 = kontrola.", "nominal",
                 [(1, "intervence"), (2, "kontrola")]),
            prom("uzkost_pred", "Zkoušková úzkost před studií",
                 "Skór zkouškové úzkosti před studií (body, vyšší = větší úzkost); norma pro studenty je 20 bodů.", "scale"),
            prom("zlepseni", "Zlepšení", "Zlepšila se osoba po studii? 1 = ano, 0 = ne.", "nominal", ANO_NE),
        ],
    },
    {
        "soubor": "07_nazor_na_statistiku",
        "popis": PUVOD + "Odpovědi 64 studentů na otázku „Bude pro mě statistika užitečná?“ před kurzem statistiky "
                 "a po něm (kapitola 9, cvičení 11). Čtyři studenti vyplnili jen první dotazník.",
        "radky": radky_nazoru,
        "promenne": [
            ident(),
            prom("pred", "Užitečná: před kurzem",
                 "Odpověď před kurzem na otázku „Bude pro mě statistika užitečná?“. 1 = ano, 0 = ne.", "nominal", ANO_NE),
            prom("po", "Užitečná: po kurzu",
                 "Odpověď téhož studenta po kurzu. 1 = ano, 0 = ne; prázdná buňka = druhý dotazník nevyplněn.",
                 "nominal", ANO_NE),
        ],
        "vypocty": [
            {"nazev": "zmena_nazoru", "titulek": "Změna názoru", "typ": "nominal",
             "popis": "Směr změny názoru mezi oběma dotazníky; u studentů beze změny nebo s jediným dotazníkem prázdná buňka.",
             "r": 'ifelse(po.scale > pred.scale, "z ne na ano", ifelse(po.scale < pred.scale, "z ano na ne", NA))',
             "hodnota": lambda id, pred, po: {1: "z ne na ano", -1: "z ano na ne"}.get(po - pred)},
        ],
    },
    {
        "soubor": "02_spanek_tiz_studenti",
        "popis": PUVOD + "Skór pozornosti týchž 13 studentů po běžném a po krátkém spánku (kapitola 8, párová data). "
                 "Student 9 se druhého měření nezúčastnil.",
        "radky": radky_spanku_paru,
        "promenne": [
            ident(),
            prom("bezny", "Pozornost po běžném spánku",
                 "Skór pozornosti po běžném spánku (body, vyšší = lepší pozornost).", "scale"),
            prom("kratky", "Pozornost po krátkém spánku",
                 "Skór pozornosti téhož studenta po krátkém spánku (body); prázdná buňka = měření chybí.", "scale"),
        ],
        "vypocty": [
            {"nazev": "rozdil", "titulek": "Rozdíl (běžný − krátký)", "typ": "scale",
             "popis": "Rozdílové skóre: pozornost po běžném minus pozornost po krátkém spánku (body).",
             "r": "bezny - kratky", "hodnota": lambda id, bezny, kratky: bezny - kratky},
            {"nazev": "znamenko", "titulek": "Znaménko rozdílu", "typ": "nominal",
             "popis": "Znaménko rozdílu pro znaménkový test; u nulového rozdílu prázdná buňka.",
             "r": 'ifelse(bezny > kratky, "běžný > krátký", ifelse(bezny < kratky, "běžný < krátký", NA))',
             "hodnota": lambda id, bezny, kratky: ("běžný > krátký" if bezny > kratky
                                                   else "běžný < krátký" if bezny < kratky else None)},
        ],
    },
    {
        "soubor": "03_spanek_dve_skupiny",
        "popis": PUVOD + "Skór pozornosti ve dvou nezávislých skupinách: 30 studentů po běžném a 12 jiných studentů "
                 "po krátkém spánku (kapitola 8, klasický a Welchův t-test).",
        "radky": radky_spanku_skupin,
        "promenne": [
            ident(),
            prom("skupina", "Délka spánku", "Skupina podle délky spánku. 1 = běžný spánek, 2 = krátký spánek.",
                 "nominal", [(1, "běžný spánek"), (2, "krátký spánek")]),
            prom("pozornost", "Pozornost", "Skór pozornosti (body, vyšší = lepší pozornost).", "scale"),
        ],
    },
    {
        "soubor": "04_trenink_pozornosti",
        "popis": PUVOD + "Skór pozornosti před a po u 32 studentů náhodně rozdělených do skupiny s tréninkem pozornosti "
                 "a do aktivní kontrolní skupiny (kapitola 8, porovnání změny ve dvou skupinách).",
        "radky": radky_treninku,
        "promenne": [
            ident(),
            prom("skupina", "Skupina", "Náhodně přiřazená skupina. 1 = trénink, 2 = kontrola (stejně dlouhé cvičení "
                 "bez tréninku pozornosti).", "nominal", [(1, "trénink"), (2, "kontrola")]),
            prom("pred", "Pozornost před", "Skór pozornosti před začátkem (body, vyšší = lepší pozornost).", "scale"),
            prom("po", "Pozornost po", "Skór pozornosti téhož studenta po skončení (body).", "scale"),
        ],
        "vypocty": [
            {"nazev": "zmena", "titulek": "Změna (po − před)", "typ": "scale",
             "popis": "Změna skóru pozornosti: po minus před (body); kladná hodnota znamená zlepšení.",
             "r": "po - pred", "hodnota": lambda id, skupina, pred, po: po - pred},
        ],
    },
    {
        "soubor": "08_uzkost_a_vykon",
        "popis": PUVOD + "Úzkost před testem a výkon v testu 40 studentů (kapitola 10, Pearsonův koeficient) a vnímaný "
                 "stres a kvalita spánku 30 z nich (kapitola 10, pořadové koeficienty). Zbývajících 10 studentů "
                 "druhou část nevyplnilo. Spojení obou částí u týchž osob je vytvořeno pro tento soubor.",
        "radky": radky_uzkosti,
        "promenne": [
            ident(),
            prom("uzkost", "Úzkost před testem", "Úzkost před testem (10–40 bodů, vyšší = větší úzkost).", "scale"),
            prom("vykon", "Výkon v testu", "Počet bodů v testu (0–30).", "scale"),
            prom("stres", "Vnímaný stres",
                 "Vnímaný stres (0–16 bodů, vyšší = větší stres); prázdná buňka = nevyplněno.", "scale"),
            prom("spanek", "Kvalita spánku",
                 "Kvalita spánku na sedmibodové škále (1 = velmi špatná, 7 = velmi dobrá); prázdná buňka = nevyplněno.",
                 "ordinal"),
        ],
        "vypocty": [
            {"nazev": "chybi_stres", "titulek": "Chybí druhá část", "typ": "nominal",
             "popis": "Rozlišuje studenty, kteří druhou část dotazníku (stres a spánek) nevyplnili (chybí), "
                      "od ostatních (vyplněno).",
             "r": 'ifelse(is.na(stres), "chybí", "vyplněno")', "i_chybejici": True,
             "hodnota": lambda id, uzkost, vykon, stres, spanek: "chybí" if stres is None else "vyplněno"},
        ],
    },
]


# --- analýzy verzí s řešením ------------------------------------------------

def v(*nazvy, typ="scale"):
    return {"types": [typ] * len(nazvy), "value": list(nazvy)}


def v1(nazev, typ="nominal"):
    return {"types": [typ], "value": nazev}


def analyza(modul, jmeno, titulek, pole=(), **volby):
    return {"modul": modul, "jmeno": jmeno, "titulek": titulek, "pole": list(pole), "volby": volby}


def popis_cetnosti(titulek, *promenne):
    return analyza("jaspDescriptives", "Descriptives", titulek, ["variables"],
                   variables=v(*promenne, typ="nominal"), frequencyTables=True, valid=True, missing=True,
                   meanArithmetic=False, sd=False, minimum=False, maximum=False)


def popis_skoru(titulek, *promenne, podle=None, **volby):
    if podle:
        volby["splitBy"] = v1(podle)
    return analyza("jaspDescriptives", "Descriptives", titulek, ["variables", "splitBy"],
                   variables=v(*promenne), meanArithmetic=True, sd=True, median=True, minimum=True, maximum=True,
                   valid=True, missing=True, **volby)


def binomicky(titulek, promenna, pi0):
    return analyza("jaspFrequencies", "BinomialTest", titulek, ["variables"],
                   variables=v(promenna, typ="nominal"), testValue=pi0, ci=True, descriptivesPlot=True)


def tabulka(titulek, radky, sloupce, **volby):
    return analyza("jaspFrequencies", "ContingencyTables", titulek, ["rows", "columns"],
                   rows=v(radky, typ="nominal"), columns=v(sloupce, typ="nominal"), **volby)


def dva_podily(titulek, skupina, uspech, **volby):
    return analyza("jaspClassicalTests", "twoProportions", titulek, ["factor", "successes", "sampleSize"],
                   factor=v1(skupina), successes=v1(uspech, "scale"), ci=True,
                   relativeRisk=True, oddsRatio=True, descriptivesTable=True, descriptivesDisplay="proportions",
                   **volby)


def t_dva(titulek, zavisla, skupina, **volby):
    return analyza("jaspTTests", "TTestIndependentSamples", titulek, ["dependent", "group"],
                   dependent=v(zavisla), group=v1(skupina), student=True, welch=True, meanDifference=True,
                   meanDifferenceCi=True, effectSize=True, effectSizeCi=True, descriptives=True, qqPlot=True, **volby)


def t_jeden(titulek, promenna, mi0, **volby):
    return analyza("jaspTTests", "TTestOneSample", titulek, ["dependent"],
                   dependent=v(promenna), testValue=mi0, meanDifference=True, meanDifferenceCi=True,
                   effectSize=True, effectSizeCi=True, descriptives=True, **volby)


ANALYZY = {
    "05_ochutnavka_caje": [
        popis_cetnosti("Četnosti: zvolená pozice a poznání odlišného čaje", "volba", "poznal"),
        binomicky("Test jednoho podílu: poznal/a odlišný čaj (π₀ = 0,25)", "poznal", "0.25"),
        analyza("jaspFrequencies", "MultinomialTest", "Test dobré shody: zvolená pozice vzorku",
                ["factor", "count", "expectedCount"], factor=v1("volba"), testValues="equal",
                descriptivesTable=True, descriptivesTableCi=True, descriptivesType="proportions",
                descriptivesPlot=True),
    ],
    "06_dotaznik_studentu": [
        dva_podily("Dva nezávislé podíly: zvýšený stres u žen a mužů", "pohlavi", "stres"),
        tabulka("Test nezávislosti: pohlaví a stres", "pohlavi", "stres", countsExpected=True, percentagesRow=True,
                phiAndCramersV=True),
        tabulka("Test homogenity: ročník a strategie učení", "rocnik", "strategie", countsExpected=True,
                percentagesRow=True, residualsStandardized=True, phiAndCramersV=True),
    ],
    "01_pilotni_studie": [
        tabulka("Fisherův exaktní test: skupina a zlepšení", "skupina", "zlepseni", countsExpected=True,
                percentagesRow=True, chiSquared=False, oddsRatio=True, oddsRatioAsLogOdds=False),
        dva_podily("Rozdíl podílů zlepšení s Fisherovým testem", "skupina", "zlepseni", chiSquaredTest=False,
                   fisherTest=True),
        t_jeden("Jednovýběrový t-test: zkoušková úzkost proti normě 20", "uzkost_pred", 20.0, qqPlot=True),
    ],
    "07_nazor_na_statistiku": [
        tabulka("Závislé podíly: odpovědi před kurzem a po něm", "pred", "po", chiSquared=False,
                percentagesTotal=True),
        binomicky("McNemarův test přesně: binomický test změn názoru (π₀ = 0,5)", "zmena_nazoru", "0.5"),
    ],
    "02_spanek_tiz_studenti": [
        popis_skoru("Popis skórů a rozdílů", "bezny", "kratky", "rozdil"),
        analyza("jaspTTests", "TTestPairedSamples", "Párový t-test: běžný a krátký spánek", ["pairs"],
                pairs={"types": [["scale", "scale"]], "value": [["bezny", "kratky"]]}, meanDifference=True,
                meanDifferenceCi=True, effectSize=True, effectSizeCi=True, descriptives=True, qqPlot=True),
        binomicky("Znaménkový test: binomický test znamének rozdílů (π₀ = 0,5)", "znamenko", "0.5"),
        analyza("jaspRegression", "Correlation", "Korelace mezi oběma měřeními", ["variables", "partialOutVariables"],
                variables=v("bezny", "kratky"), pearson=True, sampleSize=True, ci=True, scatterPlot=True),
    ],
    "03_spanek_dve_skupiny": [
        t_dva("t-test pro nezávislé výběry: pozornost podle délky spánku", "pozornost", "skupina",
              descriptivesPlot=True, raincloudPlot=True),
    ],
    "04_trenink_pozornosti": [
        popis_skoru("Popis skórů a změn podle skupiny", "pred", "po", "zmena", podle="skupina"),
        t_dva("t-test pro nezávislé výběry: změna pozornosti podle skupiny", "zmena", "skupina",
              descriptivesPlot=True),
    ],
    "08_uzkost_a_vykon": [
        analyza("jaspRegression", "Correlation", "Pearsonův koeficient: úzkost a výkon",
                ["variables", "partialOutVariables"], variables=v("uzkost", "vykon"), pearson=True, sampleSize=True,
                ci=True, scatterPlot=True, scatterPlotStatistic=True),
        analyza("jaspRegression", "Correlation", "Spearmanův a Kendallův koeficient: stres a kvalita spánku",
                ["variables", "partialOutVariables"], variables=v("stres", "spanek"), pearson=False, spearman=True,
                kendallsTauB=True, sampleSize=True, ci=True, scatterPlot=True),
        analyza("jaspRegression", "Correlation", "Korelační matice (chybějící údaje po dvojicích)",
                ["variables", "partialOutVariables"], variables=v("uzkost", "vykon", "stres", "spanek"),
                pearson=True, spearman=True, sampleSize=True, ci=False, pairwiseDisplay=False),
    ],
}
VERZE_MODULU = {"jaspDescriptives": "0.98.1", "jaspFrequencies": "0.95.5", "jaspTTests": "0.95.5",
                "jaspRegression": "0.96.5", "jaspClassicalTests": "0.1.1"}

NAZVY_ANALYZ = {"Descriptives": "Descriptive Statistics", "BinomialTest": "Binomial Test",
                "MultinomialTest": "Multinomial Test", "ContingencyTables": "Contingency Tables",
                "twoProportions": "Two Proportions", "TTestIndependentSamples": "Independent Samples T-Test",
                "TTestPairedSamples": "Paired Samples T-Test", "TTestOneSample": "One Sample T-Test",
                "Correlation": "Correlation"}


# --- zápis souboru .jasp ----------------------------------------------------

SCHEMA = """
CREATE TABLE DataSets ( id INTEGER PRIMARY KEY, dataFilePath TEXT, dataFileTimestamp INT DEFAULT 0, description TEXT,
  databaseJson TEXT, emptyValuesJson TEXT, revision INT DEFAULT 0, dataFileSynch INT);
CREATE TABLE Filters ( id INTEGER PRIMARY KEY, dataSet INT, rFilter TEXT, name TEXT, generatedFilter TEXT,
  constructorJson TEXT, constructorR TEXT, errorMsg TEXT, revision INT DEFAULT 0,
  FOREIGN KEY(dataSet) REFERENCES DataSets(id));
CREATE TABLE Columns ( id INTEGER PRIMARY KEY, dataSet INT, name TEXT, title TEXT, description TEXT, columnType TEXT,
  computeFilter TEXT DEFAULT "", colIdx INT, autoSortByValue INT, dropLevels INT, invalidated INT NULL,
  codeType TEXT NULL, rCode TEXT NULL, error TEXT NULL, constructorJson TEXT NULL, analysisID INT NULL,
  emptyValuesJson TEXT NULL, revision INT DEFAULT 0, FOREIGN KEY(dataSet) REFERENCES DataSets(id));
CREATE TABLE Labels ( id INTEGER PRIMARY KEY, columnId INT, value INT, ordering INT, filterAllows INT,
  userAdded INT DEFAULT 0, label TEXT, originalValueJson TEXT, description TEXT,
  FOREIGN KEY(columnId) REFERENCES Columns(id));
CREATE INDEX ColumnOrderIdx ON Columns (id, dataSet, colIdx);
CREATE INDEX LabelOrderPerColumnIdx ON Labels (id, columnId, ordering);
"""
FILTR = ("# Above you see the code that JASP generates for both value filtering and the drag&drop filter.\n"
         "# This default result is stored in 'generatedFilter' and can be replaced or combined with a custom filter.\n"
         "# To combine you can append clauses using '&': 'generatedFilter & customFilter & perhapsAnotherFilter'\n"
         "# Click the (i) icon in the lower right corner for further help.\n# \n\ngeneratedFilter")
HTML = ("<!DOCTYPE HTML>\n<html>\n\t<head>\n\t\t<meta http-equiv='Content-Type' content='text/html; charset=utf-8' />\n"
        "\t\t<title>JASP</title>\n\t</head>\n\t<body>\n\t</body>\n</html>\n")


def vypocti(vypocet, radek):
    """Hodnota vypočítaného sloupce; chybí-li vstup, chybí i výsledek.

    Výjimkou jsou sloupce kontroly chybění (is.na), které chybějící vstup samy vyhodnocují.
    """
    if None in radek and not vypocet.get("i_chybejici"):
        return None
    return vypocet["hodnota"](*radek)


def zapis_json(x):
    """Zápis, který JASP používá v databázi (odsazení tabulátorem, konec řádku)."""
    return json.dumps(x, ensure_ascii=False, indent="\t") + "\n"


def databaze(dataset, radky, reseni):
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    db.execute("INSERT INTO DataSets VALUES (1,'',0,?,'null\n',?,1,0)",
               (dataset["popis"], zapis_json({"custom": True, "strings": [".", "NA", "NaN", "nan"]})))
    db.execute("INSERT INTO Filters VALUES (1,1,?,'DEFAULT_FILTER','generatedFilter <- rep(TRUE, rowcount)','','','',1)",
               (FILTR,))
    vypocty = dataset.get("vypocty", []) if reseni else []
    n = len(dataset["promenne"]) + len(vypocty)
    db.execute("CREATE TABLE DataSet_1 (rowNumber INTEGER PRIMARY KEY, Filter_1 INT NOT NULL DEFAULT 1, "
               + ", ".join(f"Column_{i}_DBL REAL NULL, Column_{i}_INT INT NULL" for i in range(1, n + 1)) + ")")
    bunky = [[i + 1, 1] for i in range(len(radky))]
    stitek = 0
    for c, p in enumerate(dataset["promenne"], 1):
        hodnoty = [r[c - 1] for r in radky]
        if p["popisky"]:
            popisky = p["popisky"]
        else:
            popisky = [(x, "") for x in sorted({x for x in hodnoty if x is not None})]
        # Vlastní pořadí kategorií (např. ano před ne) nesmí JASP přeřadit podle kódu.
        podle_kodu = [x for x, _ in popisky] == sorted(x for x, _ in popisky)
        db.execute("INSERT INTO Columns VALUES (?,1,?,?,?,?,'',?,?,NULL,NULL,NULL,NULL,NULL,NULL,-1,NULL,1)",
                   (c, p["nazev"], p["titulek"], p["popis"], p["typ"], c - 1, int(podle_kodu)))
        cislo = {}
        for poradi, (x, popisek) in enumerate(popisky):
            stitek += 1
            cislo[x] = poradi + 1
            db.execute("INSERT INTO Labels VALUES (?,?,?,?,1,0,?,?,'')",
                       (stitek, c, poradi + 1, poradi, popisek, f"{float(x)}\n"))
        for bunka, x in zip(bunky, hodnoty):
            bunka += ["nan", -1] if x is None else [float(x), cislo[x]]
    for c, p in enumerate(vypocty, len(dataset["promenne"]) + 1):
        # Dávkový režim JASP vzorec nespouští, hodnoty proto zapisujeme předem (invalidated = 0).
        db.execute("INSERT INTO Columns VALUES (?,1,?,?,?,?,'',?,1,1,0,'rCode',?,'',?,-1,NULL,1)",
                   (c, p["nazev"], p["titulek"], p["popis"], p["typ"], c - 1, p["r"], zapis_json({"formulas": []})))
        hodnoty = [vypocti(p, r) for r in radky]
        cislo = {}
        for poradi, x in enumerate(sorted({x for x in hodnoty if x is not None})):
            stitek += 1
            cislo[x] = poradi + 1
            text = isinstance(x, str)
            db.execute("INSERT INTO Labels VALUES (?,?,?,?,1,0,?,?,'')",
                       (stitek, c, poradi + 1, poradi, x if text else "",
                        (json.dumps(x, ensure_ascii=False) if text else str(float(x))) + "\n"))
        for bunka, x in zip(bunky, hodnoty):
            bunka += ["nan", -1] if x is None else ["nan" if isinstance(x, str) else float(x), cislo[x]]
    db.executemany("INSERT INTO DataSet_1 VALUES (" + ",".join("?" * (2 + 2 * n)) + ")", bunky)
    db.commit()
    assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    return db.serialize()


def analyzy_json(dataset, reseni):
    polozky = []
    if reseni:
        for i, a in enumerate(ANALYZY[dataset["soubor"]]):
            volby = {".meta": {p: {"shouldEncode": True} for p in a["pole"]}, **a["volby"]}
            polozky.append({
                "columns": [], "dynamicModule": {
                    "analysisEntry": a["jmeno"], "moduleMaintainer": "JASP Team <info@jasp-stats.org>",
                    "moduleName": a["modul"], "moduleVersion": VERZE_MODULU[a["modul"]],
                    "moduleWebsite": "jasp-stats.org"},
                "hasReport": False, "id": i, "name": a["jmeno"], "options": volby, "progress": None, "rSources": {},
                "results": {}, "rfile": "", "saveState": "default", "status": "complete", "title": a["titulek"],
                "titleDef": NAZVY_ANALYZ[a["jmeno"]], "userdata": None})
    return zapis_json({"analyses": polozky, "autoSaveDescription": "", "autoSaveFileName": "", "meta": None})


def archiv(dataset, radky, reseni=False):
    casti = [("manifest.json", zapis_json(VERZE)), ("analyses.json", analyzy_json(dataset, reseni)),
             ("index.html", HTML), ("internal.sqlite", databaze(dataset, radky, reseni))]
    vystup = io.BytesIO()
    with zipfile.ZipFile(vystup, "w", zipfile.ZIP_DEFLATED) as z:
        for nazev, obsah in casti:
            info = zipfile.ZipInfo(nazev, (2026, 12, 4, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, obsah)
    return vystup.getvalue()


# --- kopie dat ve formátech CSV a SPSS ---------------------------------------

def csv_text(dataset, radky):
    """CSV s čárkou jako oddělovačem, kódy kategorií a prázdnou buňkou pro chybějící údaj (UTF-8)."""
    vystup = io.StringIO()
    w = csv.writer(vystup, lineterminator="\r\n")
    w.writerow([p["nazev"] for p in dataset["promenne"]])
    w.writerows([["" if x is None else x for x in r] for r in radky])
    return vystup.getvalue()


def pyreadstat_():
    try:
        import pandas
        import pyreadstat
    except ImportError:
        sys.exit("Zápis a kontrola .sav vyžadují balíčky pyreadstat a pandas (py -m pip install pyreadstat).")
    return pandas, pyreadstat


def poznamka_sav(dataset):
    """Popis souboru a proměnných jako dokument SPSS; řádek dokumentu má nejvýše 80 bajtů."""
    radky = []
    for odstavec in [dataset["popis"], *(f"{p['nazev']}: {p['popis']}" for p in dataset["promenne"])]:
        radek = ""
        for slovo in odstavec.split():
            kandidat = f"{radek} {slovo}".strip()
            if len(kandidat.encode("utf-8")) > 80:
                radky.append(radek)
                kandidat = slovo
            radek = kandidat
        radky.append(radek)
    return radky


def zapis_sav(dataset, radky, cesta):
    pandas, pyreadstat = pyreadstat_()
    promenne = dataset["promenne"]
    df = pandas.DataFrame([[float("nan") if x is None else float(x) for x in r] for r in radky],
                          columns=[p["nazev"] for p in promenne])
    pyreadstat.write_sav(
        df, str(cesta), file_label=dataset["soubor"], note=poznamka_sav(dataset),
        column_labels={p["nazev"]: p["titulek"] for p in promenne},
        variable_value_labels={p["nazev"]: {float(x): t for x, t in p["popisky"]} for p in promenne if p["popisky"]},
        variable_measure={p["nazev"]: p["typ"] for p in promenne},
        variable_format={p["nazev"]: "F8.0" for p in promenne})


def over_sav(dataset, radky, cesta):
    _, pyreadstat = pyreadstat_()
    df, meta = pyreadstat.read_sav(str(cesta), user_missing=True)
    promenne = dataset["promenne"]
    assert list(df.columns) == [p["nazev"] for p in promenne], f"{cesta.name}: názvy proměnných"
    data = [[None if x != x else x for x in r] for r in df.itertuples(index=False)]
    assert data == [[None if x is None else float(x) for x in r] for r in radky], f"{cesta.name}: data"
    for p in promenne:
        n = p["nazev"]
        assert meta.column_names_to_labels[n] == p["titulek"], f"{cesta.name}: popisek {n}"
        assert meta.variable_measure[n] == p["typ"], f"{cesta.name}: úroveň měření {n}"
        popisky = {float(x): t for x, t in p["popisky"]} if p["popisky"] else None
        assert meta.variable_value_labels.get(n) == popisky, f"{cesta.name}: popisky kategorií {n}"
    assert not meta.missing_ranges, f"{cesta.name}: uživatelské kódy chybění"


def sestav_formaty(d, radky):
    """Zapíše CSV a SAV do tmp/, ověří je a teprve pak přepíše vydané soubory."""
    for cil, pripona in ((CIL_CSV, "csv"), (CIL_SPSS, "sav")):
        (TMP / pripona).mkdir(parents=True, exist_ok=True)
        cil.mkdir(parents=True, exist_ok=True)
        cesta = TMP / pripona / f"{d['soubor']}.{pripona}"
        if pripona == "csv":
            cesta.write_bytes(csv_text(d, radky).encode("utf-8"))
        else:
            zapis_sav(d, radky, cesta)
            over_sav(d, radky, cesta)
        shutil.copyfile(cesta, cil / cesta.name)


# --- čtení souboru .jasp ----------------------------------------------------

def nacti(cesta):
    """Vrátí (manifest, sloupce, řádky, analýzy); umí archiv 5 i 6."""
    with zipfile.ZipFile(cesta) as z:
        assert z.testzip() is None
        manifest = json.loads(z.read("manifest.json"))
        analyzy = json.loads(z.read("analyses.json"))["analyses"]
        obraz = z.read("internal.sqlite")
        # Výsledky uloží JASP jen u vypočítaných analýz.
        for a in analyzy:
            cesta_vysledku = f"resources/{a['id']}/jaspResults.json"
            a["maVysledky"] = cesta_vysledku in z.namelist()
    db = sqlite3.connect(":memory:")
    db.deserialize(obraz)
    assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
    popis = db.execute("SELECT description, dataFilePath FROM DataSets").fetchone()
    nove = "Column_1" in [x[1] for x in db.execute("PRAGMA table_info(DataSet_1)")]
    sloupce, data = [], []
    for c in db.execute("SELECT id, name, title, description, columnType, codeType, rCode, error, "
                        + ("hasLabels" if nove else "1") + " FROM Columns ORDER BY colIdx").fetchall():
        popisky = db.execute("SELECT value, label, originalValueJson FROM Labels WHERE columnId=? ORDER BY ordering",
                             (c[0],)).fetchall()
        sloupce.append({"nazev": c[1], "titulek": c[2], "popis": c[3], "typ": c[4], "vypocet": c[5], "r": c[6],
                        "chyba": c[7], "popisky": popisky})
        puvodni = {p[0]: json.loads(p[2]) for p in popisky}
        if nove:
            # Archiv 6: u sloupce s popisky je v datech číslo popisku, jinak přímo hodnota.
            hodnoty = [puvodni.get(x[0]) if c[8] else x[0]
                       for x in db.execute(f"SELECT Column_{c[0]} FROM DataSet_1 ORDER BY rowNumber")]
        else:
            # Archiv 5: číslo popisku a vedle něj číselná hodnota; -1 = bez popisku.
            hodnoty = [puvodni.get(i, x) for x, i in db.execute(
                f"SELECT Column_{c[0]}_DBL, Column_{c[0]}_INT FROM DataSet_1 ORDER BY rowNumber")]
        # Chybějící údaj: JASP 0.99.0 ukládá NA textového vypočítaného sloupce jako prázdný řetězec.
        hodnoty = [None if x is None or x in ("nan", "") or x != x else x for x in hodnoty]
        data.append(hodnoty)
    return manifest, popis, sloupce, [list(r) for r in zip(*data)], analyzy


def ocisti(cesta):
    """Vyprázdní údaje o automatickém uložení; JASP do nich zapisuje místní cestu k souboru."""
    with zipfile.ZipFile(cesta) as z:
        casti = [(i, z.read(i)) for i in z.infolist()]
    vystup = io.BytesIO()
    with zipfile.ZipFile(vystup, "w", zipfile.ZIP_DEFLATED) as z:
        for info, obsah in casti:
            if info.filename == "analyses.json":
                a = json.loads(obsah)
                a["autoSaveDescription"] = a["autoSaveFileName"] = ""
                obsah = json.dumps(a, ensure_ascii=False, indent=1).encode("utf-8")
            nova = zipfile.ZipInfo(info.filename, info.date_time)
            nova.compress_type = zipfile.ZIP_DEFLATED
            nova.create_system = 3
            nova.external_attr = 0o100644 << 16
            z.writestr(nova, obsah)
    cesta.write_bytes(vystup.getvalue())


def over_soukromi(cesta):
    """V žádné části souboru nesmí být složka projektu ani uživatele (v obou podobách lomítek)."""
    mista = {str(m).lower().replace(chr(92), "/") for m in (KOREN, Path.home())}
    with zipfile.ZipFile(cesta) as z:
        for nazev in z.namelist():
            obsah = z.read(nazev).decode("utf-8", "replace").lower().replace(chr(92) * 2, "/").replace(chr(92), "/")
            assert not any(m in obsah for m in mista), f"{cesta.name}: místní cesta v části {nazev}"


def over_html(cesta):
    """Výstup analýz uložený z JASP: bez místní cesty a bez skriptů."""
    mista = {str(m).lower().replace(chr(92), "/") for m in (KOREN, Path.home())}
    obsah = cesta.read_text(encoding="utf-8", errors="replace").lower().replace(chr(92), "/")
    assert not any(m in obsah for m in mista), f"{cesta.name}: místní cesta"
    assert "<script" not in obsah, f"{cesta.name}: obsahuje skript"


def over_data(dataset, radky, cesta, reseni=False):
    over_soukromi(cesta)
    manifest, popis, sloupce, data, analyzy = nacti(cesta)
    assert popis == (dataset["popis"], ""), f"{cesta.name}: popis datasetu nebo místní cesta k souboru"
    zaklad = len(dataset["promenne"])
    for s, p in zip(sloupce, dataset["promenne"]):
        ocekavane = p["popisky"]
        assert (s["nazev"], s["titulek"], s["popis"], s["typ"]) == (p["nazev"], p["titulek"], p["popis"], p["typ"]), \
            f"{cesta.name}: popis proměnné {p['nazev']}"
        if ocekavane:
            assert [(json.loads(x[2]), x[1]) for x in s["popisky"]] == [(float(k), t) for k, t in ocekavane], \
                f"{cesta.name}: popisky proměnné {p['nazev']}"
    ciste = [[None if x is None else float(x) for x in r[:zaklad]] for r in data]
    assert ciste == [[None if x is None else float(x) for x in r] for r in radky], f"{cesta.name}: hodnoty"
    if not reseni:
        assert manifest == VERZE and not analyzy and len(sloupce) == zaklad
        return
    vypocty = dataset.get("vypocty", [])
    assert [r[zaklad:] for r in data] == [[vypocti(p, r) for p in vypocty] for r in radky], f"{cesta.name}: výpočty"
    for s, p in zip(sloupce[zaklad:], vypocty, strict=True):
        assert (s["nazev"], s["vypocet"], s["r"]) == (p["nazev"], "rCode", p["r"]), f"{cesta.name}: {p['nazev']}"
        assert not s["chyba"], f"{cesta.name}: chyba výpočtu {p['nazev']}: {s['chyba']}"
    # Analýzy z generátoru musejí zůstat (podle id a typu); autor může přidávat další a měnit titulky.
    ulozene = {a["id"]: a["name"] for a in analyzy}
    for i, a in enumerate(ANALYZY[dataset["soubor"]]):
        assert ulozene.get(i) == a["jmeno"], f"{cesta.name}: chybí analýza {a['titulek']}"
    for a in analyzy:
        assert a["status"] == "complete" and a["maVysledky"], f"{cesta.name}: analýza {a['title']}: {a['status']}"


# --- verze s řešením --------------------------------------------------------

POWERSHELL = r"""
$balik = Get-AppxPackage -Name '*JASP*' | Select-Object -First 1
$program = Join-Path $balik.InstallLocation 'JASPDesktop.exe'
Invoke-CommandInDesktopPackage -PackageFamilyName $balik.PackageFamilyName -AppId JASP -Command $program -Args "--unitTest `"$env:JASP_SOUBOR`" --save --timeOut=5"
"""


def bezi_jasp():
    vypis = subprocess.run(["tasklist", "/FI", "IMAGENAME eq JASPDesktop.exe", "/NH"], capture_output=True)
    return b"JASPDesktop.exe" in vypis.stdout


def spocitej_v_jasp(cesta):
    """Nechá JASP ze Store přepočítat všechny analýzy a soubor uložit."""
    if bezi_jasp():
        sys.exit("JASP je spuštěný; nejprve uložte práci a zavřete jej.")
    puvodni = cesta.read_bytes()
    subprocess.run(["powershell", "-NoProfile", "-Command", POWERSHELL], check=True,
                   env={**os.environ, "JASP_SOUBOR": str(cesta)})
    konec = time.time() + 300
    time.sleep(6)
    while bezi_jasp():
        if time.time() > konec:
            sys.exit(f"JASP nedopočítal {cesta.name} do pěti minut.")
        time.sleep(1)
    assert cesta.read_bytes() != puvodni, f"JASP soubor {cesta.name} neuložil"


def sestav_reseni(jen, prepsat):
    existujici = [d["soubor"] for d in vybrane(jen) if (CIL_RESENI / f"{d['soubor']}_reseni.jasp").exists()]
    if existujici and not prepsat:
        sys.exit("Řešení už existují a mohou obsahovat ruční úpravy: " + ", ".join(existujici)
                 + ". Vyberte jiné datasety přes --jen, nebo je přepište volbou --prepsat.")
    slozka = TMP / "reseni"
    shutil.rmtree(slozka, ignore_errors=True)
    slozka.mkdir(parents=True)
    CIL_RESENI.mkdir(parents=True, exist_ok=True)
    for d in vybrane(jen):
        radky = d["radky"]()
        cesta = slozka / f"{d['soubor']}_reseni.jasp"
        cesta.write_bytes(archiv(d, radky, reseni=True))
        spocitej_v_jasp(cesta)
        ocisti(cesta)
        over_data(d, radky, cesta, reseni=True)
        shutil.copyfile(cesta, CIL_RESENI / cesta.name)
        print(f"{cesta.name}: spočítáno a uloženo")


# --- příkazy ----------------------------------------------------------------

def vybrane(jen):
    return [d for d in DATASETY if not jen or d["soubor"] in jen]


def sestav(jen):
    TMP.mkdir(parents=True, exist_ok=True)
    CIL.mkdir(parents=True, exist_ok=True)
    for d in vybrane(jen):
        radky = d["radky"]()
        cesta = TMP / f"{d['soubor']}.jasp"
        cesta.write_bytes(archiv(d, radky))
        over_data(d, radky, cesta)
        shutil.copyfile(cesta, CIL / cesta.name)
        sestav_formaty(d, radky)
        print(f"{cesta.name}: {len(radky)} řádků, {len(d['promenne'])} proměnných; také .sav a .csv")


def sestav_jen_formaty(jen):
    for d in vybrane(jen):
        sestav_formaty(d, d["radky"]())
        print(f"{d['soubor']}: .sav a .csv")


def zkontroluj(jen):
    for d in vybrane(jen):
        radky = d["radky"]()
        cesta = CIL / f"{d['soubor']}.jasp"
        over_data(d, radky, cesta)
        # Obsah archivu porovnáváme po částech; bajty ZIP mohou záviset na verzi knihovny zlib.
        with zipfile.ZipFile(cesta) as a, zipfile.ZipFile(io.BytesIO(archiv(d, radky))) as b:
            assert a.namelist() == b.namelist()
            for nazev in a.namelist():
                if nazev != "internal.sqlite":
                    assert a.read(nazev) == b.read(nazev), f"{cesta.name}: {nazev} neodpovídá generátoru"
        kopie_csv = CIL_CSV / f"{d['soubor']}.csv"
        assert kopie_csv.read_bytes() == csv_text(d, radky).encode("utf-8"), f"{kopie_csv.name}: neodpovídá generátoru"
        over_sav(d, radky, CIL_SPSS / f"{d['soubor']}.sav")
        reseni = CIL_RESENI / f"{d['soubor']}_reseni.jasp"
        if reseni.exists():
            over_data(d, radky, reseni, reseni=True)
        html = reseni.with_suffix(".html")
        if html.exists():
            over_html(html)
        print(f"{d['soubor']}: data .jasp, .sav a .csv v pořádku; řešení {'v pořádku' if reseni.exists() else 'chybí'}"
              f"; výstup .html {'v pořádku' if html.exists() else 'chybí'}")


def ocisti_reseni(jen):
    for d in vybrane(jen):
        cesta = CIL_RESENI / f"{d['soubor']}_reseni.jasp"
        if cesta.exists():
            ocisti(cesta)
            over_soukromi(cesta)
            print(f"{cesta.name}: očištěno")


def tabulky_vysledku(uzel):
    """Projde výsledky analýzy a vrací (název tabulky, řádky)."""
    if isinstance(uzel, dict):
        if isinstance(uzel.get("data"), list) and "schema" in uzel:
            yield uzel.get("name", ""), uzel["data"]
        for klic, hodnota in uzel.items():
            if klic not in ("data", ".meta"):
                yield from tabulky_vysledku(hodnota)


def vypis_csv(slozka, jen):
    slozka.mkdir(parents=True, exist_ok=True)
    vzorce, vysledky = [], []
    for d in vybrane(jen):
        for cesta in (CIL / f"{d['soubor']}.jasp", CIL_RESENI / f"{d['soubor']}_reseni.jasp"):
            if not cesta.exists():
                continue
            _, _, sloupce, data, analyzy = nacti(cesta)
            with open(slozka / f"{cesta.stem}.csv", "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow([s["nazev"] for s in sloupce])
                w.writerows([["NA" if x is None else x for x in r] for r in data])
            vzorce += [[d["soubor"], s["nazev"], s["r"]] for s in sloupce if s["vypocet"]]
            for a in analyzy:
                for tabulka_, radky in tabulky_vysledku(a["results"]):
                    for i, r in enumerate(radky):
                        for klic, x in r.items():
                            x = x.get("value") if isinstance(x, dict) else x
                            if isinstance(x, (int, float)) and not isinstance(x, bool):
                                vysledky.append([d["soubor"], a["id"], tabulka_, i, klic, repr(float(x))])
    for nazev, hlavicka, obsah in (
            ("vzorce", ["soubor", "sloupec", "vzorec"], vzorce),
            ("vysledky", ["soubor", "analyza", "tabulka", "radek", "klic", "hodnota"], vysledky)):
        with open(slozka / f"{nazev}.csv", "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([hlavicka, *obsah])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--formaty", action="store_true", help="jen kopie dat ve formátech SPSS a CSV")
    p.add_argument("--reseni", action="store_true")
    p.add_argument("--prepsat", action="store_true", help="s --reseni přepíše i existující řešení")
    p.add_argument("--ocistit", action="store_true")
    p.add_argument("--csv", type=Path)
    p.add_argument("--jen", nargs="*", help="jen uvedené datasety")
    a = p.parse_args()
    if a.check:
        zkontroluj(a.jen)
    elif a.formaty:
        sestav_jen_formaty(a.jen)
    elif a.reseni:
        sestav_reseni(a.jen, a.prepsat)
    elif a.ocistit:
        ocisti_reseni(a.jen)
    elif a.csv:
        vypis_csv(a.csv, a.jen)
    else:
        sestav(a.jen)


if __name__ == "__main__":
    main()
