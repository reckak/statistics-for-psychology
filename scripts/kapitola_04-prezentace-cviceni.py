# Companion workbook for the chapter 4 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_04/kapitola_04_normalni_rozdeleni_cviceni.xlsx
#
# Layout of the exercise workbooks of chapters 9 and 10: sheet Prehled, then one sheet per task. Column A holds the
# title, task, procedure, source and "Potřebné vztahy" with native Excel equations (OMML with alternative text); inputs
# are in C:E (header row 3); the yellow work area has labels in G and one value column per compared case from H, and
# for calculations per value a yellow table in K:O; the step-by-step solution has the same numbered rows (labels in Q,
# values from R, formula text, green "Kontrola funkcí Excelu" rows with the column "Shoda s kroky"), its finished
# helper tables stand right of the check column, and "Postup a interpretace" follows below the checks.
# The tasks adapt Howell (2013), exercises 3.1-3.4, 3.6-3.8, 3.13-3.16, 3.18 and 3.20-3.21 (see sheet Prehled).
#
# Build: desktop Excel for Windows in its own hidden instance (pywin32 COM), Czech formulas through FormulaLocal;
# number formats in Czech notation ('0,000'), as in the chapter 2 generator. Steps: Excel builds stage1.xlsx in tmp/
# -> equations are injected into the drawing parts (stdlib zipfile) -> a second hidden Excel instance recalculates,
# verifies equations, formula errors, empty yellow cells and "ano" in all checks, writes the values of the solution
# cells to JSON for the independent check and saves the final file; only then is the target replaced.
#
# Run from the project root (Windows, desktop Excel with Czech formula names, Python 3 with pywin32):
#   py scripts/kapitola_04-prezentace-cviceni.py
import argparse, json, math, os, re, shutil
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_04/kapitola_04_normalni_rozdeleni_cviceni.xlsx')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter04-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

INK, BLUE, YELLOW, SOL, CHECK, HELP, GREY, WHITE = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'E2EFDA', 'EEF5FB', '576574', 'FFFFFF'
TOL = '0,000001'


def bgr(hexrgb):
    r, g, b = int(hexrgb[0:2], 16), int(hexrgb[2:4], 16), int(hexrgb[4:6], 16)
    return r + 256 * g + 65536 * b


def col_letter(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


# Columns (1-based): G = work labels, H.. = work values, K:O = yellow work tables, Q = solution labels, R.. = values.
G, H0, K0, Q, R0 = 7, 8, 11, 17, 18
VALUES16 = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 6, 6, 7]   # Howell (2013), exercise 3.1
DATA_ROWS = range(4, 20)

# ---------------------------------------------------------------------------------------------------------------
# Equations (OMML). Textbook notation: m, s, x_i, z_i, n (italic); μ, σ upright; z_p with the share p as subscript.
SZ = 1300


def rp(i):
    return (f'<a:rPr lang="cs-CZ" sz="{SZ}" i="{i}"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
            '<a:latin typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/>'
            '<a:ea typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/></a:rPr>')


CTRL = f'<m:ctrlPr>{rp(1)}</m:ctrlPr>'
def R(t): return f'<m:r>{rp(1)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'                       # italic symbol
def N(t): return f'<m:r><m:rPr><m:nor/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'    # normal text
def M(t): return f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'  # upright math
def F(a, b): return f'<m:f><m:fPr>{CTRL}</m:fPr><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'
def SUB(e, s): return f'<m:sSub><m:sSubPr>{CTRL}</m:sSubPr><m:e>{e}</m:e><m:sub>{s}</m:sub></m:sSub>'
def SUP(e, s): return f'<m:sSup><m:sSupPr>{CTRL}</m:sSupPr><m:e>{e}</m:e><m:sup>{s}</m:sup></m:sSup>'
def RAD(e): return f'<m:rad><m:radPr><m:degHide m:val="1"/>{CTRL}</m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'
def PAR(e): return f'<m:d><m:dPr>{CTRL}</m:dPr><m:e>{e}</m:e></m:d>'
def SUM(e): return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{CTRL}</m:naryPr>'
                    f'<m:sub>{R("i")}{M("=1")}</m:sub><m:sup>{R("n")}</m:sup><m:e>{e}</m:e></m:nary>')


XI, ZI = SUB(R('x'), R('i')), SUB(R('z'), R('i'))
MU, SIG = M('μ'), M('σ')
EQ_Z = dict(lines=[R('z') + M(' = ') + F(R('x') + M(' − ') + MU, SIG)], rows=3, alt='z = (x − μ) / σ')
EQ_X = dict(lines=[R('x') + M(' = ') + MU + M(' + ') + SIG + R('z')], rows=2, alt='x = μ + σz')
EQ_ZP = dict(lines=[SUB(R('z'), R('p')) + N(' = NORM.S.INV(') + R('p') + N(')')], rows=2, alt='z_p = NORM.S.INV(p)')
EQ_DIST = dict(lines=[N('podíl nejvýše ') + R('x') + N(' = NORM.S.DIST(') + R('z') + N('; PRAVDA)')], rows=2,
               alt='podíl nejvýše x = NORM.S.DIST(z; PRAVDA)')

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications. Items: ('h', text) group heading; ('step', dict(id, label, fmt, f)) with f a list of
# functions (one per value column, None = no value) that receive the context X and return a Czech formula.
SHEETS = []


def steps(*cols):
    return list(cols)


POSTUP_DIST = ('Postup: počítejte po krocích ve žluté oblasti; každý žlutý řádek je jeden mezivýsledek a stejný řádek '
               'řešení po krocích ukazuje jeho hodnotu. Plochu normovaného normálního rozdělení vlevo od *z* vrací '
               'funkce NORM.S.DIST s argumentem PRAVDA, *z* pro zadaný podíl vlevo funkce NORM.S.INV. Funkce NORM.DIST '
               'a NORM.INV s původním průměrem a směrodatnou odchylkou použijte až nakonec jako kontrolu.')

# --- U1: mean, standard deviation and z-scores
SHEETS.append(dict(
    name='U1_z_skor', title='Úkol 1: Průměr, směrodatná odchylka a *z*-skóry',
    sub='Šestnáct hodnot bez udané jednotky (učebnicový početní příklad), seřazené vzestupně. Žádný údaj nechybí.',
    inputs=dict(head=['Číslo', 'Hodnota *x*'], rows=[[i + 1, v] for i, v in enumerate(VALUES16)], label_col=False),
    text=['Oblast D4:D19 obsahuje šestnáct hodnot *x*; sloupec C je jen jejich pořadové číslo.',
          'Úkol 1. a) Spočítejte průměr *m* a výběrovou směrodatnou odchylku *s*. b) Ve žluté tabulce K4:N19 převeďte '
          'každou hodnotu na *z*-skór a ověřte, že *z*-skóry mají průměr 0 a směrodatnou odchylku 1. c) Jaké *z*-skóry '
          'by měly hodnoty 2,5; 6,2 a 9? Co tato čísla říkají o poloze hodnot vůči souboru?'],
    postup=('Postup: pracujte v pořadí kroků: průměr (kroky 1–3), ve žluté tabulce K4:N19 odchylky od průměru a jejich '
            'čtverce, směrodatná odchylka (kroky 4–6), v tabulce *z*-skóry a jejich čtverce a nakonec kroky 7–13. Každý '
            'žlutý řádek je jeden mezivýsledek; stejný řádek řešení po krocích ukazuje jeho hodnotu. Funkce PRŮMĚR, '
            'SMODCH.VÝBĚR.S a STANDARDIZE použijte až nakonec jako kontrolu.'),
    source='Zdroj: Howell (2013), s. 79, úlohy 3.1–3.2. Česká adaptace.',
    eqs=[dict(lines=[R('m') + M(' = ') + F(SUM(XI), R('n'))], rows=4, alt='m = součet x_i pro i od 1 do n, dělený n',
              legend='*m* = průměr; *n* = počet hodnot; *x*_{*i*} = *i*-tá hodnota; Σ = součet přes všechny hodnoty.'),
         dict(lines=[R('s') + M(' = ') + RAD(F(SUM(SUP(PAR(XI + M(' − ') + R('m')), M('2'))), R('n') + M(' − 1')))], rows=5,
              alt='s = odmocnina ze součtu (x_i − m)^2 děleného (n − 1)',
              legend='*s* = výběrová směrodatná odchylka; *x*_{*i*} − *m* = odchylka od průměru; součet čtverců dělíme *n* − 1.'),
         dict(lines=[ZI + M(' = ') + F(XI + M(' − ') + R('m'), R('s'))], rows=3, alt='z_i = (x_i − m) / s',
              legend='*z*_{*i*} = *z*-skór *i*-té hodnoty: o kolik směrodatných odchylek leží nad průměrem (kladný), '
                     'nebo pod ním (záporný).')],
    k=1, heads=['Výsledek'],
    work_table=['*x* − *m*', '(*x* − *m*)²', '*z*', '*z*²'],
    helper=dict(heads=['*x* − *m*', '(*x* − *m*)²', '*z*', '*z*²'], fmts=['0,000', '0,000', '0,000', '0,000'],
                f=[lambda X, r: f'=D{r}-{X.s("m")}', lambda X, r: f'={X.h(0, r)}^2',
                   lambda X, r: f'={X.h(0, r)}/{X.s("s")}', lambda X, r: f'={X.h(2, r)}^2']),
    items=[('h', 'a) Průměr a směrodatná odchylka'),
           ('step', dict(id='n', label='Počet hodnot *n*', fmt='0', f=[lambda X: '=POČET($D$4:$D$19)'])),
           ('step', dict(id='sum', label='Součet hodnot', fmt='0', f=[lambda X: '=SUMA($D$4:$D$19)'])),
           ('step', dict(id='m', label='Průměr *m* = součet / *n*', fmt='0,000', f=[lambda X: f'={X.s("sum")}/{X.s("n")}'])),
           ('step', dict(id='ss', label='Součet čtverců odchylek (sloupec „(*x* − *m*)²“ tabulky)', fmt='0,000',
                         f=[lambda X: f'=SUMA({X.hr(1)})'])),
           ('step', dict(id='var', label='Rozptyl = součet čtverců / (*n* − 1)', fmt='0,000', f=[lambda X: f'={X.s("ss")}/({X.s("n")}-1)'])),
           ('step', dict(id='s', label='Směrodatná odchylka *s* = odmocnina z rozptylu', fmt='0,000', f=[lambda X: f'=ODMOCNINA({X.s("var")})'])),
           ('h', 'b) *z*-skóry souboru (tabulka)'),
           ('step', dict(id='sumz', label='Součet *z*-skórů (sloupec „*z*“, zaokrouhleno na 10 míst)', fmt='0,000',
                         f=[lambda X: f'=ZAOKROUHLIT(SUMA({X.hr(2)});10)'])),
           ('step', dict(id='mz', label='Průměr *z*-skórů = součet / *n* (vyjde 0)', fmt='0,000', f=[lambda X: f'={X.s("sumz")}/{X.s("n")}'])),
           ('step', dict(id='ssz', label='Součet čtverců *z*-skórů (sloupec „*z*²“)', fmt='0,000', f=[lambda X: f'=SUMA({X.hr(3)})'])),
           ('step', dict(id='sz', label='*s* *z*-skórů = odmocnina z (součtu čtverců / (*n* − 1))', fmt='0,000',
                         f=[lambda X: f'=ODMOCNINA({X.s("ssz")}/({X.s("n")}-1))'])),
           ('h', 'c) *z*-skóry hodnot mimo soubor'),
           ('step', dict(id='z25', label='*z*-skór hodnoty 2,5 = (2,5 − *m*) / *s*', fmt='0,000', f=[lambda X: f'=(2,5-{X.s("m")})/{X.s("s")}'])),
           ('step', dict(id='z62', label='*z*-skór hodnoty 6,2 = (6,2 − *m*) / *s*', fmt='0,000', f=[lambda X: f'=(6,2-{X.s("m")})/{X.s("s")}'])),
           ('step', dict(id='z9', label='*z*-skór hodnoty 9 = (9 − *m*) / *s*', fmt='0,000', f=[lambda X: f'=(9-{X.s("m")})/{X.s("s")}']))],
    checks=[('PRŮMĚR (AVERAGE)(hodnoty) = *m*', [lambda X: '=PRŮMĚR($D$4:$D$19)'], ['m'], '0,000'),
            ('SMODCH.VÝBĚR.S (STDEV.S)(hodnoty) = *s*', [lambda X: '=SMODCH.VÝBĚR.S($D$4:$D$19)'], ['s'], '0,000'),
            ('STANDARDIZE(9; *m*; *s*)', [lambda X: f'=STANDARDIZE(9;{X.s("m")};{X.s("s")})'], ['z9'], '0,000')],
    interp=('a) Součet 64 vydělený 16 hodnotami dává *m* = 4. Odchylky od průměru mají součet 0, jejich čtverce součet 40; '
            'rozptyl je 40 / 15 ≈ 2,667 a *s* ≈ 1,633. b) *z*-skór vznikne tak, že odchylku od průměru vydělíme *s*: '
            'nejmenší hodnota 1 má *z* ≈ −1,837, největší hodnota 7 má *z* ≈ 1,837. *z*-skóry mají průměr 0 a směrodatnou '
            'odchylku 1, tvar rozdělení se ale nezměnil. c) Hodnota 2,5 leží asi 0,92 směrodatné odchylky pod průměrem '
            '(*z* ≈ −0,919), 6,2 asi 1,35 směrodatné odchylky nad ním (*z* ≈ 1,347) a 9 o více než 3 směrodatné odchylky '
            'nad ním (*z* ≈ 3,062); ve srovnání s tímto souborem by byla velmi neobvyklá. Howell hodnoty označuje za '
            'populaci se směrodatnou odchylkou 1,63; ta odpovídá dělení *n* − 1, proto zde počítáme výběrovou *s*.'),
))

