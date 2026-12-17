# Companion workbook for the chapter 5 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_05/kapitola_05_pravdepodobnost_cviceni.xlsx
#
# Layout follows the exercise workbooks of chapters 9, 10, 2 and 3 (Prehled sheet, then one sheet per task): title as a
# question, context in row 2, task text and "Potřebné vztahy" with native Excel equations in column A, inputs in C:E,
# a yellow work area (G labels, H:I values) whose numbered rows mirror the step-by-step solution (Q labels, R:S values,
# formula text, "Shoda s kroky"), empty yellow work tables (K:O) of the same shape as the finished helper tables in the
# solution block (from column V), green check rows ("Kontrola") at the end of the solution and "Postup a
# interpretace" below. U3 also has a solution chart of the binomial distribution to the right of its helper table.
# Equations are native Excel equations (OMML in drawing text boxes) with alternative text.
#
# Build: desktop Excel for Windows in its own hidden instance (pywin32 COM), Czech formulas through FormulaLocal.
# pywin32 calls Excel with the user locale, so number formats are written in Czech notation ('0,000', '# ##0').
# Steps: Excel builds stage1.xlsx in tmp/ -> equations are injected into the package (stdlib zipfile) -> a second
# hidden Excel instance recalculates, verifies equations, formula errors, empty yellow cells, mirrored labels and
# checks, compares all solution values with an independent pure-Python computation and saves the final file; only
# then is the target replaced. The target is not touched when any step fails. Only the own Excel instance is closed.
#
# Run from the project root (Windows, desktop Excel with Czech formula names, Python 3 with pywin32):
#   py scripts/kapitola_05-prezentace-cviceni.py           build and verify, then replace the target
#   py scripts/kapitola_05-prezentace-cviceni.py --check   open the existing target, recalculate and verify only
import argparse, json, math, os, re, shutil, sys, zipfile
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_05/kapitola_05_pravdepodobnost_cviceni.xlsx')
ap.add_argument('--check', action='store_true', help='verify the existing workbook without rebuilding it')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter05-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

INK, BLUE, YELLOW, SOL, CHECK, GREY, WHITE, HELP = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'E2EFDA', '576574', 'FFFFFF', 'EEF5FB'


def bgr(hexrgb):
    r, g, b = int(hexrgb[0:2], 16), int(hexrgb[2:4], 16), int(hexrgb[4:6], 16)
    return r + 256 * g + 65536 * b


# Number formats (Czech notation, see the header).
F0, F2, F3, F4, F5, F8, FE, FT = '0', '0,00', '0,000', '0,0000', '0,00000', '0,00000000', '0,00E+00', '# ##0'

# ---------------------------------------------------------------------------------------------------------------
# Equations (OMML). Notation of the textbook: italic P, A, B, X, n, k, p, z; upright π, μ, σ; A′ = opačný jev.
SZ = 1300


def rp(i):
    return (f'<a:rPr lang="cs-CZ" sz="{SZ}" i="{i}"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
            '<a:latin typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/>'
            '<a:ea typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/></a:rPr>')


CTRL = f'<m:ctrlPr>{rp(1)}</m:ctrlPr>'
def R(t): return f'<m:r>{rp(1)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'                     # italic symbol
def N(t): return f'<m:r><m:rPr><m:nor/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'  # normal text
def M(t): return f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'
def F(a, b): return f'<m:f><m:fPr>{CTRL}</m:fPr><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'
def SUP(e, s): return f'<m:sSup><m:sSupPr>{CTRL}</m:sSupPr><m:e>{e}</m:e><m:sup>{s}</m:sup></m:sSup>'
def RAD(e): return f'<m:rad><m:radPr><m:degHide m:val="1"/>{CTRL}</m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'
def PAR(e): return f'<m:d><m:dPr>{CTRL}</m:dPr><m:e>{e}</m:e></m:d>'
def BIN(a, b): return (f'<m:d><m:dPr>{CTRL}</m:dPr><m:e><m:f><m:fPr><m:type m:val="noBar"/>{CTRL}</m:fPr>'
                       f'<m:num>{a}</m:num><m:den>{b}</m:den></m:f></m:e></m:d>')


A, B, X_, n_, k_ = R('A'), R('B'), R('X'), R('n'), R('k')
AP = R('A') + M('′')
PI, MU, SG = M('π'), M('μ'), M('σ')
ONEPI = PAR(M('1') + N(' − ') + PI)
def P(*parts): return R('P') + PAR(''.join(parts))
def OP(s): return N(f' {s} ')


EQ_COND = dict(lines=[P(A, OP('|'), B) + OP('=') + F(P(A, OP('∩'), B), P(B))], rows=3,
               alt='P(A | B) = P(A ∩ B) / P(B)')
EQ_ADD = dict(lines=[P(A, OP('∪'), B) + OP('=') + P(A) + OP('+') + P(B) + OP('−') + P(A, OP('∩'), B)], rows=2,
              alt='P(A ∪ B) = P(A) + P(B) − P(A ∩ B)')
EQ_IND = dict(lines=[P(A, OP('∩'), B) + OP('=') + P(A) + OP('×') + P(B)], rows=2, alt='P(A ∩ B) = P(A) × P(B)')
EQ_TOT = dict(lines=[P(B) + OP('=') + P(A) + OP('×') + P(B, OP('|'), A),
                     N('          + ') + P(AP) + OP('×') + P(B, OP('|'), AP)], rows=3,
              alt='P(B) = P(A) × P(B | A) + P(A′) × P(B | A′)')
EQ_BAY = dict(lines=[P(A, OP('|'), B) + OP('=') + F(P(A) + OP('×') + P(B, OP('|'), A), P(B))], rows=3,
              alt='P(A | B) = P(A) × P(B | A) / P(B)')
EQ_PPV = dict(lines=[N('prediktivní hodnota pozitivního testu'), N('= ') + F(N('správně pozitivní'), N('pozitivní celkem'))],
              rows=4, alt='prediktivní hodnota pozitivního testu = správně pozitivní / pozitivní celkem')
EQ_COMB = dict(lines=[BIN(n_, k_) + OP('=') + F(n_ + M('!'), k_ + M('!') + OP('×') + PAR(n_ + OP('−') + k_) + M('!'))],
               rows=3, alt='(n nad k) = n! / (k! × (n − k)!)')
EQ_BINOM = dict(lines=[P(X_, OP('='), k_) + OP('=') + BIN(n_, k_) + OP('×') + SUP(PI, k_) + OP('×')
                       + SUP(ONEPI, n_ + N(' − ') + k_)], rows=3,
                alt='P(X = k) = (n nad k) × π^k × (1 − π)^(n − k)')
EQ_MS = dict(lines=[MU + OP('=') + n_ + OP('×') + PI, SG + OP('=') + RAD(n_ + OP('×') + PI + OP('×') + ONEPI)], rows=3,
             alt='μ = n × π; σ = odmocnina z (n × π × (1 − π))')
EQ_GE_SUM = dict(lines=[P(X_, OP('≥'), k_) + OP('=') + P(X_, OP('='), k_) + N(' + … + ') + P(X_, OP('='), n_)], rows=2,
                 alt='P(X ≥ k) = P(X = k) + … + P(X = n)')
EQ_GE_COMP = dict(lines=[P(X_, OP('≥'), k_) + N(' = 1 − ') + P(X_, OP('≤'), k_ + N(' − ') + M('1'))], rows=2,
                  alt='P(X ≥ k) = 1 − P(X ≤ k − 1)')
EQ_APPROX = dict(lines=[n_ + OP('×') + PI + N(' ≥ 10   a zároveň'), n_ + OP('×') + ONEPI + N(' ≥ 10')], rows=3,
                 alt='n × π ≥ 10 a zároveň n × (1 − π) ≥ 10')
EQ_Z = dict(lines=[R('z') + OP('=') + F(N('hranice − ') + MU, SG)], rows=3, alt='z = (hranice − μ) / σ')
EQ_PROP = dict(lines=[R('p') + OP('=') + F(k_, n_),
                      N('směrodatná odchylka podílu = ') + RAD(F(PI + OP('×') + ONEPI, n_))], rows=5,
               alt='p = k / n; směrodatná odchylka podílu = odmocnina z (π × (1 − π) / n)')
LEG_BINOM = ('*n* = počet pokusů; *k* = počet úspěchů; π = pravděpodobnost úspěchu v jednom pokusu; *X* = počet '
             'úspěchů (náhodná proměnná).')

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications. Formulas are functions of a context X (see Ctx) and return Czech FormulaLocal strings.
# Items: ('h', text) = heading of a part, ('step', dict) = one numbered step (same row in work area and solution).
# Texts use a light markup: *…* italic, _{…} subscript, ^{…} superscript.
POSTUP_STEPS = ('Každý žlutý řádek je jeden mezivýsledek; stejný řádek řešení po krocích ukazuje jeho hodnotu.')
SHEETS = []


def step(id_, label, f, fmt):
    return ('step', dict(id=id_, label=label, f=f if isinstance(f, list) else [f], fmt=fmt))


