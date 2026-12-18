"""Určí začátek a konec každé položky v nahrávce poslechového testu výslovnosti.

Spuštění z kořene projektu (nahrávka je presentations/kontrolni_scenare/vyslovnost.mp3):
  py scripts/kontrola-vyslovnosti-casy.py --slova casovani.json
  py scripts/kontrola-vyslovnosti-casy.py            (bez časování, podle pauz ve zvuku)

Časování slov je seznam položek {text, startSeconds, endSeconds}, případně objekt
s klíčem wordTimings. Určí pořadí a přibližné časy; přesné hranice se hledají ve
zvuku. Bez časování se použijí jen pauzy ve zvuku; délku a práh ticha lze změnit.
Obojí vyžaduje ffmpeg (cesta v proměnné FFMPEG, jinak PATH). Nesouhlasí-li slova
nebo počet úseků se seznamem, skript skončí chybou a casy.json nezapíše. Shoda
počtu úseků podle pauz sama nedokládá správné přiřazení: ověřte ho na stránce.
Potom znovu spusťte scripts/kontrola-vyslovnosti.py, který časy vloží do stránky.
"""

import argparse
import array
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")


def cisty(text):
    return re.sub(r"[\W_]+", "", text.lower())


def podle_slov(radky, slova):
    """Přiřadí slova k řádkům podle souvislého pořadí znaků."""
    casy, k = [], 0
    for cislo, radek in enumerate(radky, 1):
        cil, text, usek = cisty(radek), "", []
        while text != cil:
            if k == len(slova):
                sys.exit(f"Časování končí před řádkem {cislo} ({radek}).")
            w = slova[k]
            k += 1
            if not cisty(w["text"]):
                continue
            text += cisty(w["text"])
            usek.append(w)
            if not cil.startswith(text):
                sys.exit(f"Řádek {cislo} ({radek}) nesouhlasí s časováním: {text!r}.")
        casy.append([usek[0]["startSeconds"], usek[-1]["endSeconds"]])
    zbytek = [w["text"] for w in slova[k:] if cisty(w["text"])]
    if zbytek:
        sys.exit("Časování má slova navíc: " + " ".join(zbytek[:10]))
    return casy


def zpresni(casy, zvuk, prah):
    """Posune hranice položek z časování služby na skutečné pauzy v nahrávce.

    Služba udává začátek slova až o 0,3 s později, než zazní; nová položka začíná
    mezi udaným koncem předchozí a udaným začátkem další. Z tichých míst v tomto
    okně se vybere dlouhé a blízké udanému konci, aby se hranicí nestal závěr
    hlásky uvnitř slova (be-ta). Začátek se pak posune zpět přes slabou souhlásku,
    která na slovo plynule navazuje (f), nejvýš k nejbližšímu tichu o 12 dB pod
    prahem; závěrečné t předchozí položky před tímto tichem zůstane u ní.
    """
    hz, krok = 16000, 160  # okna 10 ms
    pcm = array.array("h", subprocess.run(
        [FFMPEG, "-v", "error", "-nostdin", "-i", str(zvuk), "-ac", "1", "-ar", str(hz),
         "-f", "s16le", "-"], capture_output=True, check=True,
    ).stdout)
    mez = (32768 * 10 ** (prah / 20)) ** 2 * krok
    jemna = mez / 10 ** 1.2
    sila = [sum(x * x for x in pcm[i:i + krok]) for i in range(0, len(pcm) - krok + 1, krok)]
    pauzy, od = [], None
    for i, x in enumerate([*sila, mez]):
        if x < mez and od is None:
            od = i
        elif x >= mez and od is not None:
            if i - od >= 2:
                pauzy.append((od, i))
            od = None
    nove, bez_pauzy = [list(c) for c in casy], []
    for i in range(len(casy) - 1):
        konec, zacatek = casy[i][1] * 100, casy[i + 1][0] * 100
        vhodne = [p for p in pauzy if konec - 15 <= p[1] <= zacatek + 10]
        if vhodne:
            a, b = max(vhodne, key=lambda p: p[1] - p[0] - 0.5 * abs(p[1] - konec))
        else:
            a, b = int(konec - 12), int(zacatek + 5)
            bez_pauzy.append(f"{i + 1}/{i + 2}")
        dno = min(range(a, max(a + 1, b - 2)), key=lambda j: sum(sila[j:j + 3])) + 1
        z = b
        while z > dno and sila[z - 1] >= jemna:
            z -= 1
        k = z
        while k > a and sila[k - 1] < jemna:
            k -= 1
        nove[i][1], nove[i + 1][0] = k / 100, z / 100
    nove[-1][1] = min(nove[-1][1], round(len(pcm) / hz, 3))
    if bez_pauzy:
        print("Bez zřetelné pauzy, ověřte poslechem řádky: " + ", ".join(bez_pauzy))
    return nove