# --- U2: shares below a boundary and between two limits
SHEETS.append(dict(
    name='U2_podily', title='Úkol 2: Podíly pod hranicí a mezi dvěma mezemi',
    sub='Model počtu zákazníků *N*(975, 15); průměr i směrodatná odchylka jsou v počtech osob.',
    inputs=dict(head=['Vstup', 'Hodnota'], rows=[['Průměr μ', 975], ['Směrodatná odchylka σ', 15], ['Hranice v a)', 975],
                                               ['Hranice v b)', 990], ['Dolní mez v c)', 960], ['Horní mez v c)', 990]]),
    text=['Mnoho posuzovatelů počítalo, kolik lidí ráno vešlo do obchodního domu. Někteří část lidí přehlédli, jiní '
          'některé započítali dvakrát. Počty mají průměr 975 a směrodatnou odchylku 15; předpokládejte normální rozdělení.',
          'Úkol 2. Jaký podíl počtů leží a) nejvýše na 975, b) nejvýše na 990, c) mezi 960 a 990? Výsledky vyjádřete '
          'i v procentech. Nejprve si hledané plochy načrtněte.'],
    postup=POSTUP_DIST,
    source='Zdroj: Howell (2013), s. 79, úloha 3.3. Česká adaptace se změněným pořadím otázek.',
    eqs=[dict(EQ_Z, legend='*z* = poloha hranice v jednotkách směrodatné odchylky; *x* = hranice na původní škále; '
                           'μ = průměr modelu; σ = směrodatná odchylka modelu.'),
         dict(EQ_DIST, legend='NORM.S.DIST s argumentem PRAVDA vrací plochu normovaného normálního rozdělení vlevo od *z*.'),
         dict(lines=[N('podíl mezi mezemi = podíl nejvýše po horní mez'), N('                         − podíl nejvýše po dolní mez')],
              rows=3, alt='podíl mezi mezemi = podíl nejvýše po horní mez − podíl nejvýše po dolní mez',
              legend='Plocha do horní meze obsahuje i celou plochu do dolní meze. Celková plocha pod křivkou je 1.')],
    k=1, heads=['Výsledek'],
    items=[('h', 'a) Nejvýše 975'),
           ('step', dict(id='z1', label='*z*-skór hranice = (975 − μ) / σ', fmt='0,000', f=[lambda X: '=($D$6-$D$4)/$D$5'])),
           ('step', dict(id='p1', label='Podíl nejvýše 975 = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000', f=[lambda X: f'=NORM.S.DIST({X.s("z1")};PRAVDA)'])),
           ('h', 'b) Nejvýše 990'),
           ('step', dict(id='z2', label='*z*-skór hranice = (990 − μ) / σ', fmt='0,000', f=[lambda X: '=($D$7-$D$4)/$D$5'])),
           ('step', dict(id='p2', label='Podíl nejvýše 990 = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000', f=[lambda X: f'=NORM.S.DIST({X.s("z2")};PRAVDA)'])),
           ('h', 'c) Mezi 960 a 990'),
           ('step', dict(id='z3', label='*z*-skór dolní meze = (960 − μ) / σ', fmt='0,000', f=[lambda X: '=($D$8-$D$4)/$D$5'])),
           ('step', dict(id='p3', label='Podíl nejvýše 960 = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000', f=[lambda X: f'=NORM.S.DIST({X.s("z3")};PRAVDA)'])),
           ('step', dict(id='p4', label='Podíl mezi mezemi = podíl nejvýše 990 − podíl nejvýše 960', fmt='0,000', f=[lambda X: f'={X.s("p2")}-{X.s("p3")}']))],
    checks=[('NORM.DIST(975; μ; σ; PRAVDA)', [lambda X: '=NORM.DIST($D$6;$D$4;$D$5;PRAVDA)'], ['p1'], '0,000'),
            ('NORM.DIST(990; μ; σ; PRAVDA)', [lambda X: '=NORM.DIST($D$7;$D$4;$D$5;PRAVDA)'], ['p2'], '0,000'),
            ('rozdíl dvou NORM.DIST', [lambda X: '=NORM.DIST($D$9;$D$4;$D$5;PRAVDA)-NORM.DIST($D$8;$D$4;$D$5;PRAVDA)'], ['p4'], '0,000')],
    interp=('a) 975 je přesně průměr (*z* = 0); vlevo od průměru leží polovina plochy, podíl je 0,500, tedy 50 %. b) 990 '
            'leží (990 − 975) / 15 = 1 směrodatnou odchylku nad průměrem; NORM.S.DIST(1; PRAVDA) ≈ 0,841, takže 84,1 % '
            'počtů je nejvýše 990. c) Dolní mez 960 má *z* = −1 a vlevo od ní leží 0,159. Plocha do 990 obsahuje i plochu '
            'do 960, proto ji odečteme: 0,841 − 0,159 = 0,683, tedy 68,3 % počtů leží mezi 960 a 990, známý podíl ± 1 '
            'směrodatné odchylky z pravidla 68–95–99,7. Počet lidí je diskrétní, při směrodatné odchylce 15 je ale spojitý '
            'model přiměřeným přiblížením; v modelu se „méně než“ a „nejvýše“ neliší.'),
))

