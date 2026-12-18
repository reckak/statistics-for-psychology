"""Určí začátek a konec každé položky v nahrávce poslechového testu výslovnosti.

Spuštění z kořene projektu (nahrávka je presentations/kontrolni_scenare/vyslovnost.mp3):
  py scripts/kontrola-vyslovnosti-casy.py --slova casovani.json
  py scripts/kontrola-vyslovnosti-casy.py            (bez časování, podle pauz ve zvuku)

Časování slov je seznam položek {text, startSeconds, endSeconds}, případně objekt
s klíčem wordTimings. Bez něj se použijí pauzy nalezené nástrojem ffmpeg (cesta
v proměnné FFMPEG, jinak PATH); délku a práh ticha lze změnit. Nesouhlasí-li slova
nebo počet úseků se seznamem, skript skončí chybou a casy.json nezapíše. Shoda
počtu úseků podle pauz sama nedokládá správné přiřazení: ověřte ho na stránce.
Potom znovu spusťte scripts/kontrola-vyslovnosti.py, který časy vloží do stránky.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path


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


def podle_pauz(zvuk, pocet, prah, ticho):
    ffmpeg = os.environ.get("FFMPEG", "ffmpeg")
    vystup = subprocess.run(
        [ffmpeg, "-hide_banner", "-nostdin", "-i", str(zvuk), "-af",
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
        casy = podle_slov(radky, slova)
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