def podle_pauz(zvuk, pocet, prah, ticho):
    vystup = subprocess.run(
        [FFMPEG, "-hide_banner", "-nostdin", "-i", str(zvuk), "-af",
         f"silencedetect=noise={prah}dB:d=0.05", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf8", errors="replace", check=True,
    ).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", vystup).groups()
    delka = int(h) * 3600 + int(m) * 60 + float(s)
    pauzy = [
        (max(0.0, float(a)), float(b))
        for a, b in re.findall(
            r"silence_start: (-?[\d.]+).*?silence_end: ([\d.]+)", vystup, re.DOTALL
        )
    ]

    def useky(nejmene):
        casy, od = [], 0.0
        # Ticho na samém začátku a konci nahrávky není hranicí mezi položkami.
        for a, b in [*(p for p in pauzy if p[1] - p[0] >= nejmene), (delka, delka)]:
            if a - od > 0.05:
                casy.append([round(od, 3), round(a, 3)])
            od = b
        return casy

    casy = useky(ticho)
    if len(casy) != pocet:
        prehled = ", ".join(f"{d / 100:.2f} s: {len(useky(d / 100))}" for d in range(10, 105, 10))
        sys.exit(
            f"Podle pauz od {ticho} s vychází {len(casy)} úseků místo {pocet}. "
            f"Počty pro jiné --ticho: {prehled}."
        )
    return casy


def main():
    p = argparse.ArgumentParser(description="Časy položek poslechového testu výslovnosti")
    p.add_argument("--slozka", type=Path, default=Path("presentations/kontrolni_scenare"))
    p.add_argument("--slova", type=Path, help="JSON s časováním slov ze služby")
    p.add_argument("--ticho", type=float, default=0.3, help="nejkratší pauza mezi položkami (s)")
    p.add_argument("--prah", type=float, default=-40, help="hlasitost považovaná za ticho (dB)")
    a = p.parse_args()
    # Otisk se počítá z textu s konci řádků LF; Git je může při stažení změnit na CRLF.
    text = (a.slozka / "vyslovnost.txt").read_text("utf8")
    radky = text.splitlines()
    zvuk = a.slozka / "vyslovnost.mp3"
    if not zvuk.exists():
        sys.exit(f"Chybí nahrávka {zvuk}.")
    if a.slova:
        slova = json.loads(a.slova.read_text("utf8"))
        slova = slova["wordTimings"] if isinstance(slova, dict) else slova
        casy = zpresni(podle_slov(radky, slova), zvuk, a.prah)
    else:
        casy = podle_pauz(zvuk, len(radky), a.prah, a.ticho)
    for i, (od, do) in enumerate(casy):
        if not od < do or (i and od < casy[i - 1][1] - 0.01):
            sys.exit(f"Časy řádku {i + 1} ({radky[i]}) nejsou vzestupné: {od}–{do}.")
    vysledek = {
        "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
        "zvuk_sha256": hashlib.sha256(zvuk.read_bytes()).hexdigest(),
        "zdroj": "časování slov" if a.slova else "pauzy ve zvuku",
        "polozky": casy,
    }
    (a.slozka / "casy.json").write_text(
        json.dumps(vysledek, ensure_ascii=False) + "\n", "utf8", newline="\n"
    )
    print(f"{len(casy)} položek, poslední končí v čase {casy[-1][1]:.2f} s")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    sys.stderr.reconfigure(encoding="utf8")
    main()