# --- U3: from a share back to the boundary
SHEETS.append(dict(
    name='U3_hranice', title='Úkol 3: Od podílu zpět k hranici',
    sub='Model počtu zákazníků *N*(975, 15), stejně jako na listu U2_podily.',
    inputs=dict(head=['Vstup', 'Hodnota'], rows=[['Průměr μ', 975], ['Směrodatná odchylka σ', 15], ['Prostřední podíl v a)', 0.5],
                                               ['Podíl vlevo v b)', 0.75], ['Prostřední podíl v c)', 0.95]],
                fmts={6: '0,00', 7: '0,00', 8: '0,00'}),
    text=['Pokračujeme v příkladu s počítáním zákazníků: počty mají normální rozdělení s průměrem 975 a směrodatnou '
          'odchylkou 15.',
          'Úkol 3. a) Mezi kterými dvěma počty leží prostředních 50 % výsledků? b) Pod kterým počtem leží 75 % výsledků? '
          'c) Mezi kterými počty leží prostředních 95 % výsledků? U každé otázky nejprve určete podíl vlevo od hledané hranice.'],
    postup=POSTUP_DIST,
    source='Zdroj: Howell (2013), s. 79, úloha 3.4. Česká adaptace.',
    eqs=[dict(lines=[N('podíl v každém chvostu = ') + F(N('1 − prostřední podíl'), M('2'))], rows=3,
              alt='podíl v každém chvostu = (1 − prostřední podíl) / 2',
              legend='Mimo prostřední interval zbývá 1 − prostřední podíl; dělí se rovným dílem do obou chvostů. Horní '
                     'mez má vlevo 1 − podíl v chvostu.'),
         dict(EQ_ZP, legend='*z*_{*p*} = kvantil normovaného normálního rozdělení: vlevo od něj leží podíl *p* (0 < *p* < 1).'),
         dict(EQ_X, legend='Zpětný převod: *x* = hranice na původní škále; μ a σ = průměr a směrodatná odchylka modelu.')],
    k=1, heads=['Výsledek'],
    items=[('h', 'a) Prostředních 50 %'),
           ('step', dict(id='t1', label='Podíl v každém chvostu = (1 − prostřední podíl) / 2', fmt='0,000', f=[lambda X: '=(1-$D$6)/2'])),
           ('step', dict(id='u1', label='Podíl vlevo od horní meze = 1 − podíl v chvostu', fmt='0,000', f=[lambda X: f'=1-{X.s("t1")}'])),
           ('step', dict(id='zl1', label='*z* dolní meze = NORM.S.INV(podíl v chvostu)', fmt='0,000', f=[lambda X: f'=NORM.S.INV({X.s("t1")})'])),
           ('step', dict(id='zu1', label='*z* horní meze = NORM.S.INV(podíl vlevo od horní meze)', fmt='0,000', f=[lambda X: f'=NORM.S.INV({X.s("u1")})'])),
           ('step', dict(id='l1', label='Dolní mez = μ + σ × *z* dolní meze', fmt='0,00', f=[lambda X: f'=$D$4+$D$5*{X.s("zl1")}'])),
           ('step', dict(id='h1', label='Horní mez = μ + σ × *z* horní meze', fmt='0,00', f=[lambda X: f'=$D$4+$D$5*{X.s("zu1")}'])),
           ('h', 'b) 75 % vlevo: jediná hranice'),
           ('step', dict(id='z75', label='*z*_{0,75} = NORM.S.INV(0,75)', fmt='0,000', f=[lambda X: '=NORM.S.INV($D$7)'])),
           ('step', dict(id='p75', label='75. percentil = μ + σ × *z*_{0,75}', fmt='0,00', f=[lambda X: f'=$D$4+$D$5*{X.s("z75")}'])),
           ('h', 'c) Prostředních 95 %'),
           ('step', dict(id='t2', label='Podíl v každém chvostu = (1 − prostřední podíl) / 2', fmt='0,000', f=[lambda X: '=(1-$D$8)/2'])),
           ('step', dict(id='u2', label='Podíl vlevo od horní meze = 1 − podíl v chvostu', fmt='0,000', f=[lambda X: f'=1-{X.s("t2")}'])),
           ('step', dict(id='zu2', label='*z* horní meze = NORM.S.INV(podíl vlevo od horní meze)', fmt='0,000', f=[lambda X: f'=NORM.S.INV({X.s("u2")})'])),
           ('step', dict(id='l2', label='Dolní mez = μ − σ × *z* horní meze (souměrnost)', fmt='0,00', f=[lambda X: f'=$D$4-$D$5*{X.s("zu2")}'])),
           ('step', dict(id='h2', label='Horní mez = μ + σ × *z* horní meze', fmt='0,00', f=[lambda X: f'=$D$4+$D$5*{X.s("zu2")}']))],
    checks=[('NORM.INV(0,25; μ; σ) = dolní mez v a)', [lambda X: '=NORM.INV((1-$D$6)/2;$D$4;$D$5)'], ['l1'], '0,00'),
            ('NORM.INV(0,75; μ; σ) = 75. percentil', [lambda X: '=NORM.INV($D$7;$D$4;$D$5)'], ['p75'], '0,00'),
            ('NORM.INV(0,025; μ; σ) = dolní mez v c)', [lambda X: '=NORM.INV((1-$D$8)/2;$D$4;$D$5)'], ['l2'], '0,00'),
            ('NORM.INV(0,975; μ; σ) = horní mez v c)', [lambda X: '=NORM.INV(1-(1-$D$8)/2;$D$4;$D$5)'], ['h2'], '0,00')],
    interp=('a) Mimo prostředních 50 % zbývá 50 %, na každý chvost 25 %. Dolní mez má vlevo 0,25, horní 0,75. '
            'NORM.S.INV(0,75) ≈ 0,674 (hodnota k zapamatování), takže meze jsou 975 ± 15 × 0,674, přibližně 964,88 '
            'a 985,12 zákazníka. b) Pod hledaným počtem leží 75 %: jde o 75. percentil, tedy o horní mez z a), přibližně '
            '985,12. c) Na každý chvost zbývá 2,5 %, horní mez má vlevo 0,975. NORM.S.INV(0,975) ≈ 1,960, meze jsou '
            '975 ± 29,40, tedy přibližně 945,60 a 1004,40. Interval popisuje rozdělení jednotlivých počtů v modelu; nejde '
            'o interval spolehlivosti průměru.'),
))

# --- U4: two groups, the same difference of means
SHEETS.append(dict(
    name='U4_dve_skupiny', title='Úkol 4: Stejný rozdíl průměrů, různé podíly',
    sub='Čtenářské skóry (body): 4. třída *N*(25, 5), 9. třída *N*(30, 10).',
    inputs=dict(head=['Parametr modelu', '4. třída', '9. třída'], rows=[['Průměr μ', 25, 30], ['Směrodatná odchylka σ', 5, 10]]),
    text=['Čtenářské skóry žáků 4. třídy mají průměr 25 a směrodatnou odchylku 5, skóry žáků 9. třídy průměr 30 '
          'a směrodatnou odchylku 10. Předpokládejte, že obě rozdělení jsou normální.',
          'Úkol 4. a) Kolik procent čtvrťáků má lepší výsledek než průměrný deváťák? b) Kolik procent deváťáků má horší '
          'výsledek než průměrný čtvrťák? c) Proč se oba podíly liší, přestože rozdíl průměrů je v obou otázkách 5 bodů? '
          'Za jakých podmínek by se rovnaly?'],
    postup=('Postup: v každé skupině hledáme polohu průměru druhé skupiny ve vlastním rozdělení; sloupec H patří 4. třídě, '
            'sloupec I 9. třídě. Počítejte po krocích ve žluté oblasti; každý žlutý řádek je jeden mezivýsledek. Plochu vlevo '
            'od *z* vrací NORM.S.DIST s argumentem PRAVDA; funkci NORM.DIST použijte až nakonec jako kontrolu.'),
    source='Zdroj: Howell (2013), s. 79–80, úlohy 3.6–3.7. Česká adaptace.',
    eqs=[dict(EQ_Z, legend='Hranicí *x* je průměr druhé skupiny; μ a σ jsou průměr a směrodatná odchylka vlastní skupiny.'),
         dict(lines=[N('podíl nad ') + R('x') + N(' = 1 − NORM.S.DIST(') + R('z') + N('; PRAVDA)')], rows=2,
              alt='podíl nad x = 1 − NORM.S.DIST(z; PRAVDA)',
              legend='NORM.S.DIST vrací plochu vlevo od *z*; plocha vpravo je doplněk do 1.')],
    k=2, heads=['4. třída', '9. třída'],
    items=[('h', 'a), b) Průměr druhé skupiny ve vlastním rozdělení'),
           ('step', dict(id='x', label='Hranice = průměr druhé skupiny', fmt='0', f=[lambda X: '=$E$4', lambda X: '=$D$4'])),
           ('step', dict(id='z', label='*z*-skór hranice = (hranice − μ) / σ vlastní skupiny', fmt='0,000',
                         f=[lambda X: f'=({X.s("x", 0)}-$D$4)/$D$5', lambda X: f'=({X.s("x", 1)}-$E$4)/$E$5'])),
           ('step', dict(id='lo', label='Podíl nejvýše po hranici = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000',
                         f=[lambda X: f'=NORM.S.DIST({X.s("z", 0)};PRAVDA)', lambda X: f'=NORM.S.DIST({X.s("z", 1)};PRAVDA)'])),
           ('step', dict(id='hi', label='Podíl nad hranicí = 1 − podíl nejvýše po hranici', fmt='0,000',
                         f=[lambda X: f'=1-{X.s("lo", 0)}', lambda X: f'=1-{X.s("lo", 1)}'])),
           ('h', 'Hledané podíly'),
           ('step', dict(id='ans', label='a) Čtvrťáci nad hranicí; b) deváťáci pod hranicí', fmt='0,000',
                         f=[lambda X: f'={X.s("hi", 0)}', lambda X: f'={X.s("lo", 1)}']))],
    checks=[('NORM.DIST(průměr druhé skupiny; μ; σ; PRAVDA)',
             [lambda X: '=NORM.DIST($E$4;$D$4;$D$5;PRAVDA)', lambda X: '=NORM.DIST($D$4;$E$4;$E$5;PRAVDA)'], ['lo', 'lo'], '0,000')],
    interp=('a) Průměr deváťáků 30 leží u čtvrťáků (30 − 25) / 5 = 1 směrodatnou odchylku nad průměrem; nad *z* = 1 '
            'leží 0,159, tedy 15,9 % čtvrťáků. b) Průměr čtvrťáků 25 leží u deváťáků (25 − 30) / 10 = −0,5 směrodatné '
            'odchylky od průměru; pod *z* = −0,5 leží 0,309, tedy 30,9 % deváťáků. c) Rozdíl průměrů je v obou '
            'otázkách 5 bodů, ale dělíme jej jinou směrodatnou odchylkou: u čtvrťáků je to celá směrodatná odchylka, '
            'u deváťáků jen polovina. Podíly by se rovnaly, kdyby obě skupiny měly stejnou směrodatnou odchylku: '
            'vzdálenosti v *z*-skórech by pak byly stejné, jen s opačným znaménkem, a díky souměrnosti normálního '
            'rozdělení by byl stejný i podíl v chvostu.'),
))

