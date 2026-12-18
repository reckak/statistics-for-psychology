"""Sestaví čtyři poslechové testy a místní rejstřík z výkladů kapitol 1–9.
Spuštění z kořene projektu: python scripts/kontrola-vyslovnosti.py
Vyžaduje Python 3.10+ bez externích knihoven. Neodesílá text k syntéze.
Výběr vychází z redakční kontroly současné slovní zásoby. Při dalších
úpravách znovu posuďte zejména nové názvy a jména. Výrazy se nijak
nepřepisují. Stejné řetězce se slučují bez rozlišování významu.
"""

import collections
import html
import json
import re
from pathlib import Path

out = Path("tmp/tts-review")
S = {}
W = collections.defaultdict(list)
Z = "\u200b"
files = sorted(Path("presentations").glob("kapitola_0?/*scenar.txt"))
assert len(files) == 9
for k, f in enumerate(files, 1):
    assert f.parent.name == f"kapitola_{k:02}"
    t = f.read_text("utf8")
    for n, h, b in re.findall(
        r"(?ms)^\[Snímek (\d+): (.*?)\]\n(.*?)(?=^\[Snímek |\Z)", t
    ):
        i = (k, int(n))
        S[i] = (h, b)
        for w in re.findall(r"[\w\u200b-]+", b):
            W[w].append(i)
dest = out / "kontrola"
dest.mkdir(exist_ok=True, parents=True)
# První shoda určí skupinu. Vzory hledají začátek slova včetně skloňovaných tvarů.
groups = [
    (
        "Jména a jejich tvary",
        "bayes|celsia|fahrenheit|cohen|daniels|everitt|fielda|fisher|gelman|howell|kramér|mcnemar|newcomb|pearson|pythagor|stern$|wald|welch|wilson|petr$|petrův|kláry|česku",
    ),
    (
        "Anglická slova a názvy, programy a funkce",
        "screening|skew$|online$|softwar|excel|ampersand|.+tečka.*|kaunt|kurt$|suma$|počet$|průměr$",
    ),
    (
        "Značky, zkratky a mluvené názvy",
        "(?:á|bé|cé|dé|é|ef|gé|há|í|jé|ká|el|em|en|pé|es|té|vé|fí|pí|mí|iks|kvé|zed|sigma|alfa|beta|delta|ypsilon|kum|tost|plus|minus|indexem)$|(?:chí|em|es|kvé|med|pé|sí|té|zed|á|í)\u200b",
    ),
    ("Česká slova se skupinami sh a sch", "(?:ne)?s\u200b(?:h|ch)"),
    (
        "Účelové přepisy a jejich varianty",
        "aktyv|alternaty|arytmet|automat|charakterist|definy|detekty|dyag|dys|identyf|indyvi|kontyng|konzervat|krity|kumulaty|kvantyl|kvartyl|.*kurtyck|manypul|matemat|mechany|medy|mezikvart|minym|motyv|multy|negaty|normaty|ordyn|panyk|percentyl|pozity|prakty|predy|problematy|relaty|reprezentaty|retrospekt|senyj|senzity|standardy|stanyn|statyst|study|subjekty|systematy|techn[iy]ck|teoret|trény|typ$|typů$|typov|typuje|validyt|vinzori|(?:ne)?parametryck",
    ),
    (
        "Další slova k poslechu",
        "sten$|stenu|stenů|modus|modem$|mody$|prevalenc|bit[uyů]$|škál|placeb|analogov|intervalov|stabiln|klasick|analýz|aspirin|hypoté|infarkt|klient|kombina|konstant|laborator|rizik|absolut|anorex|aposteri|aprior|aproxim|bimod|binom|centrál|empir|entrop|ekvival|exak|exces|exklu|experim|expon|extern|extrém|faktori|homogen|histogr|ilustra|inferen|inklu|intelig|interpol|interpret|interven|inverz|kategori|kauz|koefic|konjunk|konstrukt|konven|korig|kritéri|kvazi|lineár|marginál|nelineár|nominál|normali|operac|parametr|polygon|psych|referen|reliab|rezidu|robust|simula|skór|specific|strategi|subtest|sumac|terapi|terapeut|transform|variabil|variač|vizuál|.*procentn|desettisíc|.*výběrov|.*strann|.*násob|pravděpodobnostní|mnohonás|směrodatn|nezávislost|zešikm|špičat|souměrn|.*-li$",
    ),
]
sets = [[] for _ in groups] + [[]]
for w in W:
    for j, (_, r) in enumerate(groups):
        if re.match(r, w.lower()):
            sets[j].append(w)
            break
    else:
        if (
            Z in w
            or re.fullmatch(
                "první.*|druh(?:ý|á|é|ého|ém|ým|ou)|třetí.*|čtvrt[éáý].*|pát[áýé].*|šest[ýáé].*|sedm[ýáé].*|osm[ýáé].*|devadesátý|devát[ýáé].*|desát[ýáé].*|jeden|jedním|jednom|jednoho|jedni|dvěma|dvanáctý|padesátý|stý|stého|stu|stem|set|třemi|čtyřech",
                w.lower(),
            )
            or re.match(
                r"^(?:nula|jedn|dv[ěaou]|tř[ií]|čtyř|pět|šest|sedm|osm|devět|deset|jedenáct|dvanáct|třináct|čtrnáct|patnáct|šestnáct|sedmnáct|osmnáct|devatenáct|dvacet|třicet|čtyřicet|padesát|šedesát|sedmdesát|osmdesát|devadesát|sto|sta|stě|tisíc)(?:a|o|u|é|i|í|em|ích|e|mi|ou|krát)?$",
                w.lower(),
            )
        ):
            sets[-1].append(w)
