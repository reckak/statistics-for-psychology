"""Sestaví společný seznam pro poslechový test výslovnosti a poslechovou stránku.

Spuštění z kořene projektu: py scripts/kontrola-vyslovnosti.py
Vyžaduje Python 3.10+ bez externích knihoven. Neodesílá text k syntéze.

Seznam je redakční výběr ze scénářů kapitol 1–9: každá položka zkouší jiný jev,
od slova je zpravidla jeden tvar a čísla zastupuje několik příkladů na typ.
Slova, u nichž výslovnost závisí na souvislém textu, jsou v seznamu v celé větě.
Zápis je stejný jako ve scénářích; prostřední tečka zde značí nulovou mezeru.
Skript skončí chybou, pokud položka ve scénářích už není, a upozorní na slova
s nulovou mezerou (mimo čísla), která seznam nezastupuje. Nové přepisy dy, ty,
ny bez nulové mezery automaticky nepozná; při úpravách scénářů je doplňte ručně.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

Z = chr(0x200B)
DEST = Path("presentations/kontrolni_scenare")
NAZEV = "vyslovnost"

SEZNAM = {
    "Jména": """Bayesova, Celsia, Everitta, Fahrenheita, Fielda,
        Fisherův, Gelman, Howell, Howellovy, Kramérovo, McNemarův, Newcombův, Pythagorovy,
        Stern, Velčova, Wilsonův, Wilsonovými""",
    "Angličtina a Excel": """ampersand, binom·tečka·dyst, Excelu, kaunt·ifs, kurt,
        norm·tečka·es·tečka·dyst, norm·tečka·es·tečka·inv, online, percentyl·tečka·ink,
        screening, screeningovým, SKEW, smodch·tečka·výběr·tečka·es, softwaru,
        té·tečka·dyst·tečka·dva·té, té·tečka·inv, var·tečka·es""",
    "Značky a zkratky": """alfa, beta, sigma, delta, ypsilon, fí, pí, mí, iks, zed, kvé, há,
        jé, ká, ef, gé, í, chí·kvadrát, em·dé·en, es·dé, kvé·kvé·graf, med á·dé, pé·dé·í,
        pé·hodnota, pé·hodnotě, pé·nula·pět, cé·í, tost, té·test, té·rozdělení, zed·skór,
        zed·skóru, zed·test, á·pé·á, í·kvé·skór""",
    "Skupiny sh a sch": """nes·hodné, s·chodů, s·chopnosti, s·chéma, s·hluky, s·hoda, s·hora,
        s·hrnout, s·hrnutí""",
    "Přepisy dy, ty, ny": """aktyvní, alternatyva, arytmetycký, automatycky, charakteristyce,
        definyce, detektyvky, dyagnostycký, dyagnózou, dyagram, dyskrétní, dystribuční,
        identyfikační, indyviduální, kontyngenční, konzervatyvní, kritycký, kumulatyvní,
        kvantyl, kvartyl, leptokurtycké, manypulujeme, matematycký, mechanyzmus, medyán,
        mezikvartylové, minymální, motyvace, multymodální, negatyvní, normatyvní, ordynální,
        panyky, parametrycký, percentyl, pozityvní, praktycky, predyktoru, problematycké,
        relatyvní, reprezentatyvní, senyjorů, senzityvita, standardyzace, stanyn, statystyka,
        statystycky, subjektyvní, systematycky, technyckou, teoretycky,
        typů, validyta, vinsorizace""",
    "Další cizí slova": """analýza, anorexií, aposteriorní, aproximace, aspirinu, bimodální,
        binomické, entropie, exaktní, exces, faktoriál, homogenyty, hypotéza, inferenční,
        inteligenci, interpretace, intervence, kategoriální, kauzální, koeficient, konjunkční,
        kvaziintervalovém, nominální, operacionalizace, pla·cebem, prevalence, reliability,
        reziduum, robustním, simulace, skóre, specificita, sten, variabilita, zešikmení,
        špičatostí, vydělíme-li""",
    "Celá a řadová čísla": """sedm, devatenácti, dvacet·tři, třiceti·devíti, sto·třicet·čtyři,
        dvě·stě·čtyřicet, třemi·sty·devadesáti·devíti, čtyřem·stům·devadesáti·sedmi,
        tisíc·osmdesát·pět, devatenáct·tisíc·osm·set, deseti·tisících, devadesátý·devátý,
        třicátém·sedmém""",
    "Desetinná a záporná čísla": """nula·celá·pět, nula·celá·nula·pět,
        nula·celá·nula·nula·jedna, nula·celá·nula·nula·nula·čtyři,
        nula·celá·šest·pět·sedm·devět, jedna·celá·devět·šest, jedna·celá·nula·nula,
        dvě·celé·pět·osm, tři·celé·nula·nula, pět·celých·osm·sedm·pět,
        deset·celých·jedna·nula, čtyřicet·jedna·celých·nula·pět, třicet·dva·celých·jedna·pět,
        devadesát·pět·celých·čtyři, sto·čtyři·celých·jedna·dva·pět, minus třicet,
        minus nula·celá·osm·čtyři·jedna, minus jedna·celá·devět·šest""",
    "Násobky a složeniny": "dvakrát, desettisíckrát, dvojnásobek, devadesátipětiprocentní",
    "Slova ověřovaná v celé větě": """Ve skutečné studii ji obvykle spočítat nedokážeme,
        Vraťme se k parkovací studii, Pilotní studie porovnala krátkou intervenci s kontrolní podmínkou,
        Kouenovo dé vztahuje rozdíl průměrů ke směrodatné odchylce jednotlivých hodnot,
        Pro posouzení účinku tréningu ale sledujte dolní úsečku,
        Tomuto postupu se říká Woldův interval, Pro studii Denjelsové vychází nula·celá·dva·pět""",
}

# Spojení, která zastupuje jiná položka seznamu, ačkoli začínají jinak.
ZASTOUPENO = """norm·tečka·dyst, norm·tečka·inv, té·tečka·dyst, té·tečka·inv·tečka·dva·té,
    pé·nula·jedna, pé·nula·čtyři, pé·nula·šest, á·dé, á·dva, á·šest, í·kvé, té·postupu, té·postupy,
    té·skór"""

# Dřívější zápis slova „studie“ zůstává jen ve snímcích, které podle něj byly nahrány.
DRIVEJSI = "s·tudyje, s·tudyji, s·tudyjí, s·tudyjích, s·tudyjní, s·tudyju"

CISLO = re.compile(
    r"(?:minus|nula|cel(?:á|é|ých)|jed(?:en|n\w*)|dv(?:a|ě|ou|ěma)|tř(?:i|í|em|emi)|"
    r"čtyř(?:i|ech|em|mi)?|pět\w*|pát\w*|šest\w*|sedm\w*|osm\w*|dev[ěí]t\w*|devát\w*|"
    r"des[eá]t\w*|\w+náct\w*|\w+cet\w*|\w+cát\w*|\w+desát\w*|st(?:o|a|ě|ům|em|ech|y|u)|set|"
    r"tisíc\w*)"
)


def polozky(text):
    return [" ".join(p.split()).replace("·", Z) for p in text.split(",")]


def nacti_scenare():
    soubory = sorted(Path("presentations").glob("kapitola_0?/*scenar.txt"))
    ocekavane = [f"kapitola_{k:02}" for k in range(1, 10)]
    if [f.parent.name for f in soubory] != ocekavane:
        sys.exit("Nenalezeno právě devět scénářů kapitol 1–9; spusťte skript z kořene projektu.")
    snimky = {}
    for k, f in enumerate(soubory, 1):
        for n, telo in re.findall(
            r"(?ms)^\[Snímek (\d+): .*?\]\n(.*?)(?=^\[Snímek |\Z)", f.read_text("utf8")
        ):
            snimky[k, int(n)] = telo
    return snimky


def vyhledej(polozka, snimky):
    """Počet výskytů bez ohledu na velikost písmen, místa a první věta s položkou."""
    vzor = re.compile(rf"(?<![\w{Z}-]){re.escape(polozka)}(?![\w{Z}-])", re.IGNORECASE)
    pocet, mista, veta = 0, [], ""
    for (k, n), telo in snimky.items():
        nalezy = len(vzor.findall(telo))
        if not nalezy:
            continue
        pocet += nalezy
        mista.append(f"{k}/{n}")
        veta = veta or next(v for v in re.split(r"(?<=[.?!])\s+", telo) if vzor.search(v))
    return pocet, mista, " ".join(veta.split())


def rodina(slovo):
    """Začátek spojení a první tři písmena poslední části: stejné pro běžné pádové tvary."""
    *zacatek, konec = slovo.lower().split(Z)
    return (*zacatek, konec[:3])


def main():
    snimky = nacti_scenare()
    skupiny = list(SEZNAM)
    vyber = [(p, j) for j, text in enumerate(SEZNAM.values()) for p in polozky(text)]
    seznam = [p for p, _ in vyber]
    if len({p.lower() for p in seznam}) != len(seznam):
        sys.exit("Seznam obsahuje opakované položky.")
    radky, chybi = [], []
    for p, j in vyber:
        pocet, mista, veta = vyhledej(p, snimky)
        if pocet:
            radky.append([p, j, pocet, " · ".join(mista), veta])
        else:
            chybi.append(p.replace(Z, "·"))
    if chybi:
        sys.exit("Ve scénářích už není: " + ", ".join(chybi))

    zname = {rodina(p) for p in seznam + polozky(ZASTOUPENO) + polozky(DRIVEJSI)}
    slova = {w.lower() for t in snimky.values() for w in re.findall(rf"[\w{Z}-]+", t) if Z in w}
    nove = sorted(
        w
        for w in slova
        if rodina(w) not in zname and not all(CISLO.fullmatch(c) for c in w.split(Z))
    )

    DEST.mkdir(exist_ok=True, parents=True)
    text = "".join(p + ".\n" for p in seznam)
    (DEST / f"{NAZEV}.txt").write_text(text, "utf8", newline="\n")
    casy = []
    soubor_casu = DEST / "casy.json"
    if soubor_casu.exists():
        c = json.loads(soubor_casu.read_text("utf8"))
        if c["text_sha256"] == hashlib.sha256(text.encode()).hexdigest():
            casy = c["polozky"]
        else:
            print("Pozor: casy.json patří k jinému znění seznamu; stránka je bez přehrávání.")
    data = {"skupiny": skupiny, "radky": radky, "casy": casy, "zvuk": f"{NAZEV}.mp3"}
    sablona = Path(__file__).with_name("kontrola-vyslovnosti.html").read_text("utf8")
    vlozit = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (DEST / "rejstrik.html").write_text(
        sablona.replace("/*DATA*/null", vlozit), "utf8", newline="\n"
    )

    print(f"{NAZEV}.txt: {len(seznam)} položek, {len(text)} znaků; časy: {len(casy)}")
    if nove:
        print("Nezastoupená spojení: " + ", ".join(w.replace(Z, "·") for w in nove))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    main()