# --- U5: diagnostic cutoff
SHEETS.append(dict(
    name='U5_diagnostika', title='Úkol 5: Diagnostická hranice dolních 10 %',
    sub='Model výsledků diagnostického testu *N*(150, 30), body.',
    inputs=dict(head=['Vstup', 'Hodnota'], rows=[['Průměr μ', 150], ['Směrodatná odchylka σ', 30], ['Podíl vlevo *p*', 0.1]],
                fmts={6: '0,00'}),
    text=['Diagnostický test ukazuje na obtíže jen tehdy, když dítě skóruje mezi 10 % nejnižších výsledků (10. percentil). '
          'Výsledky mají průměr 150 a směrodatnou odchylku 30 bodů; předpokládejte normální rozdělení.',
          'Úkol 5. a) Najděte diagnostickou hranici. Leží nad průměrem, nebo pod ním? b) Ověřte opačným převodem, že '
          'vlevo od hranice leží 10 % výsledků. c) Na čem závisí, zda je taková hranice v praxi vhodná?'],
    postup=POSTUP_DIST,
    source='Zdroj: Howell (2013), s. 80, úloha 3.8. Česká adaptace s doplněným ověřením.',
    eqs=[dict(EQ_ZP, legend='*p* = podíl vlevo od hledané hranice, zde 0,10; *z*_{*p*} je záporné, protože *p* < 0,5.'),
         dict(EQ_X, legend='Zpětný převod: *x* = hranice v bodech; μ a σ = průměr a směrodatná odchylka modelu.'),
         dict(EQ_Z, legend='Opačný převod slouží ke kontrole: vlevo od nalezeného *z* musí ležet podíl *p*.')],
    k=1, heads=['Výsledek'],
    items=[('h', 'a) Hranice dolních 10 %'),
           ('step', dict(id='zp', label='*z*_{0,1} = NORM.S.INV(*p*)', fmt='0,000', f=[lambda X: '=NORM.S.INV($D$6)'])),
           ('step', dict(id='x', label='Hranice = μ + σ × *z*_{0,1}', fmt='0,00', f=[lambda X: f'=$D$4+$D$5*{X.s("zp")}'])),
           ('h', 'b) Ověření opačným převodem'),
           ('step', dict(id='z', label='*z*-skór hranice = (hranice − μ) / σ', fmt='0,000', f=[lambda X: f'=({X.s("x")}-$D$4)/$D$5'])),
           ('step', dict(id='p', label='Podíl vlevo od hranice = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000', f=[lambda X: f'=NORM.S.DIST({X.s("z")};PRAVDA)']))],
    checks=[('NORM.INV(*p*; μ; σ) = hranice', [lambda X: '=NORM.INV($D$6;$D$4;$D$5)'], ['x'], '0,00'),
            ('zadaný podíl *p* = podíl vlevo od hranice', [lambda X: '=$D$6'], ['p'], '0,000')],
    interp=('a) Vlevo má ležet méně než polovina plochy, proto musí hranice ležet pod průměrem a její *z*-skór je záporný: '
            'NORM.S.INV(0,1) ≈ −1,282. Hranice je 150 + 30 × (−1,282) ≈ 111,55 bodu. b) Opačný převod vrací *z* = '
            '(111,55 − 150) / 30 ≈ −1,282 a vlevo od něj leží 0,100, tedy 10 %. c) Hranice platí jen pro zadaný model. '
            'Je-li skutečné rozdělení výsledků zešikmené, určíme ji jako empirický 10. percentil vhodného normativního '
            'souboru; o vhodnosti hranice rozhoduje také účel testu a kvalita norem.'),
))

# --- U6: one result, two reference groups
SHEETS.append(dict(
    name='U6_referencni', title='Úkol 6: Stejný výsledek, dvě referenční skupiny',
    sub='Historické údaje zkoušky GRE z října 1981 podle Howella (body); nepopisují současné výsledky.',
    inputs=dict(head=['Vstup', 'Všichni', 'Absolventi'], rows=[['Průměr μ', 489, 507], ['Směrodatná odchylka σ', 126, 118],
                                                              ['Posuzovaný výsledek', 600, 600], ['Podíl vlevo pro 75. percentil', 0.75, 0.75]],
                fmts={7: '0,00'}),
    text=['V říjnu 1981 měli všichni účastníci zkoušky GRE (Graduate Record Exam) průměr 489 a směrodatnou odchylku '
          '126 bodů. Studenti posledního ročníku vysoké školy a absolventi, kteří už nestudovali, měli průměr 507 '
          'a směrodatnou odchylku 118 bodů. Předpokládejte normální rozdělení.',
          'Úkol 6. a) Jaké je modelové percentilové pořadí výsledku 600 bodů v každé skupině? b) Jaký výsledek je v každé '
          'skupině 75. percentilem? c) Co to vypovídá o významu referenční skupiny?'],
    postup=('Postup: sloupec H patří všem účastníkům, sloupec I absolventům. Počítejte po krocích ve žluté oblasti; každý '
            'žlutý řádek je jeden mezivýsledek. Plochu vlevo od *z* vrací NORM.S.DIST s argumentem PRAVDA, *z* pro zadaný '
            'podíl vlevo NORM.S.INV; funkce NORM.DIST a NORM.INV použijte až nakonec jako kontrolu.'),
    source='Zdroj: Howell (2013), s. 80, úlohy 3.13–3.16. Česká adaptace; historické údaje.',
    eqs=[dict(EQ_Z, legend='*z* = poloha výsledku *x* v referenční skupině; každá skupina má vlastní μ a σ.'),
         dict(lines=[N('percentilové pořadí'), N('     = 100 · NORM.S.DIST(') + R('z') + N('; PRAVDA)')], rows=3,
              alt='percentilové pořadí = 100 · NORM.S.DIST(z; PRAVDA)',
              legend='Modelové percentilové pořadí: procento výsledků nejvýše rovných posuzované hodnotě.'),
         dict(lines=[N('75. percentil = ') + MU + M(' + ') + SIG + SUB(R('z'), M('0,75'))], rows=2,
              alt='75. percentil = μ + σ z_0,75',
              legend='*z*_{0,75} ≈ 0,674 = NORM.S.INV(0,75) je v obou skupinách stejné; liší se jen μ a σ.')],
    k=2, heads=['Všichni', 'Absolventi'],
    items=[('h', 'a) Percentilové pořadí 600 bodů'),
           ('step', dict(id='z', label='*z*-skór = (600 − μ) / σ', fmt='0,000',
                         f=[lambda X: '=($D$6-$D$4)/$D$5', lambda X: '=($E$6-$E$4)/$E$5'])),
           ('step', dict(id='p', label='Podíl nejvýše 600 = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000',
                         f=[lambda X: f'=NORM.S.DIST({X.s("z", 0)};PRAVDA)', lambda X: f'=NORM.S.DIST({X.s("z", 1)};PRAVDA)'])),
           ('step', dict(id='pr', label='Percentilové pořadí = 100 × podíl', fmt='0,0',
                         f=[lambda X: f'=100*{X.s("p", 0)}', lambda X: f'=100*{X.s("p", 1)}'])),
           ('h', 'b) 75. percentil'),
           ('step', dict(id='z75', label='*z*_{0,75} = NORM.S.INV(0,75)', fmt='0,000',
                         f=[lambda X: '=NORM.S.INV($D$7)', lambda X: '=NORM.S.INV($E$7)'])),
           ('step', dict(id='x75', label='75. percentil = μ + σ × *z*_{0,75}', fmt='0,00',
                         f=[lambda X: f'=$D$4+$D$5*{X.s("z75", 0)}', lambda X: f'=$E$4+$E$5*{X.s("z75", 1)}']))],
    checks=[('NORM.DIST(600; μ; σ; PRAVDA)', [lambda X: '=NORM.DIST($D$6;$D$4;$D$5;PRAVDA)', lambda X: '=NORM.DIST($E$6;$E$4;$E$5;PRAVDA)'], ['p', 'p'], '0,000'),
            ('NORM.INV(0,75; μ; σ)', [lambda X: '=NORM.INV($D$7;$D$4;$D$5)', lambda X: '=NORM.INV($E$7;$E$4;$E$5)'], ['x75', 'x75'], '0,00')],
    interp=('a) Mezi všemi účastníky leží 600 bodů (600 − 489) / 126 ≈ 0,881 směrodatné odchylky nad průměrem; vlevo od '
            'toho leží 81,1 % modelových výsledků, percentilové pořadí je tedy přibližně 81. Mezi absolventy je *z* = '
            '(600 − 507) / 118 ≈ 0,788 a percentilové pořadí přibližně 78,5. b) *z*_{0,75} ≈ 0,674 je v obou skupinách '
            'stejné, liší se jen převod: 489 + 126 × 0,674 ≈ 573,99 a 507 + 118 × 0,674 ≈ 586,59 bodu. c) Týž výsledek '
            '600 bodů má v náročnější referenční skupině nižší percentilové pořadí. Percentilové pořadí i standardní skóry '
            'proto uvádíme spolu s referenční skupinou, ke které se vztahují.'),
))

# --- U7: T-scores, other scales, stens and stanines
T_HEADS = ['T = 35', 'T = 50', 'T = 58', 'T = 65', 'Hranice z a)']
T_IN = ['$D$4', '$D$5', '$D$6', '$D$7']


def per_t(fn, last=None):
    """One formula per column: T-scores in D4:D7, the boundary from step 'T' in the last column."""
    return [(lambda X, a=a: fn(X, a)) for a in T_IN] + [last if last else (lambda X: fn(X, X.s('T', 4)))]


def per_col(fn):
    return [(lambda X, j=j: fn(X, j)) for j in range(5)]