# --- U1: contingency table ---------------------------------------------------------------------------------------
SHEETS.append(dict(
    name='U1_tabulka', title='Úkol 1: Skládají zkoušku napoprvé častěji studenti s přípravným kurzem?',
    sub='Modelový soubor 160 studentů: absolvování nepovinného přípravného kurzu a výsledek zkoušky napoprvé (počty studentů).',
    inhead=['Skupina', 'Složil', 'Nesložil'],
    inputs=[('kurz', 'Absolvoval přípravný kurz', [48, 16], F0), ('bez', 'Bez přípravného kurzu', [54, 42], F0)],
    vals=['Výsledek'],
    text=['U 160 studentů jsme zaznamenali, zda absolvovali nepovinný přípravný kurz a zda složili zkoušku napoprvé '
          '(tabulka v C3:E5: řádky = kurz, sloupce = výsledek zkoušky). Náhodně vybereme jednoho z nich; každý má '
          'stejnou pravděpodobnost.',
          'Úkol 1. a) Spočítejte okraje tabulky a marginální pravděpodobnosti *P*(složil) a *P*(kurz). b) Určete '
          'společnou pravděpodobnost *P*(kurz ∩ složil). c) Určete *P*(složil | kurz), *P*(kurz | složil) '
          'a *P*(složil | bez kurzu). Proč se první dvě liší? d) Určete *P*(kurz ∪ složil) dvěma způsoby. e) Jsou '
          'jevy „kurz“ a „složil“ v tomto souboru nezávislé? f) Lze usoudit, že kurz zvyšuje pravděpodobnost úspěchu?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti. ' + POSTUP_STEPS + ' Nejprve sečtěte okraje tabulky. '
            'Společnou a marginální pravděpodobnost dělíme celkovým počtem studentů, podmíněnou součtem řádku nebo '
            'sloupce podmínky. Výpočet nepotřebuje žádnou zvláštní funkci.'),
    zdroj='Zdroj: modelová data vytvořená pro tuto výuku, nejde o skutečnou studii.',
    eqs=[dict(EQ_COND, legend='*P*(*A* | *B*) = podmíněná pravděpodobnost jevu *A* za podmínky *B*; *A* ∩ *B* = oba jevy '
                              'zároveň. V počtech: pole tabulky / součet řádku nebo sloupce podmínky. Odtud součinové '
                              'pravidlo *P*(*A* ∩ *B*) = *P*(*B*) × *P*(*A* | *B*).'),
         dict(EQ_ADD, legend='Součtové pravidlo; *A* ∪ *B* = alespoň jeden z jevů. Průnik odečítáme, jinak bychom jej '
                             'započítali dvakrát. Opačný jev: *P*(*A*′) = 1 − *P*(*A*).'),
         dict(EQ_IND, legend='Jevy *A* a *B* jsou nezávislé právě tehdy, když platí tato rovnost; při *P*(*B*) > 0 '
                             'ekvivalentně *P*(*A* | *B*) = *P*(*A*).')],
    items=[
        ('h', 'a) Okraje tabulky a marginální pravděpodobnosti'),
        step('s_kurz', 'Studenti s kurzem = složil + nesložil', lambda X: f'={X.inp("kurz", 0)}+{X.inp("kurz", 1)}', F0),
        step('s_bez', 'Studenti bez kurzu = složil + nesložil', lambda X: f'={X.inp("bez", 0)}+{X.inp("bez", 1)}', F0),
        step('s_slozil', 'Studenti, kteří složili = s kurzem + bez kurzu', lambda X: f'={X.inp("kurz", 0)}+{X.inp("bez", 0)}', F0),
        step('celkem', 'Celkem = studenti s kurzem + studenti bez kurzu', lambda X: f'={X.s("s_kurz")}+{X.s("s_bez")}', F0),
        step('p_slozil', '*P*(složil) = studenti, kteří složili / celkem', lambda X: f'={X.s("s_slozil")}/{X.s("celkem")}', F4),
        step('p_kurz', '*P*(kurz) = studenti s kurzem / celkem', lambda X: f'={X.s("s_kurz")}/{X.s("celkem")}', F4),
        ('h', 'b) Společná pravděpodobnost: pole tabulky dělíme celkem'),
        step('p_prunik', '*P*(kurz ∩ složil) = pole „kurz, složil“ / celkem', lambda X: f'={X.inp("kurz", 0)}/{X.s("celkem")}', F4),
        ('h', 'c) Podmíněné pravděpodobnosti: dělíme součtem podmínky'),
        step('c_s_k', '*P*(složil | kurz) = pole „kurz, složil“ / studenti s kurzem',
             lambda X: f'={X.inp("kurz", 0)}/{X.s("s_kurz")}', F4),
        step('c_k_s', '*P*(kurz | složil) = pole „kurz, složil“ / studenti, kteří složili',
             lambda X: f'={X.inp("kurz", 0)}/{X.s("s_slozil")}', F4),
        step('c_s_b', '*P*(složil | bez kurzu) = pole „bez kurzu, složil“ / studenti bez kurzu',
             lambda X: f'={X.inp("bez", 0)}/{X.s("s_bez")}', F4),
        ('h', 'd) Sjednocení dvěma způsoby'),
        step('u_pocty', '*P*(kurz ∪ složil) = tři pole kromě „bez kurzu, nesložil“ / celkem',
             lambda X: f'=({X.inp("kurz", 0)}+{X.inp("kurz", 1)}+{X.inp("bez", 0)})/{X.s("celkem")}', F4),
        step('u_pravidlo', 'Součtové pravidlo: *P*(kurz) + *P*(složil) − *P*(kurz ∩ složil)',
             lambda X: f'={X.s("p_kurz")}+{X.s("p_slozil")}-{X.s("p_prunik")}', F4),
        ('h', 'e) Nezávislost'),
        step('soucin', 'Součin *P*(kurz) × *P*(složil)', lambda X: f'={X.s("p_kurz")}*{X.s("p_slozil")}', F4),
        step('rozdil', 'Společná pravděpodobnost − součin (při nezávislosti 0)',
             lambda X: f'={X.s("p_prunik")}-{X.s("soucin")}', F4),
    ],
    check_head='Kontrola jiným postupem',
    checks=[('SUMA (SUM)(D4:E5) = celkem', [lambda X: '=SUMA($D$4:$E$5)'], [lambda X: X.s('celkem')], F0, 'k_suma'),
            ('součinové pravidlo *P*(kurz) × *P*(složil | kurz) = *P*(kurz ∩ složil)',
             [lambda X: f'={X.s("p_kurz")}*{X.s("c_s_k")}'], [lambda X: X.s('p_prunik')], F4, 'k_soucin'),
            ('opačný jev 1 − *P*(bez kurzu ∩ nesložil) = *P*(kurz ∪ složil)',
             [lambda X: f'=1-{X.inp("bez", 1)}/{X.s("celkem")}'], [lambda X: X.s('u_pocty')], F4, 'k_opacny')],
    interp=('a) Okraje tabulky: s kurzem 48 + 16 = 64 studentů, bez kurzu 54 + 42 = 96, zkoušku složilo 48 + 54 = 102 '
            'studentů, celkem 160. Marginální pravděpodobnosti čteme z okraje tabulky: *P*(složil) = 102 / 160 ≈ 0,638 '
            'a *P*(kurz) = 64 / 160 = 0,400. b) Společná pravděpodobnost *P*(kurz ∩ složil) = 48 / 160 = 0,300: vnitřní '
            'pole dělíme celkem. c) Podmíněné pravděpodobnosti dělí pole součtem podmínky: *P*(složil | kurz) = '
            '48 / 64 = 0,750, *P*(kurz | složil) = 48 / 102 ≈ 0,471 a *P*(složil | bez kurzu) = 54 / 96 ≈ 0,563. První '
            'dvě mají stejný čitatel, ale jiný celek: jednou se ptáme, jaká část absolventů kurzu zkoušku složila, '
            'podruhé jaká část úspěšných kurz absolvovala. d) Sjednocení z počtů: (48 + 16 + 54) / 160 = 118 / 160 ≈ '
            '0,738; součtovým pravidlem 0,400 + 0,638 − 0,300 = 0,738. Totéž dává opačný jev: 1 − 42 / 160. e) Jevy '
            '„kurz“ a „složil“ v tomto souboru nezávislé nejsou: *P*(složil | kurz) = 0,750 se liší od *P*(složil) ≈ '
            '0,638 i od *P*(složil | bez kurzu) ≈ 0,563 a společná pravděpodobnost 0,300 je vyšší než součin '
            '0,400 × 0,6375 = 0,255. f) Tabulka ukazuje souvislost v tomto souboru, ne účinek kurzu: do kurzu se mohli '
            'přihlásit studenti motivovanější nebo lépe připravení už předem. O příčině by vypovídalo spíše náhodné '
            'přiřazení ke kurzu. Navíc jde o jeden soubor; v jiném výběru by podíly vyšly trochu jinak.'),
))

# --- U2: screening, natural frequencies and Bayes' theorem (two tests side by side) ----------------------------
SHEETS.append(dict(
    name='U2_screening', title='Úkol 2: Jak pravděpodobný je nádor u ženy s pozitivní mamografií?',
    sub='Učebnicová ilustrace podle Howella: ženy ve věku 40 let, výskyt zhoubného nádoru prsu a výsledky mamografie.',
    inhead=['Vstup', 'Původní test', 'Zlepšený test'],
    inputs=[('N', 'Počet žen (přirozené četnosti)', [100000, 100000], FT),
            ('prev', 'Prevalence: *P*(nádor)', [0.01, 0.01], F3),
            ('sens', 'Senzitivita: *P*(pozitivní | nádor)', [0.8, 0.8], F3),
            ('fp', '*P*(pozitivní | bez nádoru)', [0.096, 0.05], F3)],
    vals=['Původní test', 'Zlepšený test (d)'],
    text=['Ve věku 40 let má zhoubný nádor prsu 1 % žen. Mamografie je pozitivní u 80 % žen s nádorem a u 9,6 % žen '
          'bez nádoru. Sloupec D obsahuje vstupy původního testu, sloupec E zlepšeného testu z části d); liší se jen '
          'podílem pozitivních výsledků u žen bez nádoru.',
          'Úkol 2. a) Sestavte přirozené četnosti pro 100 000 žen. b) Jaká je pravděpodobnost nádoru u ženy s pozitivní '
          'mamografií? Ověřte ji úplnou pravděpodobností a Bayesovou větou. c) Proč je výsledek tak nízký, když test '
          'zachytí 80 % žen s nádorem? d) Jak se výsledek změní, sníží-li se podíl pozitivních výsledků u žen bez '
          'nádoru na 5 %? e) Určete i prediktivní hodnotu negativního testu.'],
    postup=('Postup: počítejte po krocích ve žluté oblasti, ve sloupci H pro původní test a ve sloupci I pro zlepšený '
            'test. ' + POSTUP_STEPS + ' Výpočet používá jen sčítání, odčítání, násobení a dělení.'),
    zdroj='Zdroj: Howell (2013), s. 135, úlohy 5.36–5.38. Česká adaptace; část e) je doplněna.',
    eqs=[dict(EQ_TOT, legend='Úplná pravděpodobnost. *A* = nádor, *A*′ = bez nádoru (opačný jev), *B* = pozitivní '
                             'výsledek; *P*(*B* | *A*) = senzitivita, *P*(*B* | *A*′) = podíl pozitivních mezi ženami '
                             'bez nádoru.'),
         dict(EQ_BAY, legend='Bayesova věta: čitatel je jedna cesta stromem (nádor a pozitivní výsledek), jmenovatel '
                             '*P*(*B*) součet všech cest k pozitivnímu výsledku.'),
         dict(EQ_PPV, legend='Totéž v přirozených četnostech; obdobně prediktivní hodnota negativního testu = správně '
                             'negativní / negativní celkem.')],
    items=[
        ('h', 'a) Přirozené četnosti'),
        step('nador', 'Ženy s nádorem = počet žen × prevalence', lambda X: f'={X.inp("N")}*{X.inp("prev")}', FT),
        step('bez', 'Ženy bez nádoru = počet žen − ženy s nádorem', lambda X: f'={X.inp("N")}-{X.s("nador")}', FT),
        step('sp', 'Správně pozitivní = ženy s nádorem × senzitivita', lambda X: f'={X.s("nador")}*{X.inp("sens")}', FT),
        step('fn', 'Falešně negativní = ženy s nádorem − správně pozitivní', lambda X: f'={X.s("nador")}-{X.s("sp")}', FT),
        step('fpos', 'Falešně pozitivní = ženy bez nádoru × *P*(pozitivní | bez nádoru)',
             lambda X: f'={X.s("bez")}*{X.inp("fp")}', FT),
        step('sn', 'Správně negativní = ženy bez nádoru − falešně pozitivní', lambda X: f'={X.s("bez")}-{X.s("fpos")}', FT),
        step('poz', 'Pozitivní celkem = správně pozitivní + falešně pozitivní', lambda X: f'={X.s("sp")}+{X.s("fpos")}', FT),
        step('neg', 'Negativní celkem = falešně negativní + správně negativní', lambda X: f'={X.s("fn")}+{X.s("sn")}', FT),
        ('h', 'b) Prediktivní hodnota pozitivního testu a ověření Bayesovou větou'),
        step('ppv', '*P*(nádor | pozitivní) = správně pozitivní / pozitivní celkem', lambda X: f'={X.s("sp")}/{X.s("poz")}', F4),
        step('cesta1', 'Cesta přes nádor: *P*(nádor) × *P*(pozitivní | nádor)', lambda X: f'={X.inp("prev")}*{X.inp("sens")}', F5),
        step('cesta2', 'Cesta bez nádoru: (1 − *P*(nádor)) × *P*(pozitivní | bez nádoru)',
             lambda X: f'=(1-{X.inp("prev")})*{X.inp("fp")}', F5),
        step('ppoz', 'Úplná pravděpodobnost *P*(pozitivní) = součet obou cest', lambda X: f'={X.s("cesta1")}+{X.s("cesta2")}', F5),
        step('bayes', 'Bayesova věta: cesta přes nádor / *P*(pozitivní)', lambda X: f'={X.s("cesta1")}/{X.s("ppoz")}', F4),
        ('h', 'e) Prediktivní hodnota negativního testu'),
        step('npv', '*P*(bez nádoru | negativní) = správně negativní / negativní celkem',
             lambda X: f'={X.s("sn")}/{X.s("neg")}', F4),
        step('spec', 'Pro srovnání specificita = 1 − *P*(pozitivní | bez nádoru)', lambda X: f'=1-{X.inp("fp")}', F3),
    ],
    check_head='Kontrola jiným postupem',
    checks=[('SUMA (SUM)(kroky 3 až 6) = počet žen',
             [lambda X, c=c: f'=SUMA({X.s("sp", c)}:{X.s("sn", c)})' for c in (0, 1)],
             [lambda X, c=c: X.inp('N', c) for c in (0, 1)], FT, 'k_suma'),
            ('pozitivní celkem / počet žen = úplná pravděpodobnost (krok 12)',
             [lambda X, c=c: f'={X.s("poz", c)}/{X.inp("N", c)}' for c in (0, 1)],
             [lambda X, c=c: X.s('ppoz', c) for c in (0, 1)], F5, 'k_uplna'),
            ('Bayesova věta jedním vzorcem ze vstupů = krok 9',
             [lambda X, c=c: (f'={X.inp("prev", c)}*{X.inp("sens", c)}/({X.inp("prev", c)}*{X.inp("sens", c)}'
                              f'+(1-{X.inp("prev", c)})*{X.inp("fp", c)})') for c in (0, 1)],
             [lambda X, c=c: X.s('ppv', c) for c in (0, 1)], F4, 'k_bayes')],
    interp=('a) Ze 100 000 žen má nádor 1 000; pozitivní mamografii z nich má 800 (správně pozitivní), falešně negativní '
            'výsledek 200. Bez nádoru je 99 000 žen; falešně pozitivní výsledek má 9,6 % z nich, tedy 9 504, a správně '
            'negativní 89 496. Čtyři koncové skupiny stromu dávají dohromady opět 100 000. b) Pozitivní výsledek má '
            '800 + 9 504 = 10 304 žen a nádor z nich má 800: *P*(nádor | pozitivní) = 800 / 10 304 ≈ 0,078. Bayesova '
            'věta dává totéž: cesta přes nádor 0,01 × 0,80 = 0,008, cesta bez nádoru 0,99 × 0,096 = 0,09504, úplná '
            'pravděpodobnost pozitivního výsledku 0,10304 a 0,008 / 0,10304 ≈ 0,078. c) Výsledek je nízký kvůli nízké '
            'základní četnosti: žen bez nádoru je 99krát více, takže i malá část z nich (9,6 %) tvoří početně mnohem '
            'větší skupinu falešně pozitivních výsledků (9 504) než správně pozitivní (800). Číslo 0,80 je senzitivita '
            '*P*(pozitivní | nádor), ne hledaná *P*(nádor | pozitivní); jejich záměna je častá chyba. d) Při 5 % '
            'pozitivních výsledků u žen bez nádoru je falešně pozitivních 4 950 a *P*(nádor | pozitivní) = 800 / 5 750 '
            '≈ 0,139. Snížení falešně pozitivních výsledků prediktivní hodnotu pozitivního testu téměř zdvojnásobí, ale '
            'i tak má nádor jen asi každá sedmá žena s pozitivním výsledkem. Pozitivní mamografie je proto důvodem '
            'k dalšímu vyšetření, ne diagnózou. e) Negativní výsledek je velmi spolehlivý: prediktivní hodnota '
            'negativního testu *P*(bez nádoru | negativní) = 89 496 / 89 696 ≈ 0,998 (u zlepšeného testu 94 050 / '
            '94 250 ≈ 0,998). Je to jiné číslo než specificita 0,904 (u zlepšeného testu 0,950), která se týká jen žen '
            'bez nádoru. Čísla jsou učebnicovou ilustrací, ne údaji současného screeningu.'),
))