groups.append(("Čísla", ""))
# Záporné hodnoty i odečítání otestujeme také jako spojení se slovem minus.
for i, (h, b) in S.items():
    for m in re.finditer(r"\b[Mm]inus ([\w\u200b]+)", b):
        if m[1] in sets[-1]:
            if m[0] not in W:
                sets[-1].append(m[0])
            W[m[0]].append(i)
for a in sets:
    a.sort(key=lambda w: w.lower())
short = sets[0] + [
    w
    for w in sets[1] + sets[2] + sets[3] + sets[4] + sets[5]
    if re.match(
        "placeb|screening|SKEW|softwar|online|Excelu|ampersand|.+tečka|kaunt|kurt$|tost|sí\u200b|pé\u200bdé|á\u200bpé|kvé\u200bkvé\u200bgraf$|chí\u200b|í\u200bkvé\u200bskór$|s\u200bchéma|nes\u200bhoduje|statystyka$|studyje$|studyí$|studyju$|panyky|trénynk$|stanyn$|medyán$|senyjoři|Senyjoři|vinzorizace|.*kurtycké|reliability|kvazi|technyckou",
        w,
    )
]
full = [w for group in sets[:-1] for w in group]
english = [
    w
    for w in full
    if re.match(
        "screening|SKEW|online|softwar|Excel|Howell|Bayes|Cohen|Welch|Fisher|Wald|Wilson|Fielda|McNemar|Pearson|Newcomb|Daniels|Stern|Gelman|Everitt",
        w,
    )
]
for name, a in [
    ("01-prvni-poslech", short),
    ("02-vyrazy", full),
    ("03-cisla", sets[-1]),
    ("04-anglictina", english),
]:
    p = dest / (name + ".txt")
    p.write_text("".join(w + ".\n" for w in a), "utf8", newline="\n")
    assert len(set(a)) == len(a) and all(
        t[:-1] in W for t in p.read_text("utf8").splitlines()
    )
    print(name, len(a), p.stat().st_size)