STEN_UP = [-2 + 0.5 * k for k in range(9)]        # upper limits of stens 1-9 (sten 10 above 2)
STANINE_UP = [-1.75 + 0.5 * k for k in range(8)]  # upper limits of stanines 1-8 (stanine 9 above 1.75)
SHEETS.append(dict(
    name='U7_T_skory', title='Úkol 7: T-skóry, další škály, steny a staniny',
    sub='T-skóry dotazníku problémového chování: model *N*(50, 10). Pásma podle kapitoly 4 (horní mez do pásma patří).',
    inputs=dict(head=['Vstup', 'Hodnota'], rows=[['T-skór 1', 35], ['T-skór 2', 50], ['T-skór 3', 58], ['T-skór 4', 65],
                                               ['Podíl vlevo pro horní 2 %', 0.98]], fmts={8: '0,00'}),
    text=['Dotazník problémového chování vyjadřuje výsledky T-skóry; předpokládejte, že v populaci mají normální '
          'rozdělení s průměrem 50 a směrodatnou odchylkou 10.',
          'Úkol 7. a) Jaký T-skór je hranicí horních 2 % populace? b) Převeďte T-skóry 35, 50, 58 a 65 i hranici z a) na '
          '*z*-skór, IQ-skór (průměr 100, směrodatná odchylka 15) a standardní subtestový skór (průměr 10, směrodatná '
          'odchylka 3). c) Určete jejich steny a staniny. d) Určete jejich modelová percentilová pořadí. Které výsledky '
          'předpokládají normální model?'],
    postup=('Postup: sloupce H až L patří T-skórům 35, 50, 58, 65 a hranici z a); kroky 1–2 se týkají jen hranice. '
            'Pomocnou hodnotu pásma zaokrouhlete na celé číslo tak, že přesnou polovinu zaokrouhlíte dolů: '
            'ZAOKR.NAHORU (CEILING)(pomocná hodnota − 0,5; 1). Výsledek omezte na rozsah škály funkcemi MIN a MAX. '
            'Kontroly funkcemi NORM.INV a COUNTIFS použijte až nakonec.'),
    source='Zdroj: Howell (2013), s. 80, úloha 3.18 (hranice horních 2 %); převody doplněny pro tuto výuku.',
    eqs=[dict(lines=[R('z') + M(' = ') + F(N('T‑skór − 50'), M('10'))], rows=3, alt='z = (T-skór − 50) / 10',
              legend='T-skóry mají průměr 50 a směrodatnou odchylku 10; *z* je odpovídající *z*-skór.'),
         dict(lines=[N('nový skór = nový průměr'), N('               + nová směrodatná odchylka · ') + R('z')], rows=3,
              alt='nový skór = nový průměr + nová směrodatná odchylka · z',
              legend='IQ-skór: 100 + 15*z*; standardní subtestový skór: 10 + 3*z*; T-skór: 50 + 10*z*.'),
         dict(lines=[N('pomocná hodnota stenu = 5,5 + 2') + R('z'), N('pomocná hodnota staninu = 5 + 2') + R('z')], rows=3,
              alt='pomocná hodnota stenu = 5,5 + 2z; staninu = 5 + 2z',
              legend='Pomocnou hodnotu zaokrouhlíme na celé číslo (přesnou polovinu dolů); sten omezíme na 1 až 10, '
                     'stanin na 1 až 9.'),
         dict(lines=[N('percentilové pořadí'), N('     = 100 · NORM.S.DIST(') + R('z') + N('; PRAVDA)')], rows=3,
              alt='percentilové pořadí = 100 · NORM.S.DIST(z; PRAVDA)',
              legend='Jen tento převod a hranice v a) předpokládají normální model; lineární převody a pásma podle mezí '
                     '*z* jej nepotřebují.')],
    k=5, heads=T_HEADS, formula_head='Vzorec pro první vyplněný sloupec',
    helper=dict(heads=['Horní mez stenu', 'Horní mez staninu'], fmts=['0,00', '0,00'],
                values=[STEN_UP, STANINE_UP]),
    items=[('h', 'a) Hranice horních 2 %'),
           ('step', dict(id='zT', label='*z*_{0,98} = NORM.S.INV(0,98)', fmt='0,000', f=[None] * 4 + [lambda X: '=NORM.S.INV($D$8)'])),
           ('step', dict(id='T', label='T-skór hranice = 50 + 10 × *z*_{0,98}', fmt='0,00', f=[None] * 4 + [lambda X: f'=50+10*{X.s("zT", 4)}'])),
           ('h', 'b) Lineární převody'),
           ('step', dict(id='z', label='*z*-skór = (T-skór − 50) / 10', fmt='0,000', f=per_t(lambda X, a: f'=({a}-50)/10'))),
           ('step', dict(id='iq', label='IQ-skór = 100 + 15 × *z*', fmt='0,0', f=per_col(lambda X, j: f'=100+15*{X.s("z", j)}'))),
           ('step', dict(id='sub', label='Subtestový skór = 10 + 3 × *z*', fmt='0,0', f=per_col(lambda X, j: f'=10+3*{X.s("z", j)}'))),
           ('h', 'c) Steny a staniny'),
           ('step', dict(id='hs', label='Pomocná hodnota stenu = 5,5 + 2 × *z*', fmt='0,000', f=per_col(lambda X, j: f'=5,5+2*{X.s("z", j)}'))),
           ('step', dict(id='rs', label='Zaokrouhlená hodnota = ZAOKR.NAHORU(pomocná hodnota − 0,5; 1)', fmt='0',
                         f=per_col(lambda X, j: f'=ZAOKR.NAHORU({X.s("hs", j)}-0,5;1)'))),
           ('step', dict(id='sten', label='Sten = MIN(10; MAX(1; zaokrouhlená hodnota))', fmt='0',
                         f=per_col(lambda X, j: f'=MIN(10;MAX(1;{X.s("rs", j)}))'))),
           ('step', dict(id='hn', label='Pomocná hodnota staninu = 5 + 2 × *z*', fmt='0,000', f=per_col(lambda X, j: f'=5+2*{X.s("z", j)}'))),
           ('step', dict(id='rn', label='Zaokrouhlená hodnota = ZAOKR.NAHORU(pomocná hodnota − 0,5; 1)', fmt='0',
                         f=per_col(lambda X, j: f'=ZAOKR.NAHORU({X.s("hn", j)}-0,5;1)'))),
           ('step', dict(id='stanin', label='Stanin = MIN(9; MAX(1; zaokrouhlená hodnota))', fmt='0',
                         f=per_col(lambda X, j: f'=MIN(9;MAX(1;{X.s("rn", j)}))'))),
           ('h', 'd) Modelové percentilové pořadí'),
           ('step', dict(id='p', label='Podíl nejvýše = NORM.S.DIST(*z*; PRAVDA)', fmt='0,000', f=per_col(lambda X, j: f'=NORM.S.DIST({X.s("z", j)};PRAVDA)'))),
           ('step', dict(id='pr', label='Percentilové pořadí = 100 × podíl', fmt='0,0', f=per_col(lambda X, j: f'=100*{X.s("p", j)}')))],
    checks=[('NORM.INV(0,98; 50; 10) = hranice', [None] * 4 + [lambda X: '=NORM.INV($D$8;50;10)'], [None] * 4 + ['T'], '0,00'),
            ('sten = 1 + COUNTIFS(horní meze stenů; "<"&*z*)',
             per_col(lambda X, j: f'=1+COUNTIFS({X.hr(0, 9)};"<"&{X.s("z", j)})'), ['sten'] * 5, '0'),
            ('stanin = 1 + COUNTIFS(horní meze staninů; "<"&*z*)',
             per_col(lambda X, j: f'=1+COUNTIFS({X.hr(1, 8)};"<"&{X.s("z", j)})'), ['stanin'] * 5, '0')],
    interp=('a) Hranice horních 2 % je 98. percentil: NORM.S.INV(0,98) ≈ 2,054, a tedy T = 50 + 10 × 2,054 ≈ 70,54. '
            'b) *z* = (T − 50) / 10 vychází −1,5; 0; 0,8; 1,5 a 2,054. IQ-skóry 100 + 15*z* jsou 77,5; 100; 112; 122,5 '
            'a 130,8, subtestové skóry 10 + 3*z* jsou 5,5; 10; 12,4; 14,5 a 16,2. c) Steny jsou 2, 5, 7, 8 a 10, staniny 2, 5, 7, '
            '8 a 9. Přesné *z* = 0 má pomocnou hodnotu stenu 5,5; polovinu zaokrouhlujeme dolů, proto sten 5. Kontrola '
            'COUNTIFS počítá horní meze pásem menší než *z*, tedy pásma, která výsledek přesáhl. d) Modelová percentilová '
            'pořadí jsou 6,7; 50; 78,8; 93,3 a 98. Lineární převody v b) a zařazení do pásem podle mezí *z* v c) normální '
            'model nepředpokládají; percentilová pořadí v d) a hranice horních 2 % v a) ano.'),
))