# --- Binomial helper tables (U3 to U5): k | ways | probability of one way | P(X = k) [| P(X ≥ k)] -------------------
TAB_HEAD = ['*k*', 'Počet způsobů (*n* nad *k*)', 'Pravděpodobnost jednoho způsobu', '*P*(*X* = *k*)', '*P*(*X* ≥ *k*)']
TAB_FMT = [F0, FT, FE, F4, F4]
TAB_W = [13, 13, 20, 13, 13]


def binom_table(kmax, pi_ref, with_ge=False):
    cols = [None,
            lambda X: f'=FAKTORIÁL({X.inp("n")})/(FAKTORIÁL({X.c(0)})*FAKTORIÁL({X.inp("n")}-{X.c(0)}))',
            lambda X: f'={pi_ref(X)}^{X.c(0)}*(1-{pi_ref(X)})^({X.inp("n")}-{X.c(0)})',
            lambda X: f'={X.c(1)}*{X.c(2)}']
    if with_ge:
        cols.append(lambda X: f'=SUMA({X.c(3)}:{X.colend(3)})')
    m = len(cols)
    return dict(keys=list(range(kmax + 1)), head=TAB_HEAD[:m], fmts=TAB_FMT[:m], widths=TAB_W[:m], cols=cols)


# --- U3: distribution of correct guesses -------------------------------------------------------------------------
SHEETS.append(dict(
    name='U3_tipovani', title='Úkol 3: Kolik správných tipů lze čekat, když účastníci jen tipují?',
    sub='Úloha s pěti možnostmi: 10 účastníků, v prvním pokusu jen tipují (π = 1/5).',
    inhead=['Vstup', 'Hodnota'],
    inputs=[('n', 'Počet účastníků *n*', [10], F0), ('m', 'Počet možností', [5], F0)],
    vals=['Výsledek'],
    text=['V úloze s pěti podněty experimentátor předem a libovolně určil jeden jako správný. V prvním pokusu nemají '
          'účastníci žádné vodítko a mohou jen tipovat; 10 účastníků tipuje nezávisle na sobě (vstupy v D4:D5). '
          'Náhodná proměnná *X* je počet účastníků, kteří tipují správně.',
          'Úkol 3. a) Sestavte rozdělení počtu správných tipů *X* v prvním pokusu (*k* = 0 až 10) a nakreslete '
          'sloupcový graf. b) Určete střední hodnotu a směrodatnou odchylku. c) Ve druhém pokusu odpovědělo správně '
          '6 z 10. Jak pravděpodobný by byl takový nebo lepší výsledek, kdyby všichni jen tipovali? d) Od kolika '
          'správných by alespoň tak dobrý výsledek nastal při tipování nejvýše v 5 % případů?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti. Pravděpodobnosti pro *k* = 0 až 10 spočítejte ve žluté '
            'tabulce K4:O14 (stačí vyplnit první řádek a zkopírovat jej dolů) a pod ní nakreslete sloupcový graf '
            'hodnot *P*(*X* = *k*). ' + POSTUP_STEPS + ' Funkce KOMBINACE, BINOM.DIST, BINOM.DIST.RANGE a BINOM.INV '
            'použijte až jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 133–134, úlohy 5.21–5.23. Česká adaptace; část d) bez rozhodování o hypotéze.',
    eqs=[dict(EQ_COMB, legend='Kombinační číslo: kolika způsoby lze z *n* pokusů vybrat *k* úspěšných; *n*! = *n* × '
                              '(*n* − 1) × … × 1 a 0! = 1. V Excelu FAKTORIÁL, kontrolně KOMBINACE(*n*; *k*).'),
         dict(EQ_BINOM, legend='Binomické rozdělení. Zde *n* = počet účastníků; *k* = počet správných tipů; π = '
                               'pravděpodobnost správného tipu jednoho účastníka; *X* = počet správných tipů.'),
         dict(EQ_MS, legend='μ = střední hodnota, σ = směrodatná odchylka binomického rozdělení.'),
         dict(EQ_GE_SUM, legend='Hodnoty *X* se vzájemně vylučují, proto pravděpodobnosti sčítáme; totéž je '
                                '1 − *P*(*X* ≤ *k* − 1).')],
    table=binom_table(10, lambda X: X.s('pi'), with_ge=True),
    items=[
        ('h', 'a) Rozdělení počtu správných tipů (pomocná tabulka a graf)'),
        step('pi', 'π = 1 / počet možností', lambda X: f'=1/{X.inp("m")}', F2),
        step('p0', '*P*(*X* = 0) = (1 − π)^{*n*}: všichni tipují špatně', lambda X: f'=(1-{X.s("pi")})^{X.inp("n")}', F4),
        step('p2', '*P*(*X* = 2) = počet způsobů × pravděpodobnost jednoho (*k* = 2)',
             lambda X: f'={X.t(2, 1)}*{X.t(2, 2)}', F4),
        step('soucet', 'Součet všech *P*(*X* = *k*) (má být 1)', lambda X: f'=SUMA({X.trange(3, 0, 10)})', F4),
        ('h', 'b) Střední hodnota a směrodatná odchylka'),
        step('mu', 'μ = *n* × π', lambda X: f'={X.inp("n")}*{X.s("pi")}', F2),
        step('soucin', 'Součin *n* × π × (1 − π)', lambda X: f'={X.inp("n")}*{X.s("pi")}*(1-{X.s("pi")})', F2),
        step('sigma', 'σ = odmocnina ze součinu', lambda X: f'=ODMOCNINA({X.s("soucin")})', F3),
        ('h', 'c) Alespoň 6 správných'),
        step('ge6', '*P*(*X* ≥ 6) = součet *P*(*X* = *k*) pro *k* = 6 až 10', lambda X: f'=SUMA({X.trange(3, 6, 10)})', F4),
        ('h', 'd) Hranice vzácného výsledku (nejvýše 5 % případů)'),
        step('ge4', '*P*(*X* ≥ 4) = součet *P*(*X* = *k*) pro *k* = 4 až 10', lambda X: f'=SUMA({X.trange(3, 4, 10)})', F4),
        step('ge5', '*P*(*X* ≥ 5) = součet *P*(*X* = *k*) pro *k* = 5 až 10', lambda X: f'=SUMA({X.trange(3, 5, 10)})', F4),
        step('kmin', 'Nejmenší *k* s *P*(*X* ≥ *k*) ≤ 0,05 = počet *k* s *P*(*X* ≥ *k*) > 0,05',
             lambda X: f'=COUNTIF({X.trange(4, 0, 10)};">"&0,05)', F0),
    ],
    check_head='Kontrola funkcí Excelu',
    checks=[('KOMBINACE (COMBIN)(*n*; 2) = počet způsobů pro *k* = 2', [lambda X: f'=KOMBINACE({X.inp("n")};2)'],
             [lambda X: X.t(2, 1)], F0, 'k_komb'),
            ('BINOM.DIST (BINOM.DIST)(0; *n*; π; NEPRAVDA)', [lambda X: f'=BINOM.DIST(0;{X.inp("n")};{X.s("pi")};NEPRAVDA)'],
             [lambda X: X.s('p0')], F4, 'k_b0'),
            ('BINOM.DIST (BINOM.DIST)(2; *n*; π; NEPRAVDA)', [lambda X: f'=BINOM.DIST(2;{X.inp("n")};{X.s("pi")};NEPRAVDA)'],
             [lambda X: X.s('p2')], F4, 'k_b2'),
            ('1 − BINOM.DIST (BINOM.DIST)(5; *n*; π; PRAVDA)', [lambda X: f'=1-BINOM.DIST(5;{X.inp("n")};{X.s("pi")};PRAVDA)'],
             [lambda X: X.s('ge6')], F4, 'k_cum'),
            ('BINOM.DIST.RANGE (BINOM.DIST.RANGE)(*n*; π; 6; *n*)',
             [lambda X: f'=BINOM.DIST.RANGE({X.inp("n")};{X.s("pi")};6;{X.inp("n")})'], [lambda X: X.s('ge6')], F4, 'k_range'),
            ('BINOM.INV (BINOM.INV)(*n*; π; 0,95) + 1', [lambda X: f'=BINOM.INV({X.inp("n")};{X.s("pi")};0,95)+1'],
             [lambda X: X.s('kmin')], F0, 'k_inv')],
    interp=('a) Každý účastník tipuje správně s pravděpodobností π = 1 / 5 = 0,2; žádný správný tip má pravděpodobnost '
            '0,8^{10} ≈ 0,107. Pro každé *k* násobí pomocná tabulka počet způsobů (kombinační číslo 10 nad *k*) '
            'pravděpodobností jednoho způsobu 0,2^{*k*} × 0,8^{10 − *k*}. Rozdělení je zešikmené doprava: '
            'nejpravděpodobnější jsou 2 správné tipy (0,302), následuje 1 (0,268) a 3 (0,201); 6 a více správných '
            'tipů je velmi vzácných. Součet všech pravděpodobností je 1. b) μ = 10 × 0,2 = 2 správné tipy; '
            '*n* × π × (1 − π) = 10 × 0,2 × 0,8 = 1,6, tedy σ = √1,6 ≈ 1,265. c) *P*(*X* ≥ 6) ≈ 0,0064, tedy asi '
            '6 případů z tisíce. Kdyby účastníci ve druhém pokusu stále jen tipovali, byl by takový výsledek velmi '
            'neobvyklý; je to důvod pochybovat, že všichni jen tipují (například se z prvního pokusu něco naučili). '
            'Výpočet ale nedokazuje, že se učili, a neříká, s jakou pravděpodobností tipovali; to by byla obrácená '
            'podmínka. d) *P*(*X* ≥ 4) ≈ 0,121 a *P*(*X* ≥ 5) ≈ 0,033: alespoň 5 správných nastává při tipování '
            'nejvýše v 5 % případů, 4 správné ještě ne. Sloupec *P*(*X* ≥ *k*) s rostoucím *k* klesá a začíná u '
            '*k* = 0, proto je počet řádků s hodnotou nad 0,05 (zde 5) právě hledané nejmenší *k*. Hranice 5 % je zde '
            'zvolená konvence; jak z takové hranice udělat rozhodovací pravidlo, je tématem testování hypotéz.'),
    chart=dict(title='Rozdělení počtu správných tipů v 1. pokusu (10 účastníků, tipování 1 z 5)', xtitle='Počet správných tipů',
               ytitle='Pravděpodobnost', alt=None),
))

# --- U4: 11 of 20 true-false questions ---------------------------------------------------------------------------
SHEETS.append(dict(
    name='U4_test_20', title='Úkol 4: Je 11 správných odpovědí z 20 při tipování neobvyklý výsledek?',
    sub='Test pravda–nepravda s 20 otázkami; model čistého tipování π = 0,5.',
    inhead=['Vstup', 'Hodnota'],
    inputs=[('n', 'Počet otázek *n*', [20], F0), ('pi', 'Pravděpodobnost správného tipu π', [0.5], F2),
            ('x', 'Počet správných odpovědí', [11], F0)],
    vals=['Výsledek'],
    text=['Studenti posledního ročníku vyplnili test znalostí o aktuálním dění s 20 otázkami typu pravda–nepravda. '
          'Student, který při výuce působí nesoustředěně, odpověděl správně na 11 otázek. Při čistém tipování '
          'odpovídá na každou otázku správně s pravděpodobností 0,5, nezávisle na ostatních otázkách (vstupy v D4:D6).',
          'Úkol 4. a) Kolik správných odpovědí bychom čekali při čistém tipování a jak velké kolísání? b) Spočítejte '
          '*P*(*X* = 11) a *P*(*X* ≥ 11) při tipování. c) Máme důvod předpokládat, že student dělal něco jiného než '
          'tipoval? Co výpočet říká a co ne?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti. Pravděpodobnosti pro *k* = 0 až 20 spočítejte ve žluté '
            'tabulce K4:N24 (stačí vyplnit první řádek a zkopírovat jej dolů). ' + POSTUP_STEPS + ' Funkce KOMBINACE, '
            'BINOM.DIST a BINOM.DIST.RANGE použijte až jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 134, úloha 5.31. Česká adaptace.',
    eqs=[dict(EQ_BINOM, legend=LEG_BINOM + ' Kombinační číslo = *n*! / (*k*! × (*n* − *k*)!).'),
         dict(EQ_MS, legend='Při π = 0,5 je σ pro dané *n* největší možná. *z*-skór (*k* − μ) / σ udává, o kolik '
                            'směrodatných odchylek leží výsledek od μ.'),
         dict(EQ_GE_COMP, legend='Opačným jevem k „alespoň *k*“ je „nejvýše *k* − 1“, nikoli „nejvýše *k*“.')],
    table=binom_table(20, lambda X: X.inp('pi')),
    items=[
        ('h', 'a) Střední hodnota a kolísání při tipování'),
        step('mu', 'μ = *n* × π', lambda X: f'={X.inp("n")}*{X.inp("pi")}', F2),
        step('soucin', 'Součin *n* × π × (1 − π)', lambda X: f'={X.inp("n")}*{X.inp("pi")}*(1-{X.inp("pi")})', F2),
        step('sigma', 'σ = odmocnina ze součinu', lambda X: f'=ODMOCNINA({X.s("soucin")})', F3),
        step('z', '*z*-skór výsledku = (počet správných − μ) / σ', lambda X: f'=({X.inp("x")}-{X.s("mu")})/{X.s("sigma")}', F3),
        ('h', 'b) Právě 11 a alespoň 11 správných'),
        step('zp11', 'Počet způsobů, jak mít 11 správných = *n*! / (11! × 9!)',
             lambda X: f'=FAKTORIÁL({X.inp("n")})/(FAKTORIÁL({X.inp("x")})*FAKTORIÁL({X.inp("n")}-{X.inp("x")}))', FT),
        step('j11', 'Pravděpodobnost jednoho způsobu = π^{11} × (1 − π)^{9}',
             lambda X: f'={X.inp("pi")}^{X.inp("x")}*(1-{X.inp("pi")})^({X.inp("n")}-{X.inp("x")})', F8),
        step('p11', '*P*(*X* = 11) = počet způsobů × pravděpodobnost jednoho', lambda X: f'={X.s("zp11")}*{X.s("j11")}', F4),
        step('ge11', '*P*(*X* ≥ 11) = součet *P*(*X* = *k*) pro *k* = 11 až 20', lambda X: f'=SUMA({X.trange(3, 11, 20)})', F4),
        step('soucet', 'Součet všech *P*(*X* = *k*) v tabulce (má být 1)', lambda X: f'=SUMA({X.trange(3, 0, 20)})', F4),
    ],
    check_head='Kontrola funkcí Excelu',
    checks=[('KOMBINACE (COMBIN)(*n*; 11)', [lambda X: f'=KOMBINACE({X.inp("n")};{X.inp("x")})'], [lambda X: X.s('zp11')], FT, 'k_komb'),
            ('BINOM.DIST (BINOM.DIST)(11; *n*; π; NEPRAVDA)',
             [lambda X: f'=BINOM.DIST({X.inp("x")};{X.inp("n")};{X.inp("pi")};NEPRAVDA)'], [lambda X: X.s('p11')], F4, 'k_b11'),
            ('1 − BINOM.DIST (BINOM.DIST)(10; *n*; π; PRAVDA)',
             [lambda X: f'=1-BINOM.DIST({X.inp("x")}-1;{X.inp("n")};{X.inp("pi")};PRAVDA)'], [lambda X: X.s('ge11')], F4, 'k_cum'),
            ('BINOM.DIST.RANGE (BINOM.DIST.RANGE)(*n*; π; 11; *n*)',
             [lambda X: f'=BINOM.DIST.RANGE({X.inp("n")};{X.inp("pi")};{X.inp("x")};{X.inp("n")})'], [lambda X: X.s('ge11')], F4, 'k_range')],
    interp=('a) Při tipování čekáme μ = 20 × 0,5 = 10 správných odpovědí; 20 × 0,5 × 0,5 = 5, takže σ = √5 ≈ 2,236. '
            'Výsledek 11 leží jen (11 − 10) / 2,236 ≈ 0,45 směrodatné odchylky nad střední hodnotou. b) Jedenáct '
            'správných odpovědí lze mezi 20 otázek rozmístit 20! / (11! × 9!) = 167 960 způsoby; každý má '
            'pravděpodobnost 0,5^{11} × 0,5^{9} = 0,5^{20} ≈ 0,00000095, takže *P*(*X* = 11) ≈ 0,160. Alespoň 11 '
            'správných: *P*(*X* ≥ 11) ≈ 0,412, tedy přibližně ve dvou případech z pěti. c) Výsledek 11 z 20 je '
            'u tipujícího studenta zcela běžný, takže nedává důvod předpokládat něco jiného než tipování. To ale '
            'neznamená, že student tipoval: stejný výsledek je slučitelný i s tím, že část odpovědí znal a část '
            'tipoval. Výpočet popisuje *P*(výsledek | tipování), ne *P*(tipování | výsledek). Pro posouzení výkonu se '
            'hodí *P*(*X* ≥ 11), ne *P*(*X* = 11): pravděpodobnost jediné hodnoty je při 20 otázkách malá u všech '
            'hodnot, i nejpravděpodobnější hodnota 10 má jen 0,176.'),
))

# --- U5: normal approximation and proportion ---------------------------------------------------------------------
SHEETS.append(dict(
    name='U5_aproximace', title='Úkol 5: Složilo zkoušku neobvykle mnoho uchazečů?',
    sub='Zkouška v autoškole: 30 uchazečů, očekávaná úspěšnost 60 %, úspěšných 22.',
    inhead=['Vstup', 'Hodnota'],
    inputs=[('n', 'Počet uchazečů *n*', [30], F0), ('pi', 'Pravděpodobnost úspěchu π', [0.6], F2),
            ('x', 'Počet úspěšných', [22], F0)],
    vals=['Výsledek'],
    text=['Podle dlouhodobých zkušeností má řidičskou zkoušku složit 60 % uchazečů. V jedné skupině 30 uchazečů ji '
          'složilo 22. Předpokládejte, že výsledky uchazečů jsou nezávislé (vstupy v D4:D6).',
          'Úkol 5. a) Ověřte podmínku normální aproximace. b) Pomocí normální aproximace určete pravděpodobnost, že by '
          'zkoušku složilo 22 a více uchazečů, kdyby pravděpodobnost úspěchu byla 0,6; výpočet zopakujte od hranice '
          '21,5. c) Porovnejte s přesnou binomickou hodnotou. d) Převeďte výsledek na podíl a ověřte, že *z*-skór '
          'podílu je stejný. e) Co výsledek naznačuje a co z něj nelze vyvodit?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti. Plochu pod normální křivkou vrací NORM.S.DIST. Přesné '
            'binomické pravděpodobnosti pro *k* = 0 až 30 spočítejte ve žluté tabulce K4:N34 (stačí vyplnit první '
            'řádek a zkopírovat jej dolů). ' + POSTUP_STEPS + ' Funkce NORM.DIST, BINOM.DIST, BINOM.DIST.RANGE '
            'a KOMBINACE použijte až jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 134, úloha 5.33. Česká adaptace bez rozhodování o hypotéze.',
    eqs=[dict(EQ_APPROX, legend='Orientační podmínka normální aproximace: dost očekávaných úspěchů i neúspěchů.'),
         dict(EQ_MS, legend='Normální model má stejnou střední hodnotu a směrodatnou odchylku jako binomické rozdělení.'),
         dict(EQ_Z, legend='Plocha nad hranicí = 1 − NORM.S.DIST(*z*; PRAVDA). Hranice 21,5 místo 22 zahrne celý '
                           'sloupec pro 22, který na číselné ose zabírá úsek od 21,5 do 22,5.'),
         dict(EQ_PROP, legend='*p* = relativní četnost (podíl) úspěchů, *k* = počet úspěšných; střední hodnota podílu je '
                              'π. *z*-skór podílu = (*p* − π) / směrodatná odchylka podílu.')],
    table=binom_table(30, lambda X: X.inp('pi')),
    items=[
        ('h', 'a) Podmínka: *n* × π ≥ 10 a *n* × (1 − π) ≥ 10'),
        step('e_u', 'Očekávané úspěchy *n* × π', lambda X: f'={X.inp("n")}*{X.inp("pi")}', '0,0'),
        step('e_n', 'Očekávané neúspěchy *n* × (1 − π)', lambda X: f'={X.inp("n")}*(1-{X.inp("pi")})', '0,0'),
        step('podm', 'Podmínka splněna? (1 = ano, 0 = ne)', lambda X: f'=KDYŽ(A({X.s("e_u")}>=10;{X.s("e_n")}>=10);1;0)', F0),
        ('h', 'b) Normální model se stejnými μ a σ'),
        step('mu', 'μ = *n* × π', lambda X: f'={X.inp("n")}*{X.inp("pi")}', F2),
        step('soucin', 'Součin *n* × π × (1 − π)', lambda X: f'={X.inp("n")}*{X.inp("pi")}*(1-{X.inp("pi")})', F2),
        step('sigma', 'σ = odmocnina ze součinu', lambda X: f'=ODMOCNINA({X.s("soucin")})', F4),
        step('z22', '*z* = (22 − μ) / σ', lambda X: f'=({X.inp("x")}-{X.s("mu")})/{X.s("sigma")}', F4),
        step('a22', 'Aproximace *P*(*X* ≥ 22) = 1 − NORM.S.DIST(*z*; PRAVDA)', lambda X: f'=1-NORM.S.DIST({X.s("z22")};PRAVDA)', F4),
        step('z215', '*z* od hranice 21,5 = (22 − 0,5 − μ) / σ', lambda X: f'=({X.inp("x")}-0,5-{X.s("mu")})/{X.s("sigma")}', F4),
        step('a215', 'Aproximace od 21,5 = 1 − NORM.S.DIST(*z*; PRAVDA)', lambda X: f'=1-NORM.S.DIST({X.s("z215")};PRAVDA)', F4),
        ('h', 'c) Přesná binomická hodnota (pomocná tabulka)'),
        step('exact', '*P*(*X* ≥ 22) = součet *P*(*X* = *k*) pro *k* = 22 až 30', lambda X: f'=SUMA({X.trange(3, 22, 30)})', F4),
        ('h', 'd) Podíl'),
        step('p', '*p* = počet úspěšných / *n*', lambda X: f'={X.inp("x")}/{X.inp("n")}', F4),
        step('var_p', 'π × (1 − π) / *n* (výraz pod odmocninou)', lambda X: f'={X.inp("pi")}*(1-{X.inp("pi")})/{X.inp("n")}', F4),
        step('sd_p', 'Směrodatná odchylka podílu = odmocnina z výrazu', lambda X: f'=ODMOCNINA({X.s("var_p")})', F4),
        step('z_p', '*z* podílu = (*p* − π) / směrodatná odchylka podílu', lambda X: f'=({X.s("p")}-{X.inp("pi")})/{X.s("sd_p")}', F4),
    ],
    check_head='Kontrola funkcí Excelu',
    checks=[('1 − NORM.DIST (NORM.DIST)(22; μ; σ; PRAVDA)',
             [lambda X: f'=1-NORM.DIST({X.inp("x")};{X.s("mu")};{X.s("sigma")};PRAVDA)'], [lambda X: X.s('a22')], F4, 'k_n22'),
            ('1 − NORM.DIST (NORM.DIST)(21,5; μ; σ; PRAVDA)',
             [lambda X: f'=1-NORM.DIST({X.inp("x")}-0,5;{X.s("mu")};{X.s("sigma")};PRAVDA)'], [lambda X: X.s('a215')], F4, 'k_n215'),
            ('1 − BINOM.DIST (BINOM.DIST)(21; *n*; π; PRAVDA)',
             [lambda X: f'=1-BINOM.DIST({X.inp("x")}-1;{X.inp("n")};{X.inp("pi")};PRAVDA)'], [lambda X: X.s('exact')], F4, 'k_cum'),
            ('BINOM.DIST.RANGE (BINOM.DIST.RANGE)(*n*; π; 22; *n*)',
             [lambda X: f'=BINOM.DIST.RANGE({X.inp("n")};{X.inp("pi")};{X.inp("x")};{X.inp("n")})'], [lambda X: X.s('exact')], F4, 'k_range'),
            ('KOMBINACE (COMBIN)(*n*; 22) = počet způsobů pro *k* = 22',
             [lambda X: f'=KOMBINACE({X.inp("n")};{X.inp("x")})'], [lambda X: X.t(22, 1)], FT, 'k_komb'),
            ('*z* podílu (krok 15) = *z* počtu (krok 7)', [lambda X: f'={X.s("z_p")}'], [lambda X: X.s('z22')], F4, 'k_z')],
    interp=('a) Očekáváme 30 × 0,6 = 18 úspěchů a 30 × 0,4 = 12 neúspěchů; obě hodnoty jsou alespoň 10, podmínka je '
            'splněna, i když u neúspěchů jen těsně. b) Normální model má μ = 18 a σ = √7,2 ≈ 2,683. Hranice 22 leží '
            '*z* = (22 − 18) / 2,683 ≈ 1,49 směrodatné odchylky nad střední hodnotou; plocha nad ní je '
            '1 − NORM.S.DIST(1,49; PRAVDA) ≈ 0,068. Od hranice 21,5 (sloupec pro 22 začíná na 21,5) je *z* ≈ 1,30 '
            'a plocha ≈ 0,096. c) Přesná binomická hodnota je 0,094: aproximace od 22 ji podceňuje přibližně o čtvrtinu, '
            'aproximace od 21,5 je velmi blízko. Při malém počtu pokusů na půlce sloupce záleží. d) Podíl úspěšných je '
            '*p* = 22 / 30 ≈ 0,733, směrodatná odchylka podílu √(0,6 × 0,4 / 30) ≈ 0,089 a *z* = (0,733 − 0,6) / '
            '0,089 ≈ 1,49, stejně jako u počtu: změna jednotky polohu výsledku vzhledem k rozdělení nemění. e) Kdyby '
            'měl každý uchazeč pravděpodobnost úspěchu 0,6, složilo by 22 a více z 30 asi v 9 % takových skupin. '
            'Výsledek je tedy nad očekáváním, ale ne nijak výjimečný; sám nedokazuje, že tato skupina byla lépe '
            'připravená. Neříká ani, s jakou pravděpodobností platí π = 0,6; to by byla obrácená podmínka. Závěr navíc '
            'stojí na předpokladu nezávislosti uchazečů (například stejný instruktor by ji mohl porušit).'),
))


# ---------------------------------------------------------------------------------------------------------------
# Independent computation (pure Python, from the task data only; no Excel formulas are reused).
def phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def pmf(k, n, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def independent():
    E = {}
    a, b, c, d = 48, 16, 54, 42
    N = a + b + c + d
    E['U1_tabulka'] = dict(
        steps=dict(s_kurz=a + b, s_bez=c + d, s_slozil=a + c, celkem=N, p_slozil=(a + c) / N, p_kurz=(a + b) / N,
                   p_prunik=a / N, c_s_k=a / (a + b), c_k_s=a / (a + c), c_s_b=c / (c + d), u_pocty=(N - d) / N,
                   u_pravidlo=(a + b) / N + (a + c) / N - a / N, soucin=(a + b) * (a + c) / N ** 2,
                   rozdil=a / N - (a + b) * (a + c) / N ** 2),
        checks=dict(k_suma=N, k_soucin=a / N, k_opacny=1 - d / N), table={})
    st = {}
    for col, fp in enumerate((0.096, 0.05)):
        n0, prev, sens = 100000, 0.01, 0.8
        nador = n0 * prev; bez = n0 - nador; sp = nador * sens; fpos = bez * fp
        v = dict(nador=nador, bez=bez, sp=sp, fn=nador - sp, fpos=fpos, sn=bez - fpos, poz=sp + fpos,
                 neg=nador - sp + bez - fpos, ppv=sp / (sp + fpos), cesta1=prev * sens, cesta2=(1 - prev) * fp,
                 ppoz=prev * sens + (1 - prev) * fp, bayes=prev * sens / (prev * sens + (1 - prev) * fp),
                 npv=(bez - fpos) / (nador - sp + bez - fpos), spec=1 - fp)
        for key, val in v.items():
            st.setdefault(key, [None, None])[col] = val
        for key, val in dict(k_suma=n0, k_uplna=(sp + fpos) / n0, k_bayes=v['bayes']).items():
            st.setdefault('#' + key, [None, None])[col] = val
    E['U2_screening'] = dict(steps={k: v for k, v in st.items() if not k.startswith('#')},
                             checks={k[1:]: v for k, v in st.items() if k.startswith('#')}, table={})

    def table(n, p, ge=False):
        t = {}
        for k in range(n + 1):
            t[(k, 0)] = k; t[(k, 1)] = math.comb(n, k); t[(k, 2)] = p ** k * (1 - p) ** (n - k); t[(k, 3)] = pmf(k, n, p)
            if ge:
                t[(k, 4)] = sum(pmf(j, n, p) for j in range(k, n + 1))
        return t
    n, p = 10, 1 / 5
    ge = lambda k: sum(pmf(j, n, p) for j in range(k, n + 1))
    kmin = min(k for k in range(n + 1) if ge(k) <= 0.05)
    E['U3_tipovani'] = dict(
        steps=dict(pi=p, p0=(1 - p) ** n, p2=pmf(2, n, p), soucet=sum(pmf(k, n, p) for k in range(n + 1)), mu=n * p,
                   soucin=n * p * (1 - p), sigma=math.sqrt(n * p * (1 - p)), ge6=ge(6), ge4=ge(4), ge5=ge(5), kmin=kmin),
        checks=dict(k_komb=math.comb(n, 2), k_b0=pmf(0, n, p), k_b2=pmf(2, n, p), k_cum=ge(6), k_range=ge(6), k_inv=kmin),
        table=table(n, p, ge=True))
    n, p, x = 20, 0.5, 11
    ge = lambda k: sum(pmf(j, n, p) for j in range(k, n + 1))
    E['U4_test_20'] = dict(
        steps=dict(mu=n * p, soucin=n * p * (1 - p), sigma=math.sqrt(n * p * (1 - p)), z=(x - n * p) / math.sqrt(n * p * (1 - p)),
                   zp11=math.comb(n, x), j11=p ** x * (1 - p) ** (n - x), p11=pmf(x, n, p), ge11=ge(x),
                   soucet=sum(pmf(k, n, p) for k in range(n + 1))),
        checks=dict(k_komb=math.comb(n, x), k_b11=pmf(x, n, p), k_cum=ge(x), k_range=ge(x)),
        table=table(n, p))
    n, p, x = 30, 0.6, 22
    mu, sd = n * p, math.sqrt(n * p * (1 - p))
    sdp = math.sqrt(p * (1 - p) / n)
    exact = sum(pmf(j, n, p) for j in range(x, n + 1))
    E['U5_aproximace'] = dict(
        steps=dict(e_u=n * p, e_n=n * (1 - p), podm=1 if (n * p >= 10 and n * (1 - p) >= 10) else 0, mu=mu,
                   soucin=n * p * (1 - p), sigma=sd, z22=(x - mu) / sd, a22=1 - phi((x - mu) / sd),
                   z215=(x - 0.5 - mu) / sd, a215=1 - phi((x - 0.5 - mu) / sd), exact=exact, p=x / n,
                   var_p=p * (1 - p) / n, sd_p=sdp, z_p=(x / n - p) / sdp),
        checks=dict(k_n22=1 - phi((x - mu) / sd), k_n215=1 - phi((x - 0.5 - mu) / sd), k_cum=exact, k_range=exact,
                    k_komb=math.comb(n, x), k_z=(x / n - p) / sdp),
        table=table(n, p))
    return E


IND = independent()
# Chart alternative text of U3 from the independent values.
_t = IND['U3_tipovani']['table']
SHEETS[2]['chart']['alt'] = ('Sloupcový graf binomického rozdělení počtu správných tipů pro n = 10 a π = 0,2: '
                             + '; '.join(f'{k}: {_t[(k, 3)]:.3f}'.replace('.', ',') for k in range(7))
                             + '; 7 až 10: méně než 0,001. Rozdělení je zešikmené doprava, nejvyšší sloupec je u 2.')


# ---------------------------------------------------------------------------------------------------------------
# Layout: columns and rows of one task sheet.
INCOLS = ['D', 'E']
KCOLS = ['K', 'L', 'M', 'N', 'O']


def col_letter(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def col_number(s):
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n


class Layout:
    def __init__(self, spec):
        self.spec = spec
        nv = len(spec['vals'])
        self.WV, self.SV = ['H', 'I'][:nv], ['R', 'S'][:nv]
        self.FC, self.CC, self.SP = (('S', 'T', 'U') if nv == 1 else ('T', 'U', 'V'))
        first = col_number(self.SP) + 1
        tab = spec.get('table')
        self.HC = [col_letter(first + j) for j in range(len(tab['cols']))] if tab else []
        self.chart_col = col_letter(first + len(self.HC) + 1) if tab else None
        self.inrow = {key: 4 + i for i, (key, *_r) in enumerate(spec['inputs'])}
        self.trow = {k: 4 + i for i, k in enumerate(tab['keys'])} if tab else {}
        self.rows, self.place = {}, []
        r, num = 4, 0
        for kind, it in spec['items']:
            if kind == 'h':
                self.place.append(('h', it, r))
            else:
                num += 1
                self.rows[it['id']] = r
                self.place.append(('step', dict(it, num=num), r))
            r += 1
        self.steps_end = r            # first row after the steps
        self.check_head = r
        self.check_rows = list(range(r + 1, r + 1 + len(spec['checks'])))
        self.interp_head = r + 2 + len(spec['checks'])


class Ctx:
    def __init__(self, lay, col=0, row=None):
        self.L, self.col, self.row = lay, col, row

    def inp(self, key, col=None):
        return f'${INCOLS[self.col if col is None else col]}${self.L.inrow[key]}'

    def s(self, sid, col=None):
        return f'${self.L.SV[self.col if col is None else col]}${self.L.rows[sid]}'

    def t(self, k, j):
        return f'${self.L.HC[j]}${self.L.trow[k]}'

    def trange(self, j, k0, k1):
        return f'${self.L.HC[j]}${self.L.trow[k0]}:${self.L.HC[j]}${self.L.trow[k1]}'

    def c(self, j):
        return f'{self.L.HC[j]}{self.row}'

    def colend(self, j):
        return f'{self.L.HC[j]}${self.L.trow[self.L.spec["table"]["keys"][-1]]}'


def plain_formula(f):
    return f.replace('$', '').replace('=', '= ', 1) if f.startswith('=') else f


def parse_rich(markup):
    """'*P*(*X* = *k*)^{2}' -> plain text and runs (start, length, italic, subscript, superscript)."""
    out, runs, italic, stack, i = [], [], False, [], 0
    while i < len(markup):
        if markup.startswith('_{', i) or markup.startswith('^{', i):
            stack.append(markup[i]); i += 2; continue
        ch = markup[i]
        if ch == '}' and stack:
            stack.pop()
        elif ch == '*':
            italic = not italic
        else:
            out.append(ch); runs.append((italic, '_' in stack, '^' in stack))
        i += 1
    spans, k = [], 0
    while k < len(runs):
        m = k
        while m < len(runs) and runs[m] == runs[k]:
            m += 1
        if runs[k] != (False, False, False):
            spans.append((k + 1, m - k) + runs[k])
        k = m
    return ''.join(out), spans


# ---------------------------------------------------------------------------------------------------------------
# Excel helpers
def fill(r, color):
    r.Interior.Color = bgr(color)


def put_text(c, text):
    plain, spans = parse_rich(text)
    c.Value = ("'" + plain) if plain.startswith('=') else plain
    for start, length, italic, sub, sup in spans:
        f = c.GetCharacters(start, length).Font
        if italic: f.Italic = True
        if sub: f.Subscript = True
        if sup: f.Superscript = True


def head(sh, addr, text, color=INK):
    c = sh.Range(addr)
    fill(c, color); c.Font.Bold = True; c.Font.Color = bgr(WHITE); c.WrapText = True; c.VerticalAlignment = -4108
    put_text(c, text)


def textcell(sh, addr, text, bold=False, color=None, italic=False, size=None, wrap=True, raw=False, valign=-4160):
    c = sh.Range(addr)
    c.WrapText = wrap; c.VerticalAlignment = valign
    if bold: c.Font.Bold = True
    if italic: c.Font.Italic = True
    if color: c.Font.Color = bgr(color)
    if size: c.Font.Size = size
    if raw:  # formula text: no markup ('*' is multiplication)
        c.Value = "'" + text if text.startswith('=') else text
    else:
        put_text(c, text)


def block(sh, r, text, color=None, italic=False, per_line=56):
    n = math.ceil(len(parse_rich(text)[0]) / per_line) + 1
    sh.Range(f'A{r}:A{r + n - 1}').Merge()
    textcell(sh, f'A{r}', text, color=color, italic=italic)
    return r + n + 1


def row_height(texts, widths):
    """Row height (pt) for wrapped texts in columns of the given widths (Aptos Narrow 11: ~1.15 characters per
    width unit, 15 pt per line, 4 pt padding); at least 18 pt."""
    lines = max(math.ceil(len(parse_rich(t)[0]) / (w * 1.15)) for t, w in zip(texts, widths))
    return max(18, 15 * lines + 4)


# ---------------------------------------------------------------------------------------------------------------
def build_prehled(sh):
    sh.Activate(); sh.Application.ActiveWindow.DisplayGridlines = False
    for c, w in zip('ABC', (22, 44, 70)):
        sh.Columns(c).ColumnWidth = w
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Pravděpodobnost (kapitola 5)', bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_tabulka', 'C4:E5: kontingenční tabulka 160 studentů (přípravný kurz × výsledek zkoušky napoprvé)',
         'Úkol 1: okraje tabulky, marginální, společná a podmíněné pravděpodobnosti, sjednocení dvěma způsoby, '
         'nezávislost a meze závěru'),
        ('U2_screening', 'D4:E7: počet žen, prevalence, senzitivita a podíl pozitivních mamografií u žen bez nádoru; '
                         'sloupec D původní, sloupec E zlepšený test',
         'Úkol 2: přirozené četnosti, prediktivní hodnoty pozitivního a negativního testu, úplná pravděpodobnost '
         'a Bayesova věta pro dva testy'),
        ('U3_tipovani', 'D4:D5: počet účastníků a počet možností',
         'Úkol 3: binomické rozdělení počtu správných tipů (tabulka a sloupcový graf), μ a σ, pravděpodobnost 6 a více '
         'správných a hranice vzácného výsledku'),
        ('U4_test_20', 'D4:D6: počet otázek, pravděpodobnost správného tipu, počet správných odpovědí',
         'Úkol 4: μ a σ při tipování, pravděpodobnost právě 11 a alespoň 11 správných odpovědí a co z ní plyne'),
        ('U5_aproximace', 'D4:D6: počet uchazečů, pravděpodobnost úspěchu, počet úspěšných',
         'Úkol 5: podmínka a výpočet normální aproximace (od hranice 22 i 21,5), srovnání s přesnou binomickou '
         'hodnotou, převod na podíl'),
    ]
    for i, row in enumerate(rows):
        r = 5 + i
        for c, t in zip('ABC', row):
            textcell(sh, f'{c}{r}', t)
        sh.Rows(r).RowHeight = row_height(row, (22, 44, 70))
    textcell(sh, 'A11', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', None,
         'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice a s vysvětlením symbolů. '
         'Řešení po krocích ukazuje, jak do nich dosadit.'),
        ('Žluté buňky (sloupce G až I)', YELLOW,
         'Pracovní oblast pro vlastní výpočty; vyplňte ji dříve, než se podíváte na řešení. Výpočet je rozdělen na '
         'malé kroky: každý žlutý řádek je jeden mezivýsledek se stejným číslem, popiskem a řádkem jako v řešení po '
         'krocích, takže chybu snadno najdete.'),
        ('Žluté tabulky (sloupce K až O)', YELLOW,
         'Pracovní tabulky binomického rozdělení (U3 až U5): pro každý počet úspěchů *k* počet způsobů, pravděpodobnost '
         'jednoho způsobu a jejich součin *P*(*X* = *k*), v U3 také *P*(*X* ≥ *k*). Mají stejný tvar jako hotové '
         'pomocné tabulky v řešení; předvyplněný sloupec *k* slouží k orientaci. Stačí vyplnit první řádek '
         'a zkopírovat jej dolů. Graf v U3 nakreslete pod tabulkou.'),
        ('Modrý blok „Řešení po krocích“', SOL,
         'Výpočet rozepsaný základními operacemi: součty a podíly z tabulky, součiny a součty pravděpodobností, '
         'faktoriály (FAKTORIÁL), mocniny a odmocniny. Plochu pod normální křivkou základními operacemi spočítat '
         'nelze; tento krok v U5 dělá funkce NORM.S.DIST. Sloupec se vzorcem ukazuje použitý český vzorec bez znaků $.'),
        ('Světle modré pomocné tabulky', HELP,
         'Hotové pomocné tabulky binomického rozdělení stojí v bloku řešení vpravo, za sloupcem „Shoda s kroky“; '
         'v U3 je vedle tabulky sloupcový graf rozdělení.'),
        ('Zelené řádky', CHECK,
         'Kontrola přímou funkcí Excelu (s anglickým názvem), například KOMBINACE, BINOM.DIST, BINOM.DIST.RANGE, '
         'BINOM.INV nebo NORM.DIST; v U1 a U2 kontrola součtem a jiným pravidlem pravděpodobnosti. Sloupec „Shoda '
         's kroky“ ukazuje, zda kontrola vrací totéž co výpočet po krocích.'),
        ('Konvence', None,
         'České názvy funkcí, desetinná čárka, středník mezi argumenty. Značení učebnice: pravděpodobnost *P*, jevy '
         '*A* a *B*, opačný jev *A*′, podmínka za svislou čarou *P*(*A* | *B*); náhodná proměnná *X*, počet pokusů '
         '*n*, počet úspěchů *k*, pravděpodobnost úspěchu v binomickém modelu π, střední hodnota μ a směrodatná '
         'odchylka σ; malé *p* je relativní četnost (podíl), *z* je *z*-skór. Mezivýpočty nezaokrouhlujte; '
         'buňky řešení ukazují obvykle čtyři desetinná místa, ve slovní interpretaci uvádějte pravděpodobnosti na tři, '
         'velmi malé na čtyři. Funkce jsou dostupné v Excelu 2016 '
         'a novějším.'),
    ]
    for i, (a, color, b) in enumerate(legend):
        r = 12 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
        if color:
            fill(sh.Range(f'A{r}'), color)
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    r0 = 13 + len(legend)
    textcell(sh, f'A{r0}', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        'Úlohy U2 až U5 jsou českou adaptací úloh z učebnice: Howell, D. C. (2013). *Statistical methods for '
        'psychology* (8. vyd.). Wadsworth, Cengage Learning.',
        'U1: modelová tabulka vytvořená pro tuto výuku (nejde o skutečná data). U2: úlohy 5.36–5.38 (s. 135), část e) '
        'je doplněna. U3: úlohy 5.21–5.23 (s. 133–134). U4: úloha 5.31 (s. 134). U5: úloha 5.33 (s. 134). Otázky na '
        'zamítnutí hypotézy (U3 d a U5) jsou nahrazeny popisem, jak neobvyklý by výsledek byl.',
        'Čísla v U2 (výskyt 1 % ve věku 40 let, 80 % pozitivních mamografií u žen s nádorem, 9,6 % u žen bez něj) jsou '
        'učebnicová ilustrace, jak ji uvádí Howell; nepopisují současné screeningové programy.',
        'Data k výkladu kapitoly 5 jsou ve studentském sešitu kapitoly (data/kapitola_05.xlsx); tento sešit '
        'k prezentaci jej nenahrazuje.',
    ]
    for i, t in enumerate(origin):
        r = r0 + 1 + i
        sh.Range(f'A{r}:C{r}').Merge(); textcell(sh, f'A{r}', t)
        sh.Rows(r).RowHeight = row_height((t,), (136,))


def build_task(xl, sh, spec):
    lay = Layout(spec)
    sh.Activate()
    nv = len(spec['vals'])
    tab = spec.get('table')
    widths = {'A': 54, 'B': 2, 'C': 34, 'D': 12, 'E': 12, 'F': 2, 'G': 60, 'H': 13, 'I': 13, 'J': 2, 'Q': 60}
    for c in lay.SV:
        widths[c] = 13
    widths[lay.FC] = 50; widths[lay.CC] = 13; widths[lay.SP] = 2
    if tab:
        for kc, hc, w in zip(KCOLS, lay.HC, tab['widths']):
            widths[kc] = w; widths[hc] = w
        widths['P'] = 2
        widths[col_letter(col_number(lay.HC[-1]) + 1)] = 2
    for c, w in widths.items():
        sh.Columns(c).ColumnWidth = w
    textcell(sh, 'A1', spec['title'], bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', spec['sub'], color=GREY, wrap=False)
    head(sh, 'A3', 'Zadání')
    for c, h in zip('CDE', spec['inhead']):
        head(sh, f'{c}3', h)
    head(sh, 'G3', 'Pracovní oblast')
    for c, h in zip(lay.WV, spec['vals'] if nv > 1 else ['Výsledek']):
        head(sh, f'{c}3', h)
    head(sh, 'Q3', 'Řešení po krocích', BLUE)
    for c, h in zip(lay.SV, spec['vals'] if nv > 1 else ['Výsledek']):
        head(sh, f'{c}3', h, BLUE)
    head(sh, f'{lay.FC}3', 'Vzorec pro sloupec R', BLUE); head(sh, f'{lay.CC}3', 'Shoda s kroky', BLUE)
    sh.Rows(3).RowHeight = 32
    # inputs
    for key, label, vals, fmt in spec['inputs']:
        r = lay.inrow[key]
        textcell(sh, f'C{r}', label, valign=-4107)
        for c, v in zip(INCOLS, vals):
            cell = sh.Range(f'{c}{r}'); cell.Value = v; cell.NumberFormat = fmt
    # column A: task, procedure, source, equations
    r = 4
    for t in spec['text']:
        r = block(sh, r, t)
    r = block(sh, r, spec['postup'], italic=True)
    r = block(sh, r, spec['zdroj'], color=GREY)
    r = max(r, 32)
    head(sh, f'A{r}', 'Potřebné vztahy', BLUE)
    eqs = []
    r += 1
    for e in spec['eqs']:
        legend_rows = max(1, math.ceil(len(parse_rich(e['legend'])[0]) / 56))
        eqs.append(dict(e, eqRow=r, legendRow=r + e['rows'], legendRows=legend_rows))
        sh.Range(f'A{r + e["rows"]}:A{r + e["rows"] + legend_rows - 1}').Merge()
        textcell(sh, f'A{r + e["rows"]}', e['legend'], color=GREY)
        r += e['rows'] + legend_rows + 1
    a_end = r
    # work area and solution steps (same rows)
    for kind, it, row in lay.place:
        if kind == 'h':
            for a in (f'G{row}', f'Q{row}'):
                textcell(sh, a, it, bold=True, color=BLUE, wrap=False)
            continue
        label = f'{it["num"]}. {it["label"]}'
        textcell(sh, f'G{row}', label); textcell(sh, f'Q{row}', label)
        for k in range(nv):
            w = sh.Range(f'{lay.WV[k]}{row}'); fill(w, YELLOW); w.NumberFormat = it['fmt']; w.VerticalAlignment = -4160
            f = it['f'][min(k, len(it['f']) - 1)](Ctx(lay, k, row))
            c = sh.Range(f'{lay.SV[k]}{row}'); c.FormulaLocal = f; fill(c, SOL); c.NumberFormat = it['fmt']; c.VerticalAlignment = -4160
            if k == 0:
                textcell(sh, f'{lay.FC}{row}', plain_formula(f), wrap=False, raw=True)
    # yellow work table and helper table
    if tab:
        for j, h in enumerate(tab['head']):
            head(sh, f'{KCOLS[j]}3', h)
            head(sh, f'{lay.HC[j]}3', h, BLUE)
        for k in tab['keys']:
            row = lay.trow[k]
            ctx = Ctx(lay, 0, row)
            for j, fn in enumerate(tab['cols']):
                wc, hc = sh.Range(f'{KCOLS[j]}{row}'), sh.Range(f'{lay.HC[j]}{row}')
                wc.NumberFormat = tab['fmts'][j]; hc.NumberFormat = tab['fmts'][j]
                if fn is None:
                    wc.Value = k; hc.Value = k; fill(wc, WHITE); fill(hc, HELP)
                else:
                    fill(wc, YELLOW); hc.FormulaLocal = fn(ctx); fill(hc, HELP)
    # checks
    textcell(sh, f'Q{lay.check_head}', spec['check_head'], bold=True, color=BLUE, wrap=False)
    for row, (label, fchecks, fexps, fmt, cid) in zip(lay.check_rows, spec['checks']):
        textcell(sh, f'Q{row}', f'Kontrola: {label}')
        conds = []
        for k in range(nv):
            ctx = Ctx(lay, k, row)
            f = fchecks[min(k, len(fchecks) - 1)](ctx)
            c = sh.Range(f'{lay.SV[k]}{row}'); c.FormulaLocal = f; fill(c, CHECK); c.NumberFormat = fmt; c.VerticalAlignment = -4160
            conds.append(f'ABS({lay.SV[k]}{row}-{fexps[min(k, len(fexps) - 1)](ctx)})<0,000001')
            if k == 0:
                textcell(sh, f'{lay.FC}{row}', plain_formula(f), wrap=False, raw=True)
        s = sh.Range(f'{lay.CC}{row}')
        s.FormulaLocal = f'=KDYŽ({conds[0]};"ano";"ne")' if nv == 1 else f'=KDYŽ(A({";".join(conds)});"ano";"ne")'
        fill(s, CHECK); s.HorizontalAlignment = -4108; s.VerticalAlignment = -4160
    # interpretation
    r = lay.interp_head
    head(sh, f'Q{r}', 'Postup a interpretace', BLUE); sh.Range(f'Q{r}:{lay.FC}{r}').Merge()
    width = 60 + 13 * nv + 50
    lines = math.ceil(len(parse_rich(spec['interp'])[0]) / (width * 1.1))
    n = math.ceil(lines * 15.5 / 18) + 2
    sh.Range(f'Q{r + 1}:{lay.FC}{r + n}').Merge()
    textcell(sh, f'Q{r + 1}', spec['interp'])
    last = max(a_end, lay.interp_head + n, max(lay.trow.values(), default=4))
    sh.Rows(f'4:{last}').RowHeight = 18
    # chart
    if spec.get('chart'):
        add_chart(sh, lay, spec['chart'])
    # placeholder shape so that Excel creates a drawing part for the equations (removed when injecting them)
    ph = sh.Shapes.AddTextbox(1, 0, 0, 10, 10); ph.Name = 'Placeholder'
    # measure: labels must fit on one line (row 18 pt), header row 3 at most two lines (32 pt)
    problems = measure(sh, lay)
    # freeze header rows, select A1
    sh.Activate(); win = sh.Application.ActiveWindow
    win.ScrollRow = 1; win.ScrollColumn = 1
    win.SplitColumn = 0; win.SplitRow = 3; win.FreezePanes = True
    sh.Range('A1').Select()
    return eqs, problems


def measure(sh, lay):
    problems = []
    rows = [row for _k, _it, row in lay.place] + lay.check_rows + list(lay.inrow.values())
    for row in sorted(set(rows)):
        sh.Rows(row).AutoFit()
        h = sh.Rows(row).RowHeight
        if h > 18.5:
            problems.append(f'{sh.Name}!row {row}: {h} pt')
        sh.Rows(row).RowHeight = 18
    sh.Rows(3).AutoFit()
    if sh.Rows(3).RowHeight > 32.5:
        problems.append(f'{sh.Name}!row 3: {sh.Rows(3).RowHeight} pt')
    sh.Rows(3).RowHeight = 32
    return problems


def add_chart(sh, lay, ch):
    left = sh.Range(f'{lay.chart_col}4').Left; top = sh.Range(f'{lay.chart_col}4').Top
    shp = sh.Shapes.AddChart2(201, 51, left, top, 470, 280)
    shp.Name = 'Graf rozdělení'; shp.AlternativeText = ch['alt']
    c = shp.Chart
    while c.SeriesCollection().Count > 0:
        c.SeriesCollection(1).Delete()
    keys = lay.spec['table']['keys']
    r0, r1 = lay.trow[keys[0]], lay.trow[keys[-1]]
    s = c.SeriesCollection().NewSeries()
    s.Name = 'P(X = k)'
    s.Values = sh.Range(f'{lay.HC[3]}{r0}:{lay.HC[3]}{r1}')
    s.XValues = sh.Range(f'{lay.HC[0]}{r0}:{lay.HC[0]}{r1}')
    s.Format.Fill.ForeColor.RGB = bgr(BLUE); s.Format.Line.Visible = False; s.Format.Shadow.Visible = False
    c.ChartGroups(1).GapWidth = 60
    c.HasTitle = True
    plain, spans = parse_rich(ch['title'])
    c.ChartTitle.Text = plain
    for start, length, italic, _sub, _sup in spans:
        if italic:
            c.ChartTitle.GetCharacters(start, length).Font.Italic = True
    c.HasLegend = False
    ax = c.Axes(2); ax.MinimumScale = 0; ax.HasTitle = True; ax.AxisTitle.Text = ch['ytitle']
    ax.TickLabels.NumberFormatLocal = '0,00'
    c.Axes(1).HasTitle = True; c.Axes(1).AxisTitle.Text = ch['xtitle']


def build_stage1():
    pythoncom.CoInitialize()
    xl = win32com.client.DispatchEx('Excel.Application')
    xl.Visible = False; xl.DisplayAlerts = False; xl.ScreenUpdating = False
    wb = None
    try:
        wb = xl.Workbooks.Add()
        while wb.Worksheets.Count > 1:
            wb.Worksheets(wb.Worksheets.Count).Delete()
        prehled = wb.Worksheets(1); prehled.Name = 'Prehled'
        sheets = []
        for spec in SHEETS:
            sh = wb.Worksheets.Add(None, wb.Worksheets(wb.Worksheets.Count)); sh.Name = spec['name']
            sheets.append(sh)
        build_prehled(prehled)
        eq_layout, problems = {}, []
        for sh, spec in zip(sheets, SHEETS):
            eq_layout[spec['name']], p = build_task(xl, sh, spec)
            problems += p
        if problems:
            raise RuntimeError('Texts do not fit their rows: ' + '; '.join(problems))
        xl.CalculateFull()
        prehled.Activate(); prehled.Range('A1').Select()
        if os.path.exists(STAGE1): os.remove(STAGE1)
        wb.SaveAs(STAGE1, 51)
        wb.Close(False); wb = None
        return eq_layout
    finally:
        if wb is not None: wb.Close(False)
        xl.Quit(); del xl
        pythoncom.CoUninitialize()


# ---------------------------------------------------------------------------------------------------------------
# Equations: inject OMML text boxes into the drawing parts of the task sheets (replacing the placeholder shapes).
A_NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'
PT, ROW_PT, WIDTH = 12700, 18, 3560000


def eq_shape(it, sid, variant, num):
    if variant == 'math':
        paras = ''.join('<a:p><a:pPr algn="l"/><a14:m><m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
                        f'<m:oMathParaPr><m:jc m:val="left"/></m:oMathParaPr><m:oMath>{l}</m:oMath></m:oMathPara></a14:m></a:p>'
                        for l in it['lines'])
    else:
        paras = f'<a:p><a:r><a:rPr lang="cs-CZ" sz="1100"/><a:t>{escape(it["alt"])}</a:t></a:r></a:p>'
    cy = it['rows'] * ROW_PT * PT - 50000
    return (f'<xdr:sp macro="" textlink=""><xdr:nvSpPr><xdr:cNvPr id="{sid}" name="Rovnice {num}" '
            f'descr="{escape(it["alt"], {chr(34): "&quot;"})}"/><xdr:cNvSpPr txBox="1"/></xdr:nvSpPr><xdr:spPr><a:xfrm>'
            f'<a:off x="0" y="0"/><a:ext cx="{WIDTH}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            '<a:noFill/><a:ln><a:noFill/></a:ln></xdr:spPr><xdr:txBody><a:bodyPr vertOverflow="clip" horzOverflow="clip" '
            'wrap="square" lIns="36000" tIns="0" rIns="0" bIns="0" rtlCol="0" anchor="ctr"><a:noAutofit/></a:bodyPr>'
            f'<a:lstStyle/>{paras}</xdr:txBody></xdr:sp>')


def eq_anchors(items, id0):
    out = []
    for i, it in enumerate(items):
        cy = it['rows'] * ROW_PT * PT - 50000
        out.append(f'<xdr:oneCellAnchor><xdr:from><xdr:col>0</xdr:col><xdr:colOff>20000</xdr:colOff><xdr:row>{it["eqRow"] - 1}'
                   f'</xdr:row><xdr:rowOff>25000</xdr:rowOff></xdr:from><xdr:ext cx="{WIDTH}" cy="{cy}"/>'
                   '<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
                   f'<mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">'
                   f'{eq_shape(it, id0 + i, "math", i + 1)}</mc:Choice><mc:Fallback>{eq_shape(it, id0 + i, "text", i + 1)}</mc:Fallback>'
                   '</mc:AlternateContent><xdr:clientData/></xdr:oneCellAnchor>')
    return ''.join(out)


def inject_equations(src, dst, eq_layout):
    zin = zipfile.ZipFile(src)
    files = {n: zin.read(n) for n in zin.namelist()}
    infos = {i.filename: i for i in zin.infolist()}
    zin.close()
    txt = lambda p: files[p].decode('utf-8')
    wbx, wrel = txt('xl/workbook.xml'), txt('xl/_rels/workbook.xml.rels')
    target = {re.search(r'Id="([^"]+)"', m).group(1): re.search(r'Target="([^"]+)"', m).group(1)
              for m in re.findall(r'<Relationship\b[^>]*>', wrel)}
    total = 0
    for m in re.findall(r'<sheet\b[^>]*>', wbx):
        name = re.search(r'name="([^"]+)"', m).group(1)
        if name not in eq_layout:
            continue
        part = 'xl/' + target[re.search(r'r:id="([^"]+)"', m).group(1)].lstrip('/').replace('xl/', '', 1)
        relp = part.replace('worksheets/', 'worksheets/_rels/') + '.rels'
        sx = txt(part)
        dm = re.search(r'<drawing r:id="([^"]+)"/>', sx)
        if not dm:
            raise RuntimeError(f'{name}: sheet has no drawing part')
        rel = [r for r in re.findall(r'<Relationship\b[^>]*>', txt(relp)) if f'Id="{dm.group(1)}"' in r][0]
        dpart = 'xl/drawings/' + re.search(r'Target="(?:\.\./drawings/|/xl/drawings/)([^"]+)"', rel).group(1)
        dx = txt(dpart)
        anchors = list(re.finditer(r'<xdr:(twoCellAnchor|oneCellAnchor|absoluteAnchor)\b.*?</xdr:\1>', dx, re.S))
        ph = [a for a in anchors if 'name="Placeholder"' in a.group(0)]
        if len(ph) != 1:
            raise RuntimeError(f'{name}: expected one placeholder shape, found {len(ph)}')
        dx = dx[:ph[0].start()] + dx[ph[0].end():]
        max_id = max([1] + [int(x) for x in re.findall(r'<xdr:cNvPr id="(\d+)"', dx)])
        root_tag = re.search(r'<xdr:wsDr[^>]*>', dx).group(0)
        if 'xmlns:a="' not in root_tag:
            dx = dx.replace('<xdr:wsDr ', f'<xdr:wsDr xmlns:a="{A_NS}" ', 1)
        dx = dx.replace('</xdr:wsDr>', eq_anchors(eq_layout[name], max_id + 1) + '</xdr:wsDr>')
        files[dpart] = dx.encode('utf-8')
        total += len(eq_layout[name])
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(infos[n], data)
    return total


# ---------------------------------------------------------------------------------------------------------------
# Verification (used after building and in --check mode).
def close(a, b):
    if isinstance(a, str) or isinstance(b, str) or a is None or b is None:
        return a == b
    return abs(a - b) <= 1e-9 * max(1.0, abs(b))


def verify(wb, eq_expected):
    report = {'sheets': {}}
    eq = charts = errors = 0
    failures = []
    for sh in wb.Worksheets:
        uv = sh.UsedRange.Value
        uv = uv if isinstance(uv, tuple) else ((uv,),)
        errors += sum(1 for row in uv for v in row if isinstance(v, int) and v <= -2146826200)
        n_eq = n_ch = 0
        for s in sh.Shapes:
            if s.HasChart:
                n_ch += 1; continue
            if s.TextFrame2.TextRange.MathZones.Count < 1:
                failures.append(f'{sh.Name}: shape without equation {s.Name}')
            elif not s.AlternativeText:
                failures.append(f'{sh.Name}: equation {s.Name} without alternative text')
            n_eq += 1
        eq += n_eq; charts += n_ch
        if sh.Name == 'Prehled':
            continue
        spec = next(s for s in SHEETS if s['name'] == sh.Name)
        lay = Layout(spec)
        nv = len(spec['vals'])
        info = {'equations': n_eq, 'charts': n_ch, 'checks': [], 'yellow': 0, 'yellow_nonempty': 0, 'values': {},
                'formulas': {}, 'compared': 0}
        # yellow cells (work area and work tables) must be empty
        last = max(lay.interp_head, max(lay.trow.values(), default=4)) + 2
        for col in ['H', 'I'] + KCOLS:
            rng = sh.Range(f'{col}4:{col}{last}')
            fs = rng.Formula
            for i, (f,) in enumerate(fs):
                cell = sh.Range(f'{col}{4 + i}')
                if cell.Interior.Color == bgr(YELLOW):
                    info['yellow'] += 1
                    if f != '':
                        info['yellow_nonempty'] += 1
        # labels in the work area mirror the solution (same number, label and row)
        for kind, it, row in lay.place:
            g, q = sh.Range(f'G{row}').Value, sh.Range(f'Q{row}').Value
            if g != q or not g:
                failures.append(f'{sh.Name}!G{row}/Q{row}: work label differs from solution label')
            if kind == 'step':
                for k in range(nv):
                    if sh.Range(f'{lay.WV[k]}{row}').Interior.Color != bgr(YELLOW):
                        failures.append(f'{sh.Name}!{lay.WV[k]}{row}: work cell is not yellow')
                ftxt = sh.Range(f'{lay.FC}{row}').Value
                floc = sh.Range(f'{lay.SV[0]}{row}').FormulaLocal
                if ftxt != plain_formula(floc):
                    failures.append(f'{sh.Name}!{lay.FC}{row}: formula text differs from the Czech formula ({ftxt} / {floc})')
        # step values, check values and helper table against the independent computation
        E = IND[sh.Name]
        for sid, row in lay.rows.items():
            exp = E['steps'][sid]
            exp = exp if isinstance(exp, list) else [exp]
            for k in range(nv):
                addr = f'{lay.SV[k]}{row}'
                v = sh.Range(addr).Value
                info['values'][addr] = v; info['formulas'][addr] = sh.Range(addr).FormulaLocal
                info['compared'] += 1
                if not close(v, exp[k]):
                    failures.append(f'{sh.Name}!{addr} ({sid}): Excel {v} != Python {exp[k]}')
        for row, (_l, _f, _e, _fmt, cid) in zip(lay.check_rows, spec['checks']):
            exp = E['checks'][cid]
            exp = exp if isinstance(exp, list) else [exp]
            for k in range(nv):
                addr = f'{lay.SV[k]}{row}'
                v = sh.Range(addr).Value
                info['values'][addr] = v; info['formulas'][addr] = sh.Range(addr).FormulaLocal
                info['compared'] += 1
                if not close(v, exp[k]):
                    failures.append(f'{sh.Name}!{addr} ({cid}): Excel {v} != Python {exp[k]}')
            res = sh.Range(f'{lay.CC}{row}').Value
            info['checks'].append(res)
            if res != 'ano':
                failures.append(f'{sh.Name}!{lay.CC}{row}: check "{res}"')
        for (k, j), exp in E['table'].items():
            addr = f'{lay.HC[j]}{lay.trow[k]}'
            v = sh.Range(addr).Value
            info['compared'] += 1
            if not close(v, exp):
                failures.append(f'{sh.Name}!{addr}: Excel {v} != Python {exp}')
        if info['yellow_nonempty']:
            failures.append(f'{sh.Name}: {info["yellow_nonempty"]} yellow cells are not empty')
        if spec.get('chart') and n_ch != 1:
            failures.append(f'{sh.Name}: expected one chart, found {n_ch}')
        if n_eq != len(spec['eqs']):
            failures.append(f'{sh.Name}: {n_eq} equations, expected {len(spec["eqs"])}')
        report['sheets'][sh.Name] = info
    report.update(equations=eq, charts=charts, errors=errors)
    if errors:
        failures.append(f'formula errors: {errors}')
    if eq != eq_expected:
        failures.append(f'equations {eq} != {eq_expected}')
    report['failures'] = failures
    return report


def summary(rep):
    n_checks = sum(len(i['checks']) for i in rep['sheets'].values())
    n_yellow = sum(i['yellow'] for i in rep['sheets'].values())
    n_cmp = sum(i['compared'] for i in rep['sheets'].values())
    return (f'{rep["errors"]} formula errors, {n_checks} checks "ano", {rep["equations"]} equations, {rep["charts"]} chart(s), '
            f'{n_yellow} yellow cells empty, {n_cmp} values equal to the independent Python computation')


def open_and_verify(path, save_as=None):
    pythoncom.CoInitialize()
    xl = win32com.client.DispatchEx('Excel.Application')
    xl.Visible = False; xl.DisplayAlerts = False
    wb = None
    try:
        wb = xl.Workbooks.Open(path, 0, save_as is None)
        xl.CalculateFullRebuild()
        rep = verify(wb, sum(len(s['eqs']) for s in SHEETS))
        if rep['failures']:
            raise RuntimeError('Verification failed:\n  ' + '\n  '.join(rep['failures']))
        if save_as:
            for sh in wb.Worksheets:
                sh.Activate(); sh.Range('A1').Select(); xl.ActiveWindow.ScrollRow = 1; xl.ActiveWindow.ScrollColumn = 1
            wb.Worksheets('Prehled').Activate()
            if os.path.exists(save_as): os.remove(save_as)
            wb.SaveAs(save_as, 51)
        wb.Close(False); wb = None
        return rep
    finally:
        if wb is not None: wb.Close(False)
        xl.Quit(); del xl
        pythoncom.CoUninitialize()


if __name__ == '__main__':
    if args.check:
        rep = open_and_verify(TARGET)
        print(f'Chapter 5 exercise workbook OK ({args.out}): {summary(rep)}')
        sys.exit(0)
    eq_layout = build_stage1()
    n_eq = inject_equations(STAGE1, STAGE2, eq_layout)
    rep = open_and_verify(STAGE2, save_as=FINAL)
    with open(VALUES, 'w', encoding='utf-8') as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1, default=str)
    rep2 = open_and_verify(FINAL)  # the saved file verifies as well
    shutil.copyfile(FINAL, TARGET)
    print(f'Chapter 5 exercise workbook: {summary(rep2)} -> {args.out}')