rows = []
for j, items in enumerate(sets):
    for n, w in enumerate(items, 1):
        a = W[w]
        pattern = r"(?<![\w\u200b-])" + re.escape(w) + r"(?![\w\u200b-])"
        ex = next(
            x for x in re.split(r"(?<=[.?!])\s+", S[a[0]][1]) if re.search(pattern, x)
        )
        refs = " · ".join(str(k) + "/" + str(n1) for k, n1 in dict.fromkeys(a))
        rows.append(
            [
                w,
                j,
                short.index(w) + 1 if w in short else 0,
                full.index(w) + 1 if w in full else n,
                len(a),
                refs,
                html.escape(ex),
                english.index(w) + 1 if w in english else 0,
            ]
        )
assert {w for w in W if Z in w} <= set(full + sets[-1])
assert not any(re.match("Hauel|skrínyng|skjú", w, re.IGNORECASE) for w in W)
page = """<!doctype html><html lang="cs"><meta charset="utf-8"><title>Kontrola výslovnosti</title>
<style>body{font:16px/1.5 system-ui;color:#172840;max-width:1220px;margin:2em auto;padding:0 2%}header{position:sticky;top:0;background:#fff;padding:1em 0;border-bottom:2px solid teal}select,input{font:inherit;padding:.45em;margin:.2em}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:.6em;border-bottom:1px solid #ccd;vertical-align:top}td:nth-child(2){min-width:16em;font-weight:600;color:#065c60}summary{cursor:pointer}details{max-width:42em}small{color:#516473}mark{background:#ffdf91}</style>
<h1>Rejstřík výslovnosti · kapitoly 1–9</h1>
<p>Číslo vlevo odpovídá řádku ve zvoleném souboru. Rozbalením odkazu na snímek zobrazíte první větu s výrazem a všechna místa výskytu ve tvaru kapitola/snímek. Prostřední tečka zde zviditelňuje nulovou mezeru. Do syntézy vložte původní TXT.</p>
<header><select id="file"><option>01 · První poslech</option><option>02 · Výrazy</option><option>03 · Čísla</option><option>04 · Angličtina</option></select><select id="group"><option value="-1">Všechny skupiny</option></select><input id="q" placeholder="Hledat výraz nebo 9/19"><b id="count"></b></header>
<table><thead><tr><th>Řádek</th><th>Zápis</th><th>Výskytů</th><th>Snímky a věta</th></tr></thead><tbody id="results"></tbody></table>
<script>const data=DATA, groups=GROUPS;const el=id=>document.getElementById(id);groups.forEach(([g],i)=>el('group').add(new Option(g,i)));
function clean(x){return x.toLowerCase().replaceAll('\u200b','').replaceAll(' ','')}
function render(){let f=el('file').selectedIndex,g=+el('group').value,v=clean(el('q').value);
let idx=[2,3,3,7][f];let a=data.filter(([w,j,n,l,c,r,e,en])=>(f===0?n:f===1?j<6:f===2?j===6:en)&&(g<0||j===g)&&(clean(w).includes(v)||r.split(' · ').includes(v))).sort((a,b)=>a[idx]-b[idx]);el('count').textContent=a.length+' položek';
el('results').innerHTML=a.map(([w,j,n,l,c,r,e,en])=>'<tr><td>'+(f===3?en:f?l:n)+'</td><td>'+w.replaceAll('\u200b','·')+'</td><td>'+c+'</td><td><details><summary>'+r.split(' · ')[0]+' &nbsp; <small>'+groups[j][0]+'</small></summary>'+e.replaceAll('\u200b','·')+'<p><small>'+r+'</small></p></details></td></tr>').join('')}
el('file').onchange=()=>{el('group').value=-1;render()};el('group').onchange=el('q').oninput=render;render()</script></html>"""
(dest / "rejstrik.html").write_text(
    page.replace("DATA", json.dumps(rows, ensure_ascii=False)).replace(
        "GROUPS", json.dumps([[label] for label, _ in groups], ensure_ascii=False)
    ),
    "utf8",
)