# --- U8: normal Q-Q plot
SHEETS.append(dict(
    name='U8_QQ', title='Úkol 8: Normální Q–Q graf',
    sub='Stejných 16 hodnot jako na listu U1_z_skor, seřazené vzestupně; sloupec C je pořadí *i*.',
    inputs=dict(head=['Pořadí *i*', 'Hodnota *x*'], rows=[[i + 1, v] for i, v in enumerate(VALUES16)], label_col=False),
    text=['Oblast D4:D19 obsahuje šestnáct hodnot z listu U1_z_skor seřazených vzestupně; sloupec C udává jejich pořadí *i*.',
          'Úkol 8. a) Spočítejte průměr *m* a směrodatnou odchylku *s*. b) Ve žluté tabulce K4:O19 spočítejte pro každé '
          'pořadí podíl *p* = (*i* − 0,5) / *n*, teoretický kvantil *z* = NORM.S.INV(*p*) a referenční hodnotu *m* + *s z*. '
          'c) Vytvořte bodový graf (XY): vodorovně teoretické kvantily, svisle seřazené hodnoty; jako druhou řadu '
          'přidejte referenční hodnoty zobrazené jako čára bez značek. Leží body přibližně na přímce?'],
    postup=('Postup: nejprve kroky 1–2, potom ve žluté tabulce odchylky a jejich čtverce, kroky 3–4 a nakonec sloupce '
            '*p*, *z* a referenční hodnota; kroky 5–9 je shrnují pro první a poslední pořadí. Graf vytvořte pod svou '
            'tabulkou (od buňky K22). Funkci SMODCH.VÝBĚR.S použijte až nakonec jako kontrolu.'),
    source='Zdroj: data z úlohy 3.1, postup podle úloh 3.20–3.21; Howell (2013), s. 79 a 81. Česká adaptace.',
    eqs=[dict(lines=[R('p') + M(' = ') + F(R('i') + M(' − 0,5'), R('n'))], rows=3, alt='p = (i − 0,5) / n',
              legend='*i* = pořadí v seřazené řadě (1 až *n*); *p* = podíl uprostřed *i*-tého dílku, nikdy 0 ani 1.'),
         dict(lines=[N('teoretický kvantil ') + R('z') + N(' = NORM.S.INV(') + R('p') + N(')')], rows=2,
              alt='teoretický kvantil z = NORM.S.INV(p)',
              legend='Vodorovná souřadnice bodu; svislá souřadnice je *i*-tá seřazená hodnota.'),
         dict(lines=[N('referenční hodnota = ') + R('m') + M(' + ') + R('s') + R('z')], rows=2, alt='referenční hodnota = m + s z',
              legend='*m* a *s* = průměr a výběrová směrodatná odchylka dat; přímka ukazuje hodnotu, kterou by pro dané '
                     'pořadí předpověděl normální model.')],
    k=1, heads=['Výsledek'],
    work_table=['*x* − *m*', '(*x* − *m*)²', '*p*', '*z*', 'Referenční hodnota'],
    helper=dict(heads=['*x* − *m*', '(*x* − *m*)²', '*p*', '*z*', 'Referenční hodnota'], fmts=['0,000', '0,000', '0,000', '0,000', '0,000'],
                f=[lambda X, r: f'=D{r}-{X.s("m")}', lambda X, r: f'={X.h(0, r)}^2', lambda X, r: f'=(C{r}-0,5)/{X.s("n")}',
                   lambda X, r: f'=NORM.S.INV({X.h(2, r)})', lambda X, r: f'={X.s("m")}+{X.s("s")}*{X.h(3, r)}']),
    items=[('h', 'a) Průměr a směrodatná odchylka'),
           ('step', dict(id='n', label='Počet hodnot *n*', fmt='0', f=[lambda X: '=POČET($D$4:$D$19)'])),
           ('step', dict(id='m', label='Průměr *m* = součet / *n*', fmt='0,000', f=[lambda X: f'=SUMA($D$4:$D$19)/{X.s("n")}'])),
           ('step', dict(id='ss', label='Součet čtverců odchylek (sloupec „(*x* − *m*)²“ tabulky)', fmt='0,000', f=[lambda X: f'=SUMA({X.hr(1)})'])),
           ('step', dict(id='s', label='Směrodatná odchylka *s* = odmocnina z (součtu čtverců / (*n* − 1))', fmt='0,000',
                         f=[lambda X: f'=ODMOCNINA({X.s("ss")}/({X.s("n")}-1))'])),
           ('h', 'b) Souřadnice prvního a posledního bodu (tabulka pro všechna pořadí)'),
           ('step', dict(id='p1', label='Podíl *p* pro první pořadí = (1 − 0,5) / *n*', fmt='0,000', f=[lambda X: f'=(1-0,5)/{X.s("n")}'])),
           ('step', dict(id='z1', label='Teoretický kvantil pro první pořadí = NORM.S.INV(*p*)', fmt='0,000', f=[lambda X: f'=NORM.S.INV({X.s("p1")})'])),
           ('step', dict(id='zn', label='Teoretický kvantil pro poslední pořadí = NORM.S.INV((*n* − 0,5) / *n*)', fmt='0,000',
                         f=[lambda X: f'=NORM.S.INV(({X.s("n")}-0,5)/{X.s("n")})'])),
           ('step', dict(id='r1', label='Referenční hodnota pro první pořadí = *m* + *s* × kvantil', fmt='0,000', f=[lambda X: f'={X.s("m")}+{X.s("s")}*{X.s("z1")}'])),
           ('step', dict(id='rn', label='Referenční hodnota pro poslední pořadí = *m* + *s* × kvantil', fmt='0,000', f=[lambda X: f'={X.s("m")}+{X.s("s")}*{X.s("zn")}']))],
    checks=[('SMODCH.VÝBĚR.S (STDEV.S)(hodnoty) = *s*', [lambda X: '=SMODCH.VÝBĚR.S($D$4:$D$19)'], ['s'], '0,000'),
            ('souměrnost: −(kvantil pro poslední pořadí)', [lambda X: f'=-{X.s("zn")}'], ['z1'], '0,000'),
            ('poslední řádek tabulky: referenční hodnota', [lambda X: f'={X.h(4, 19)}'], ['rn'], '0,000')],
    chart=dict(title='Normální Q–Q graf', xtitle='Teoretický kvantil normovaného normálního rozdělení (z)', ytitle='Seřazená hodnota',
               alt='Bodový graf šestnácti seřazených hodnot proti teoretickým kvantilům od −1,86 do 1,86 s referenční přímkou '
                   'm + s z; body tvoří vodorovné schody shodných hodnot a sledují přímku bez systematického oblouku.'),
    interp=('a) *m* = 4 a *s* ≈ 1,633, stejně jako na listu U1_z_skor. b) Každé pořadí *i* dostane podíl uprostřed svého '
            'dílku, *p* = (*i* − 0,5) / 16: od 0,031 pro nejmenší hodnotu po 0,969 pro největší. Podíly 0 a 1 tak nevzniknou '
            'a NORM.S.INV vrátí konečné kvantily od −1,863 do 1,863. Referenční hodnota *m* + *s z* převádí kvantil do '
            'jednotek dat: pro první pořadí 4 + 1,633 × (−1,863) ≈ 0,958, pro poslední ≈ 7,042. c) Body sledují přímku '
            'bez systematického oblouku; shodné hodnoty tvoří vodorovné schody, protože data obsahují jen celá čísla. '
            'U šestnácti hodnot je to slučitelné s normálním modelem, o chvostech populace ale tak malý soubor mnoho neřekne.'),
))


# ---------------------------------------------------------------------------------------------------------------
class Layout:
    """Rows of the step-by-step solution (the work area uses the same rows) and the columns of the sheet."""

    def __init__(self, spec):
        k = spec['k']
        self.k = k
        self.wval = [H0 + j for j in range(k)]
        self.sval = [R0 + j for j in range(k)]
        self.fcol, self.ccol = R0 + k, R0 + k + 1
        self.hcol = R0 + k + 3
        self.rows, self.place = {}, []
        r, n = 4, 0
        for kind, it in spec['items']:
            if kind == 'h':
                self.place.append((kind, it, r)); r += 1
            else:
                n += 1
                self.rows[it['id']] = r; self.place.append((kind, dict(it, num=n), r)); r += 1
        self.end = r


class Ctx:
    def __init__(self, lay):
        self.L = lay

    def s(self, sid, j=0):
        return f'${col_letter(self.L.sval[j])}${self.L.rows[sid]}'

    def h(self, j, r):
        return f'{col_letter(self.L.hcol + j)}{r}'

    def hr(self, j, n=16):
        c = col_letter(self.L.hcol + j)
        return f'${c}$4:${c}${3 + n}'


def plain_formula(f):
    return f.replace('$', '').replace('=', '= ', 1) if f.startswith('=') else f


def fill(r, color):
    r.Interior.Color = bgr(color)


def parse_rich(markup):
    """'*z*_{0,75}' -> ('z0,75', spans); * toggles italic, _{...} subscript, ^{...} superscript."""
    out, runs, italic, sub, sup, i = [], [], False, 0, 0, 0
    stack = []
    while i < len(markup):
        if markup.startswith('_{', i):
            stack.append('sub'); i += 2; continue
        if markup.startswith('^{', i):
            stack.append('sup'); i += 2; continue
        ch = markup[i]
        if ch == '}' and stack:
            stack.pop()
        elif ch == '*':
            italic = not italic
        else:
            out.append(ch); runs.append((italic, 'sub' in stack, 'sup' in stack))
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


def textcell(sh, addr, text, bold=False, color=None, italic=False, size=None, wrap=True, raw=False):
    c = sh.Range(addr)
    c.WrapText = wrap; c.VerticalAlignment = -4160
    if bold: c.Font.Bold = True
    if italic: c.Font.Italic = True
    if color: c.Font.Color = bgr(color)
    if size: c.Font.Size = size
    if raw:  # formula text: '*' is multiplication, not markup
        c.Value = "'" + text
    else:
        put_text(c, text)


def block(sh, r, text, color=None, italic=False, per_line=56):
    n = math.ceil(len(parse_rich(text)[0]) / per_line) + 1
    sh.Range(f'A{r}:A{r + n - 1}').Merge()
    textcell(sh, f'A{r}', text, color=color, italic=italic)
    return r + n + 1


def row_height(texts, widths):
    lines = max(math.ceil(len(parse_rich(t)[0]) / (w * 1.15)) for t, w in zip(texts, widths))
    return max(18, 15 * lines + 4)


# ---------------------------------------------------------------------------------------------------------------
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
        eq_layout = {}
        for sh, spec in zip(sheets, SHEETS):
            eq_layout[spec['name']] = build_task(sh, spec)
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


def build_prehled(sh):
    sh.Activate(); sh.Application.ActiveWindow.DisplayGridlines = False
    for c, w in zip('ABC', (22, 44, 70)):
        sh.Columns(c).ColumnWidth = w
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Normální rozdělení a standardní skóry (kapitola 4)',
             bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_z_skor', 'D4:D19: šestnáct hodnot (C4:C19 pořadové číslo)', 'Úkol 1: průměr, směrodatná odchylka a *z*-skóry po krocích; *z*-skóry hodnot 2,5; 6,2 a 9'),
        ('U2_podily', 'D4:D9: model počtu zákazníků *N*(975, 15) a hranice', 'Úkol 2: podíl počtů nejvýše 975 a nejvýše 990, podíl mezi 960 a 990'),
        ('U3_hranice', 'D4:D8: týž model a zadané podíly', 'Úkol 3: meze prostředních 50 %, 75. percentil a meze prostředních 95 %'),
        ('U4_dve_skupiny', 'D4:E5: modely čtenářských skórů 4. a 9. třídy', 'Úkol 4: podíl čtvrťáků nad průměrem deváťáků a deváťáků pod průměrem čtvrťáků; proč se liší'),
        ('U5_diagnostika', 'D4:D6: model testu *N*(150, 30) a podíl 0,10', 'Úkol 5: diagnostická hranice dolních 10 % a její ověření opačným převodem'),
        ('U6_referencni', 'D4:E7: dvě referenční skupiny (historické údaje GRE, 1981), výsledek 600 a podíl 0,75', 'Úkol 6: percentilové pořadí 600 bodů a 75. percentil v obou skupinách'),
        ('U7_T_skory', 'D4:D8: čtyři T-skóry a podíl 0,98', 'Úkol 7: hranice horních 2 %; převody na *z*-skór, IQ-skór, subtestový skór, sten, stanin a percentilové pořadí'),
        ('U8_QQ', 'C4:D19: pořadí a stejných 16 hodnot jako na U1_z_skor', 'Úkol 8: souřadnice normálního Q–Q grafu, referenční přímka a graf'),
    ]
    for i, row in enumerate(rows):
        r = 5 + i
        for c, t in zip('ABC', row):
            sh.Range(f'{c}{r}').WrapText = True; sh.Range(f'{c}{r}').VerticalAlignment = -4160
            put_text(sh.Range(f'{c}{r}'), t)
        sh.Rows(r).RowHeight = row_height(row, (22, 44, 70))
    r0 = 5 + len(rows) + 1
    textcell(sh, f'A{r0}', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', 'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice a s vysvětlením symbolů. Řešení po krocích ukazuje, jak do nich dosadit.', None),
        ('Žluté buňky (sloupce H až L)', 'Pracovní oblast pro vlastní výpočty, vyplňte ji dříve, než se podíváte na řešení. Výpočet je rozdělen na malé kroky: každý žlutý řádek je jeden mezivýsledek se stejným číslem, popiskem a řádkem jako v řešení po krocích, takže chybu snadno najdete. U dvou skupin či více skórů má každý sloupec vlastní záhlaví.', YELLOW),
        ('Žluté tabulky (sloupce K až O)', 'Pracovní tabulky pro výpočty po jednotlivých hodnotách (U1_z_skor, U8_QQ). Mají stejný tvar jako hotové pomocné tabulky v řešení.', YELLOW),
        ('Modrý blok „Řešení po krocích“', 'Standardizace, zpětné převody a převody škál rozepsané základními operacemi (odčítání, dělení, násobení, sčítání, SUMA, POČET, ODMOCNINA). Plochu pod křivkou ani kvantil normálního modelu základními operacemi spočítat nelze: podíl vlevo od *z* vrací NORM.S.DIST, *z* pro zadaný podíl vlevo NORM.S.INV. Pásma stenů a staninů zaokrouhluje ZAOKR.NAHORU (CEILING) a omezují MIN a MAX. Sloupec „Vzorec“ ukazuje použitý vzorec bez znaků $.', SOL),
        ('Světle modré pomocné tabulky', 'Hotové pomocné tabulky stojí v bloku řešení vpravo, za sloupcem „Shoda s kroky“.', HELP),
        ('Zelené řádky', 'Kontrola přímou funkcí Excelu (liší-li se anglický název, je uveden v závorce), například NORM.DIST nebo NORM.INV s původním průměrem a směrodatnou odchylkou, STANDARDIZE či COUNTIFS. Sloupec „Shoda s kroky“ ukazuje, zda funkce vrací totéž co výpočet po krocích.', CHECK),
        ('Normální model', 'Listy U2_podily až U7_T_skory pracují se zadaným normálním modelem; výsledky platí pro tento model, nikoli automaticky pro skutečná data. Zápis *N*(μ, σ) uvádí jako druhý údaj směrodatnou odchylku.', None),
        ('Konvence', 'České názvy funkcí, desetinná čárka, středník mezi argumenty. Výběrová směrodatná odchylka s dělením *n* − 1. Mezivýpočty nezaokrouhlujte; podíly uvádějte na tři desetinná místa nebo procenta na jedno, body na dvě desetinná místa. Značení učebnice: *m* a *s* = průměr a směrodatná odchylka dat, μ a σ = průměr a směrodatná odchylka modelu, *z*_{*p*} = kvantil normovaného normálního rozdělení s podílem *p* vlevo. Funkce jsou dostupné v Excelu 2016 a novějším.', None),
    ]
    for i, (a, b, color) in enumerate(legend):
        r = r0 + 1 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
        if color: fill(sh.Range(f'A{r}'), color)
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    r1 = r0 + 1 + len(legend) + 1
    textcell(sh, f'A{r1}', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        'Úlohy jsou českou adaptací úloh z učebnice: Howell, D. C. (2013). Statistical methods for psychology (8. vyd.). Wadsworth, Cengage Learning.',
        'U1_z_skor a U8_QQ: úloha 3.1 (s. 79), hodnoty bez udaného kontextu; U1_z_skor dále úloha 3.2. U2_podily a U3_hranice: úlohy 3.3–3.4 (s. 79), v U2_podily se změněným pořadím otázek. U4_dve_skupiny: úlohy 3.6–3.7 (s. 79–80). U5_diagnostika: úloha 3.8 (s. 80). U6_referencni: úlohy 3.13–3.16 (s. 80). U7_T_skory: úloha 3.18 (s. 80), převody doplněny. U8_QQ vychází z postupu úloh 3.20–3.21 (s. 81), s daty úlohy 3.1.',
        'Údaje U6_referencni jsou historické průměry a směrodatné odchylky zkoušky GRE z října 1981, jak je uvádí Howell; nepopisují současné výsledky. Ostatní modely jsou učebnicová zadání, ne normy skutečných testů.',
        'Howell u úlohy 3.1 hodnoty označuje za populaci se směrodatnou odchylkou 1,63; ta odpovídá dělení *n* − 1. Na listech U1_z_skor a U8_QQ je proto počítáme jako soubor s výběrovou směrodatnou odchylkou *s*.',
        'Data k výkladu kapitoly 4 jsou ve studentském sešitu kapitoly (data/kapitola_04.xlsx); tento sešit k prezentaci jej nenahrazuje.',
    ]
    for i, t in enumerate(origin):
        r = r1 + 1 + i
        sh.Range(f'A{r}:C{r}').Merge(); textcell(sh, f'A{r}', t)
        sh.Rows(r).RowHeight = row_height((t,), (136,))


def build_task(sh, spec):
    lay = Layout(spec)
    X = Ctx(lay)
    sh.Activate()
    k = lay.k
    widths = {1: 54, 2: 2, 3: 26 if spec['inputs'].get('label_col', True) else 12, 4: 12, 5: 12, 6: 2, G: 60, Q: 60,
              lay.fcol: 50, lay.ccol: 13, lay.ccol + 1: 2}
    for c in range(H0, Q):
        widths[c] = 2
    for c in lay.wval:
        widths[c] = 13
    if spec.get('work_table'):
        for j in range(len(spec['work_table'])):
            widths[K0 + j] = 13
    for c in lay.sval:
        widths[c] = 13
    if spec.get('helper'):
        for j in range(len(spec['helper']['heads'])):
            widths[lay.hcol + j] = 14
    for c, w in widths.items():
        sh.Columns(col_letter(c)).ColumnWidth = w
    sh.Rows('4:140').RowHeight = 18
    textcell(sh, 'A1', spec['title'], bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', spec['sub'], color=GREY, wrap=False)
    head(sh, 'A3', 'Zadání')
    # inputs
    inp = spec['inputs']
    for j, h in enumerate(inp['head']):
        head(sh, f'{"CDE"[j]}3', h)
    for i, row in enumerate(inp['rows']):
        r = 4 + i
        for j, v in enumerate(row):
            c = sh.Range(f'{"CDE"[j]}{r}')
            if isinstance(v, str):
                c.WrapText = True; put_text(c, v)
            else:
                c.Value = v
                c.NumberFormat = inp.get('fmts', {}).get(r, '0')
    # headers of work area and solution
    head(sh, f'{col_letter(G)}3', 'Pracovní oblast')
    for j, h in enumerate(spec['heads']):
        head(sh, f'{col_letter(lay.wval[j])}3', h)
        head(sh, f'{col_letter(lay.sval[j])}3', h, BLUE)
    head(sh, f'{col_letter(Q)}3', 'Řešení po krocích', BLUE)
    head(sh, f'{col_letter(lay.fcol)}3', spec.get('formula_head', 'Vzorec pro sloupec R'), BLUE)
    head(sh, f'{col_letter(lay.ccol)}3', 'Shoda s kroky', BLUE)
    if spec.get('work_table'):
        for j, h in enumerate(spec['work_table']):
            head(sh, f'{col_letter(K0 + j)}3', h)
            for r in DATA_ROWS:
                c = sh.Range(f'{col_letter(K0 + j)}{r}'); fill(c, YELLOW); c.NumberFormat = '0,000'
    if spec.get('helper'):
        hp = spec['helper']
        for j, h in enumerate(hp['heads']):
            head(sh, f'{col_letter(lay.hcol + j)}3', h, BLUE)
            if 'f' in hp:
                for r in DATA_ROWS:
                    c = sh.Range(f'{col_letter(lay.hcol + j)}{r}')
                    c.FormulaLocal = hp['f'][j](X, r); fill(c, HELP); c.NumberFormat = hp['fmts'][j]
            else:
                for i, v in enumerate(hp['values'][j]):
                    c = sh.Range(f'{col_letter(lay.hcol + j)}{4 + i}')
                    c.Value = v; fill(c, HELP); c.NumberFormat = hp['fmts'][j]
    sh.Rows(3).RowHeight = 32
    # column A: task, procedure, source, equations
    r = 4
    for t in spec['text']:
        r = block(sh, r, t)
    r = block(sh, r, spec['postup'], italic=True)
    r = block(sh, r, spec['source'], color=GREY)
    head(sh, f'A{r}', 'Potřebné vztahy', BLUE)
    eqs = []
    r += 1
    for e in spec['eqs']:
        legend_rows = max(1, math.ceil(len(parse_rich(e['legend'])[0]) / 58))
        eqs.append(dict(e, eqRow=r))
        sh.Range(f'A{r + e["rows"]}:A{r + e["rows"] + legend_rows - 1}').Merge()
        textcell(sh, f'A{r + e["rows"]}', e['legend'], color=GREY)
        r += e['rows'] + legend_rows + 1
    # work area and solution
    for kind, it, row in lay.place:
        if kind == 'h':
            for c in (G, Q):
                textcell(sh, f'{col_letter(c)}{row}', it, bold=True, color=BLUE, wrap=False)
            continue
        label = f'{it["num"]}. {it["label"]}'
        textcell(sh, f'{col_letter(G)}{row}', label, wrap=False); textcell(sh, f'{col_letter(Q)}{row}', label, wrap=False)
        first = None
        for j, fn in enumerate(it['f']):
            if fn is None:
                continue
            w = sh.Range(f'{col_letter(lay.wval[j])}{row}'); fill(w, YELLOW); w.NumberFormat = it['fmt']
            f = fn(X)
            c = sh.Range(f'{col_letter(lay.sval[j])}{row}'); c.FormulaLocal = f; fill(c, SOL); c.NumberFormat = it['fmt']
            first = first or f
        textcell(sh, f'{col_letter(lay.fcol)}{row}', plain_formula(first), wrap=False, raw=True)
    # checks
    r = lay.end + 1
    textcell(sh, f'{col_letter(Q)}{r}', 'Kontrola funkcí Excelu', bold=True, color=BLUE, wrap=False)
    r += 1
    for label, fns, comp, fmt in spec['checks']:
        textcell(sh, f'{col_letter(Q)}{r}', f'Kontrola: {label}', wrap=False)
        conds, first = [], None
        for j, fn in enumerate(fns):
            if fn is None:
                continue
            f = fn(X)
            c = sh.Range(f'{col_letter(lay.sval[j])}{r}'); c.FormulaLocal = f; fill(c, CHECK); c.NumberFormat = fmt
            conds.append(f'ABS({col_letter(lay.sval[j])}{r}-{X.s(comp[j], j)})<{TOL}')
            first = first or f
        textcell(sh, f'{col_letter(lay.fcol)}{r}', plain_formula(first), wrap=False, raw=True)
        s = sh.Range(f'{col_letter(lay.ccol)}{r}')
        cond = conds[0] if len(conds) == 1 else f'A({";".join(conds)})'
        s.FormulaLocal = f'=KDYŽ({cond};"ano";"ne")'
        fill(s, CHECK); s.HorizontalAlignment = -4108
        r += 1
    sh.Range(f'G4:{col_letter(lay.hcol + 5)}{r}').VerticalAlignment = -4108
    # interpretation
    r += 1
    rng = f'{col_letter(Q)}{r}:{col_letter(lay.ccol)}{r}'
    head(sh, f'{col_letter(Q)}{r}', 'Postup a interpretace', BLUE); sh.Range(rng).Merge()
    n = math.ceil(len(parse_rich(spec['interp'])[0]) / 150) + 1
    sh.Range(f'{col_letter(Q)}{r + 1}:{col_letter(lay.ccol)}{r + n}').Merge()
    textcell(sh, f'{col_letter(Q)}{r + 1}', spec['interp'])
    sh.Rows('4:140').RowHeight = 18
    sh.Rows(3).RowHeight = 32
    if spec.get('chart'):
        add_qq_chart(sh, lay, spec['chart'])
    else:
        # placeholder so that the sheet has a drawing part for the equations; removed when they are injected
        p = sh.Shapes.AddTextbox(1, 0, 0, 8, 8); p.Name = 'EqPlaceholder'
    sh.Activate(); win = sh.Application.ActiveWindow
    win.DisplayGridlines = True
    win.ScrollRow = 1; win.ScrollColumn = 1
    win.SplitColumn = 0; win.SplitRow = 3; win.FreezePanes = True
    sh.Range('A1').Select()
    return eqs


def add_qq_chart(sh, lay, ch):
    hc = lambda j: col_letter(lay.hcol + j)
    left = sh.Range(f'{hc(0)}22').Left; top = sh.Range(f'{hc(0)}22').Top
    shp = sh.Shapes.AddChart2(240, -4169, left, top, 480, 300)
    shp.Name = ch['title']; shp.AlternativeText = ch['alt']
    c = shp.Chart
    while c.SeriesCollection().Count > 0:
        c.SeriesCollection(1).Delete()
    s1 = c.SeriesCollection().NewSeries()
    s1.Name = 'Seřazené hodnoty'; s1.XValues = sh.Range(f'{hc(3)}4:{hc(3)}19'); s1.Values = sh.Range('D4:D19')
    s1.MarkerStyle = 8; s1.MarkerSize = 7
    s1.MarkerBackgroundColor = bgr(BLUE); s1.MarkerForegroundColor = bgr(BLUE); s1.Format.Line.Visible = False
    s2 = c.SeriesCollection().NewSeries()
    s2.Name = 'Referenční přímka'; s2.XValues = sh.Range(f'{hc(3)}4:{hc(3)}19'); s2.Values = sh.Range(f'{hc(4)}4:{hc(4)}19')
    s2.ChartType = 75  # xlXYScatterLinesNoMarkers
    s2.Format.Line.ForeColor.RGB = bgr('B5532A'); s2.Format.Line.Weight = 2; s2.Format.Line.DashStyle = 4
    c.HasTitle = True; c.ChartTitle.Text = ch['title']
    c.HasLegend = True; c.Legend.Position = -4107
    ax = c.Axes(1); ax.HasTitle = True; ax.AxisTitle.Text = ch['xtitle']; ax.MinimumScale = -2; ax.MaximumScale = 2
    ay = c.Axes(2); ay.HasTitle = True; ay.AxisTitle.Text = ch['ytitle']; ay.MinimumScale = 0; ay.MaximumScale = 8


# ---------------------------------------------------------------------------------------------------------------
XDR = 'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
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
    zin = zipfile_open(src)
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
        # remove the placeholder text box
        dx, nrm = re.subn(r'<xdr:twoCellAnchor\b(?:(?!</xdr:twoCellAnchor>).)*?name="EqPlaceholder"(?:(?!</xdr:twoCellAnchor>).)*</xdr:twoCellAnchor>',
                          '', dx, flags=re.S)
        if nrm > 1:
            raise RuntimeError(f'{name}: {nrm} placeholders')
        max_id = max([1] + [int(x) for x in re.findall(r'<xdr:cNvPr id="(\d+)"', dx)])
        root_tag = re.search(r'<xdr:wsDr[^>]*>', dx).group(0)
        if 'xmlns:a="' not in root_tag:
            dx = dx.replace('<xdr:wsDr ', f'<xdr:wsDr xmlns:a="{A}" ', 1)
        dx = dx.replace('</xdr:wsDr>', eq_anchors(eq_layout[name], max_id + 1) + '</xdr:wsDr>')
        files[dpart] = dx.encode('utf-8')
        total += len(eq_layout[name])
    import zipfile
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(infos[n], data)
    return total


def zipfile_open(p):
    import zipfile
    return zipfile.ZipFile(p)


# ---------------------------------------------------------------------------------------------------------------
def finalize(eq_expected):
    pythoncom.CoInitialize()
    xl = win32com.client.DispatchEx('Excel.Application')
    xl.Visible = False; xl.DisplayAlerts = False
    wb = None
    report = {'sheets': {}}
    try:
        wb = xl.Workbooks.Open(STAGE2)
        xl.CalculateFullRebuild()
        eq = charts = errors = 0
        for sh in wb.Worksheets:
            info = {'checks': [], 'values': {}, 'texts': {}, 'yellow_nonempty': 0, 'yellow': 0}
            for s in sh.Shapes:
                if s.HasChart:
                    charts += 1; continue
                if s.Name == 'EqPlaceholder':
                    raise RuntimeError(f'Placeholder left on {sh.Name}')
                if s.TextFrame2.TextRange.MathZones.Count < 1:
                    raise RuntimeError(f'Shape without equation: {sh.Name} {s.Name}')
                eq += 1
            uv = sh.UsedRange.Value
            uv = uv if isinstance(uv, tuple) else ((uv,),)
            errors += sum(1 for row in uv for v in row if isinstance(v, int) and v <= -2146826200)
            if sh.Name != 'Prehled':
                for i in range(4, 60):
                    for j in range(H0, Q):
                        cell = sh.Cells(i, j)
                        if cell.Interior.Color == bgr(YELLOW):
                            info['yellow'] += 1
                            if cell.Formula != '':
                                info['yellow_nonempty'] += 1
                ur = sh.UsedRange
                last_col = ur.Column + ur.Columns.Count - 1
                for i in range(4, 60):
                    for j in range(R0, last_col + 1):
                        cell = sh.Cells(i, j)
                        f = cell.Formula
                        if isinstance(f, str) and f.startswith('='):
                            addr = col_letter(j) + str(i)
                            info['values'][addr] = cell.Value
                            info['texts'][addr] = cell.Text
                            if cell.Value in ('ano', 'ne'):
                                info['checks'].append(cell.Value)
            report['sheets'][sh.Name] = info
        report.update(equations=eq, charts=charts, errors=errors)
        if errors:
            raise RuntimeError(f'formula errors: {errors}')
        if eq != eq_expected:
            raise RuntimeError(f'equations {eq} != {eq_expected}')
        bad = {n: i['yellow_nonempty'] for n, i in report['sheets'].items() if i['yellow_nonempty']}
        if bad:
            raise RuntimeError(f'Yellow cells not empty: {bad}')
        nonok = {n: i['checks'] for n, i in report['sheets'].items() if any(v != 'ano' for v in i['checks'])}
        if nonok:
            raise RuntimeError(f'Checks failing: {nonok}')
        for sh in wb.Worksheets:
            sh.Activate(); sh.Range('A1').Select(); xl.ActiveWindow.ScrollRow = 1; xl.ActiveWindow.ScrollColumn = 1
        wb.Worksheets('Prehled').Activate()
        wb.RemovePersonalInformation = True
        if os.path.exists(FINAL): os.remove(FINAL)
        wb.SaveAs(FINAL, 51)
        wb.Close(False); wb = None
    finally:
        if wb is not None: wb.Close(False)
        xl.Quit(); del xl
        pythoncom.CoUninitialize()
    with open(VALUES, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1, default=str)
    return report


if __name__ == '__main__':
    eq_layout = build_stage1()
    n_eq = inject_equations(STAGE1, STAGE2, eq_layout)
    rep = finalize(n_eq)
    shutil.copyfile(FINAL, TARGET)
    n_checks = sum(len(i['checks']) for i in rep['sheets'].values())
    print(f'Chapter 4 exercise workbook: {rep["equations"]} equations, {rep["charts"]} chart(s), '
          f'{n_checks} checks "ano", 0 formula errors -> {args.out}')
