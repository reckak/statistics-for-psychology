# Companion workbook for the chapter 8 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_08/kapitola_08_porovnani_dvou_prumeru_cviceni.xlsx
#
# Layout follows the exercise workbooks of chapters 9 and 10 (and the generator of chapter 6): the Prehled sheet,
# then one sheet per data set (sheet names U1_parova_data, U2_dve_skupiny, U3_zmeny_skupin and U4_ekvivalence are
# listed on the last slide of the presentation). Column A holds the task and, from row 32, the block "Potřebné
# vztahy" with native Excel equations (OMML in text boxes, with alternative text); inputs stand in C:E at the same
# addresses as in the former workbook (scripts/kapitola_08-prezentace-cviceni-grafy.R reads them). The yellow work
# area mirrors the step-by-step solution: every numbered step has a yellow cell in H (and I for the second study in
# U4) on the same row, with the same number and label as in the solution (Q label, R:S values, formula text and
# "Shoda s kroky"); calculations per student have an empty yellow table in K:N of the same shape as the finished
# helper table, which stands in the solution block to the right of "Shoda s kroky". Green rows "Kontrola funkcí
# Excelu" check the steps with direct functions at the end of the solution; "Postup a interpretace" follows.
#
# Build: desktop Excel for Windows in its own hidden instance (pywin32 COM), Czech formulas through FormulaLocal.
# pywin32 calls Excel with the user locale, so number formats are written in Czech notation ('0,000').
# Steps: Excel builds stage1.xlsx in tmp/ with placeholder text boxes for the equations -> the placeholders are
# replaced by OMML in the package (stdlib zipfile) -> a second hidden Excel instance recalculates, verifies equations,
# formula errors, empty yellow cells and checks, writes the values of all solution cells and the addresses of all
# steps to JSON (for the independent check) and saves the final file; only then is the target replaced. The target
# is not touched when any step fails.
#
# Run from the project root (Windows, desktop Excel with Czech formula names, Python 3 with pywin32):
#   py scripts/kapitola_08-prezentace-cviceni.py
# Data and tasks are unchanged from the former workbook (own model data for this course).
import argparse, json, math, os, re, shutil, zipfile
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_08/kapitola_08_porovnani_dvou_prumeru_cviceni.xlsx')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter08-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

INK, BLUE, YELLOW, SOL, HELP, CHECK, GREY, WHITE = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'EEF5FB', 'E2EFDA', '576574', 'FFFFFF'
WORK_T = 'KLMNO'          # yellow work tables
EQ_HEAD, LAST_ROW = 32, 110
LABEL_MAX = 66            # characters that fit on one line of the label columns G and Q (width 60)
SRC_SIM = 'Zdroj: vlastní modelová data pro tuto výuku (simulace), nejde o skutečnou studii.'
CHECK_NOTE = 'Funkce ze zelených řádků „Kontrola funkcí Excelu“ použijte až nakonec, jen pro kontrolu.'


def bgr(hexrgb):
    r, g, b = int(hexrgb[0:2], 16), int(hexrgb[2:4], 16), int(hexrgb[4:6], 16)
    return r + 256 * g + 65536 * b


def col_letter(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def col_num(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def shift(c, k):
    return col_letter(col_num(c) + k)


# ---------------------------------------------------------------------------------------------------------------
# Equations (OMML). Notation of the textbook (chapters 7 and 8): m, s, n, x_i, m_D, s_D, μ_D, μ_0, s_m, m_1, m_2,
# s_1, s_2, n_1, n_2, s_p, s_{m_1−m_2}, t_{0,975 (v)}, d, Δ (Greek upright, Latin italic).
SZ = 1300


def rp(i):
    return (f'<a:rPr lang="cs-CZ" sz="{SZ}" i="{i}"><a:solidFill><a:srgbClr val="{INK}"/></a:solidFill>'
            '<a:latin typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/>'
            '<a:ea typeface="Cambria Math" panose="02040503050406030204" pitchFamily="18" charset="0"/></a:rPr>')


CTRL = f'<m:ctrlPr>{rp(1)}</m:ctrlPr>'
def R(t): return f'<m:r>{rp(1)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'                     # italic symbol
def N(t): return f'<m:r><m:rPr><m:nor/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'  # normal text
def M(t): return f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr>{rp(0)}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'  # upright
def F(a, b): return f'<m:f><m:fPr>{CTRL}</m:fPr><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'
def SUB(e, s): return f'<m:sSub><m:sSubPr>{CTRL}</m:sSubPr><m:e>{e}</m:e><m:sub>{s}</m:sub></m:sSub>'
def SUP(e, s): return f'<m:sSup><m:sSupPr>{CTRL}</m:sSupPr><m:e>{e}</m:e><m:sup>{s}</m:sup></m:sSup>'
def SUBSUP(e, b, p): return (f'<m:sSubSup><m:sSubSupPr>{CTRL}</m:sSubSupPr><m:e>{e}</m:e><m:sub>{b}</m:sub>'
                             f'<m:sup>{p}</m:sup></m:sSubSup>')
def RAD(e): return f'<m:rad><m:radPr><m:degHide m:val="1"/>{CTRL}</m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'
def PAR(e): return f'<m:d><m:dPr>{CTRL}</m:dPr><m:e>{e}</m:e></m:d>'
def SUM(lo, hi, e): return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{CTRL}</m:naryPr>'
                            f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{e}</m:e></m:nary>')


EQ_, MINUS, TM, PM = M(' = '), M(' − '), M(' × '), M(' ± ')
XI = SUB(R('x'), R('i'))
SUM_I = lambda e: SUM(R('i') + M('=1'), R('n'), e)
MD, SD_, SM, MU0, MUD = SUB(R('m'), R('D')), SUB(R('s'), R('D')), SUB(R('s'), R('m')), SUB(M('μ'), M('0')), SUB(M('μ'), R('D'))
M1, M2, S1, S2, N1, N2 = (SUB(R(a), M(b)) for a, b in (('m', '1'), ('m', '2'), ('s', '1'), ('s', '2'), ('n', '1'), ('n', '2')))
MU1, MU2 = SUB(M('μ'), M('1')), SUB(M('μ'), M('2'))
SP, SP2 = SUB(R('s'), R('p')), SUBSUP(R('s'), R('p'), M('2'))
S1Q, S2Q = SUBSUP(R('s'), M('1'), M('2')), SUBSUP(R('s'), M('2'), M('2'))
SDIF = SUB(R('s'), M1 + MINUS + M2)
DIFF = PAR(M1 + MINUS + M2)
Q975 = lambda v: SUB(R('t'), M('0,975 (') + R('v') + EQ_ + v + M(')'))
Q95 = lambda v: SUB(R('t'), M('0,95 (') + R('v') + EQ_ + v + M(')'))
V_PAIR = R('n') + M(' − 1')
V_TWO = N1 + M(' + ') + N2 + M(' − 2')
DELTA = M('Δ')

EQ_MEAN = dict(lines=[R('m') + EQ_ + F(M('1'), R('n')) + SUM_I(XI)], rows=3, alt='m = (1/n) × součet x_i pro i = 1 až n')
EQ_SD = dict(lines=[R('s') + EQ_ + RAD(F(SUM_I(SUP(PAR(XI + MINUS + R('m')), M('2'))), R('n') + M(' − 1')))], rows=3,
             alt='s = odmocnina ze (součtu (x_i − m)^2 pro i = 1 až n děleného (n − 1))')
EQ_SM = dict(lines=[SM + EQ_ + F(SD_, RAD(R('n')))], rows=3, alt='s_m = s_D / √n')
EQ_TP = dict(lines=[R('t') + EQ_ + F(MD + MINUS + MU0, SM)], rows=3, alt='t = (m_D − μ_0) / s_m')
EQ_CIP = dict(lines=[MD + PM + Q975(V_PAIR) + TM + SM], rows=2, alt='m_D ± t_0,975 (v = n − 1) × s_m')
EQ_SP2 = dict(lines=[SP2 + EQ_ + F(PAR(N1 + M(' − 1')) + TM + S1Q + M(' + ') + PAR(N2 + M(' − 1')) + TM + S2Q, V_TWO)],
              rows=3, alt='s_p^2 = ((n_1 − 1) × s_1^2 + (n_2 − 1) × s_2^2) / (n_1 + n_2 − 2)')
EQ_SDIF = dict(lines=[SDIF + EQ_ + SP + TM + RAD(F(M('1'), N1) + M(' + ') + F(M('1'), N2))], rows=3,
               alt='s_(m_1 − m_2) = s_p × odmocnina z (1/n_1 + 1/n_2)')
EQ_TC = dict(lines=[R('t') + EQ_ + F(DIFF + MINUS + PAR(MU1 + MINUS + MU2), SDIF)], rows=3,
             alt='t = ((m_1 − m_2) − (μ_1 − μ_2)) / s_(m_1 − m_2)')
EQ_CIC = dict(lines=[DIFF + PM + Q975(V_TWO) + TM + SDIF], rows=2, alt='(m_1 − m_2) ± t_0,975 (v = n_1 + n_2 − 2) × s_(m_1 − m_2)')
EQ_CI90 = dict(lines=[DIFF + PM + Q95(V_TWO) + TM + SDIF], rows=2, alt='(m_1 − m_2) ± t_0,95 (v = n_1 + n_2 − 2) × s_(m_1 − m_2)')
EQ_EKV = dict(lines=[M('−') + DELTA + M(' ≤ ') + N('dolní mez') + M(' a ') + N('horní mez') + M(' ≤ ') + DELTA], rows=2,
              alt='−Δ ≤ dolní mez a horní mez ≤ Δ (meze 90% intervalu pro rozdíl průměrů)')
EQ_D = dict(lines=[R('d') + EQ_ + F(M1 + MINUS + M2, SP)], rows=3, alt='d = (m_1 − m_2) / s_p')

# Rich-text abbreviations for cell labels: '*x*' italic, '_{...}' subscript, '^{...}' superscript.
mD, sD, sm, muD, mu0, H0, H1 = '*m*_{*D*}', '*s*_{*D*}', '*s*_{*m*}', 'μ_{*D*}', 'μ_{0}', 'H_{0}', 'H_{1}'
m1, m2, s1, s2, n1, n2 = '*m*_{1}', '*m*_{2}', '*s*_{1}', '*s*_{2}', '*n*_{1}', '*n*_{2}'
sp, sp2, sdif = '*s*_{*p*}', '*s*_{*p*}^{2}', '*s*_{*m*1 − *m*2}'
q975, q95 = '*t*_{0,975 (*v*)}', '*t*_{0,95 (*v*)}'

# ---------------------------------------------------------------------------------------------------------------
# Data (unchanged from the former workbook). None = empty cell (missing measurement).
U1_DATA = [(1, 22, 22), (2, 27, 22), (3, 25, 18), (4, 15, 14), (5, 31, None), (6, 31, 27), (7, 29, 24), (8, 24, 25),
           (9, 18, 17), (10, 30, 28), (11, None, 16), (12, 26, 19), (13, 12, 6), (14, 25, 24)]
U2_A = [34, 24, 29, 27, 25, 30, 36, 33, 30, 27, 22, 22, 34, 19, 20, 29]   # testing oneself, C4:C19
U2_B = [26, 24, 33, 26, 22, 20, 30, 18, 26, 17, 11, 28, 17, 28, 20]       # repeated reading, D4:D18
U3_DATA = ([('intervence', a, b) for a, b in ((24, 32), (28, 32), (23, 23), (38, 46), (27, 32), (30, 29), (27, 24),
                                               (35, 40), (22, 22), (21, 28), (31, 31), (27, 37), (38, 37), (27, 33))] +
           [('kontrola', a, b) for a, b in ((20, 11), (25, 27), (29, 32), (25, 23), (34, 32), (32, 39), (25, 33),
                                             (33, 33), (29, 34), (24, 31), (18, 26), (40, 43), (23, 28), (36, 30))])
U4_IN = [(f'Prezenčně: počet {n1}', 120, 24), (f'Prezenčně: průměr {m1}', 61.4, 61.4),
         (f'Prezenčně: směrodatná odchylka {s1}', 11.8, 11.8), (f'Online: počet {n2}', 110, 22),
         (f'Online: průměr {m2}', 60.2, 60.2), (f'Online: směrodatná odchylka {s2}', 12.6, 12.6),
         ('Hranice ekvivalence Δ', 5, 5)]
assert len(U1_DATA) == 14 and len(U2_A) == 16 and len(U2_B) == 15 and len(U3_DATA) == 28

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications.
#   items: ('h', text) heading in work area and solution; dict(id, label, f, fmt) numbered step;
#          ('hc', text) heading of the checks (solution only); dict(check=id, label, f, fmt) check row.
#   f(g, r) returns a Czech FormulaLocal for group g; r(id) is the absolute address of a step in the same group.
#   aux: helper tables, each dict(title_row, r1, cols=[dict(h, rn, f(row, A, S), fmt)]); the finished table stands
#   in AUX (right of "Shoda s kroky"), an empty yellow copy in WORK_T. Single-group sheets: AUX = V, W, X, Y.
SHEETS = []
PV = lambda t, v: f'=2*(1-T.DIST(ABS({t});{v};PRAVDA))'

U1_INTERP = (
    'a) Studentovi 5 chybí měření při hluku a studentovi 11 měření v tichu; úplných dvojic je *n* = 12. Funkce '
    'JE.ČISLO (ISNUMBER) a A (AND) označí ve sloupci „úplná dvojice“ studenty s oběma měřeními; řádky ani čísla '
    f'studentů se nemažou ani neposouvají. Součet rozdílů je 38, {mD} = 38 / 12 ≈ 3,17 slova. Součet čtverců '
    f'odchylek je 87,67, rozptyl rozdílů 87,67 / 11 ≈ 7,97 a {sD} ≈ 2,82 slova. b) {H0}: {muD} = 0, {H1}: {muD} ≠ 0. '
    f'Odhad směrodatné chyby {sm} = 2,82 / √12 ≈ 0,815, *v* = 11, *t* = 3,17 / 0,815 ≈ 3,89, oboustranná '
    '*p*-hodnota ≈ 0,003. Rozhodnutí testu: na hladině 0,05 zamítáme nulovou hypotézu, že populační průměr rozdílů '
    'počtu vybavených slov v tichu a při hluku je nulový. c) *t*_{0,975 (*v* = 11)} ≈ 2,201, mezní chyba odhadu '
    '2,201 × 0,815 ≈ 1,79, 95% interval (1,37; 4,96) slova. d) Věcná interpretace: při hluku si studenti vybavili '
    'v průměru asi o 3 slova méně než v tichu; s daty jsou slučitelné průměrné rozdíly přibližně od 1,4 do 5 slov. '
    'Pořadí podmínek bylo vyvážené, takže efekt pořadí rozdíl soustavně nezkresluje. Výsledek platí pro studenty '
    's oběma měřeními; zda jej lze vztáhnout i na studenty 5 a 11, závisí na tom, proč jim měření chybí. e) Průměr '
    'sloupce Ticho ze 13 hodnot je 24,23 a sloupce Hluk ze 13 hodnot 20,15; jejich rozdíl 4,08 porovnává dvě '
    'částečně různé skupiny lidí (v jednom průměru je student 5, ve druhém student 11). Správně je 3,17 z dvanácti '
    'úplných dvojic. Kdybychom úplné dvojice analyzovali jako dvě nezávislé skupiny, odhad rozdílu by vyšel stejně, '
    'ale odhad směrodatné chyby by byl asi třikrát větší (2,48 místo 0,81), protože by zahrnul i stabilní rozdíly '
    'mezi studenty.')

SHEETS.append(dict(
    name='U1_parova_data', title='Úkol 1: Ruší hluk zapamatování?',
    sub='Počet slov ze seznamu 40 slov, která si 14 studentů vybavilo po učení v tichu a po učení při hluku z '
        'kanceláře; pořadí podmínek bylo vyvážené.',
    in_head=['Student', 'Ticho: počet slov', 'Hluk: počet slov'], c_width=12, work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[list(r) for r in U1_DATA],
    text=['Každý student se učil jeden seznam v tichu a jiný při hluku. Sloupce D a E obsahují počty vybavených slov; '
          'dvěma studentům jedno měření chybí (prázdná buňka). Hodnoty jednoho studenta jsou ve stejném řádku '
          'a k sobě patří.',
          'Úkol 1. a) Určete úplné dvojice a spočítejte rozdíly ticho − hluk, jejich průměr a směrodatnou odchylku. '
          'b) Proveďte párový *t*-test (oboustranně, α = 0,05). c) Spočítejte 95% interval pro průměrný rozdíl. '
          'd) Zapište rozhodnutí testu a věcnou interpretaci. e) Proč nestačí odečíst průměry obou sloupců?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti; úplné dvojice, rozdíly, odchylky a jejich čtverce pro '
            'každého studenta patří do žluté tabulky K4:N17. Kvantil vrací T.INV, plochu pod křivkou T.DIST. '
            + CHECK_NOTE),
    zdroj=SRC_SIM,
    eqs=[dict(EQ_MEAN, legend=f'Použijte na rozdíly: *x*_{{*i*}} jsou rozdíly v úplných dvojicích, *n* jejich počet; '
                              f'výsledkem je průměr rozdílů {mD}.'),
         dict(EQ_SD, legend=f'Směrodatná odchylka rozdílů {sD}: součet čtverců odchylek rozdílů od {mD} dělíme *n* − 1.'),
         dict(EQ_SM, legend=f'{sm} = odhad směrodatné chyby průměrného rozdílu; *n* = počet úplných dvojic.'),
         dict(EQ_TP, legend=f'Párový *t*-test: {mu0} je hodnota populačního průměru rozdílů {muD} podle nulové '
                            f'hypotézy (zde 0); *v* = *n* − 1 stupňů volnosti.'),
         dict(EQ_CIP, legend=f'95% interval pro populační průměr rozdílů {muD}; kvantil vrací T.INV(0,975; *v*). '
                             f'Součin kvantilu a {sm} je mezní chyba odhadu.')],
    items=[
        ('h', 'a) Úplné dvojice, rozdíly a jejich souhrny'),
        dict(id='n', label='Počet úplných dvojic *n* = součet sloupce „úplná dvojice“',
             f=lambda g, r: '=SUMA($V$4:$V$17)', fmt='0'),
        dict(id='sum', label='Součet rozdílů', f=lambda g, r: '=SUMA($W$4:$W$17)', fmt='0'),
        dict(id='m', label=f'Průměr rozdílů {mD} = součet / *n*', f=lambda g, r: f'={r("sum")}/{r("n")}', fmt='0,0000'),
        dict(id='ss', label=f'Součet čtverců odchylek rozdílů od {mD}', f=lambda g, r: '=SUMA($Y$4:$Y$17)', fmt='0,0000'),
        dict(id='var', label='Rozptyl rozdílů = součet čtverců / (*n* − 1)', f=lambda g, r: f'={r("ss")}/({r("n")}-1)', fmt='0,0000'),
        dict(id='s', label=f'Směrodatná odchylka rozdílů {sD} = odmocnina z rozptylu',
             f=lambda g, r: f'=ODMOCNINA({r("var")})', fmt='0,0000'),
        ('h', f'b) Párový *t*-test, {H0}: {muD} = 0'),
        dict(id='se', label=f'Odhad směrodatné chyby {sm} = {sD} / odmocnina z *n*',
             f=lambda g, r: f'={r("s")}/ODMOCNINA({r("n")})', fmt='0,0000'),
        dict(id='v', label='Stupně volnosti *v* = *n* − 1', f=lambda g, r: f'={r("n")}-1', fmt='0'),
        dict(id='t', label=f'*t* = ({mD} − {mu0}) / {sm}, kde {mu0} = 0', f=lambda g, r: f'=({r("m")}-0)/{r("se")}', fmt='0,0000'),
        dict(id='p', label='*p*-hodnota oboustranně = 2 × (1 − T.DIST(|*t*|; *v*; PRAVDA))',
             f=lambda g, r: PV(r('t'), r('v')), fmt='0,0000'),
        dict(id='rej', label=f'Zamítáme {H0}? (1 = ano, 0 = ne): *p*-hodnota ≤ 0,05',
             f=lambda g, r: f'=KDYŽ({r("p")}<=0,05;1;0)', fmt='0'),
        ('h', 'c) 95% interval pro průměrný rozdíl'),
        dict(id='q', label=f'Kvantil {q975} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label=f'Mezní chyba odhadu = kvantil × {sm}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label=f'Dolní mez = {mD} − mezní chyba', f=lambda g, r: f'={r("m")}-{r("me")}', fmt='0,00'),
        dict(id='hi', label=f'Horní mez = {mD} + mezní chyba', f=lambda g, r: f'={r("m")}+{r("me")}', fmt='0,00'),
        ('h', 'e) Průměry sloupců spočítané zvlášť (pro srovnání)'),
        dict(id='mt', label='Průměr sloupce Ticho ze všech vyplněných hodnot',
             f=lambda g, r: '=SUMA($D$4:$D$17)/POČET($D$4:$D$17)', fmt='0,0000'),
        dict(id='mh', label='Průměr sloupce Hluk ze všech vyplněných hodnot',
             f=lambda g, r: '=SUMA($E$4:$E$17)/POČET($E$4:$E$17)', fmt='0,0000'),
        dict(id='dm', label='Rozdíl těchto průměrů (porovnává různé skupiny lidí)',
             f=lambda g, r: f'={r("mt")}-{r("mh")}', fmt='0,0000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='m', label=f'PRŮMĚR (AVERAGE)(rozdíly) = {mD}', f=lambda g, r: '=PRŮMĚR($W$4:$W$17)', fmt='0,0000'),
        dict(check='s', label=f'SMODCH.VÝBĚR.S (STDEV.S)(rozdíly) = {sD}',
             f=lambda g, r: '=SMODCH.VÝBĚR.S($W$4:$W$17)', fmt='0,0000'),
        dict(check='p', label='T.TEST (T.TEST)(ticho; hluk; 2; 1), párový',
             f=lambda g, r: '=T.TEST($D$4:$D$17;$E$4:$E$17;2;1)', fmt='0,0000'),
        dict(check='me', label=f'CONFIDENCE.T (CONFIDENCE.T)(0,05; {sD}; *n*)',
             f=lambda g, r: f'=CONFIDENCE.T(0,05;{r("s")};{r("n")})', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h='Úplná dvojice (1 = ano)', rn=17, f=lambda row, A, S: f'=KDYŽ(A(JE.ČISLO(D{row});JE.ČISLO(E{row}));1;0)', fmt='0'),
        dict(h='Rozdíl ticho − hluk', rn=17, f=lambda row, A, S: f'=KDYŽ({A[0]}{row}=1;D{row}-E{row};"")', fmt='0'),
        dict(h=f'Odchylka od {mD}', rn=17, f=lambda row, A, S: f'=KDYŽ({A[0]}{row}=1;{A[1]}{row}-{S["m"][0]};"")', fmt='0,00'),
        dict(h='Čtverec odchylky', rn=17, f=lambda row, A, S: f'=KDYŽ({A[0]}{row}=1;{A[2]}{row}^2;"")', fmt='0,00')])],
    interp=U1_INTERP,
))

U2_INTERP = (
    f'a) Zkoušení: {n1} = 16, součet 441, {m1} ≈ 27,56, *s*_{{1}}^{{2}} ≈ 27,46, {s1} ≈ 5,24. Čtení: {n2} = 15, '
    f'součet 346, {m2} ≈ 23,07, *s*_{{2}}^{{2}} ≈ 34,78, {s2} ≈ 5,90. Skupiny jsou téměř stejně velké a jejich '
    'směrodatné odchylky podobné, klasický test se společným odhadem rozptylu je proto vhodný. b) Rozdíl průměrů je '
    f'4,50 bodu. {sp2} = (15 × 27,46 + 14 × 34,78) / 29 ≈ 31,00, {sp} ≈ 5,57. Odhad směrodatné chyby rozdílu je '
    f'{sdif} = 5,57 × √(1/16 + 1/15) ≈ 2,00, *v* = 29, *t* = 4,50 / 2,00 ≈ 2,25, oboustranná *p*-hodnota ≈ 0,032. '
    'Rozhodnutí testu: na hladině 0,05 zamítáme nulovou hypotézu, že se populační průměry obou způsobů učení '
    'neliší. c) *t*_{0,975 (*v* = 29)} ≈ 2,045, mezní chyba odhadu ≈ 4,09, 95% interval pro rozdíl průměrů '
    '(0,40; 8,59) bodu. d) *d* = 4,50 / 5,57 ≈ 0,81: průměry se liší přibližně o čtyři pětiny společné směrodatné '
    'odchylky; jmenovatelem je společná směrodatná odchylka obou skupin. e) Věcná interpretace: studenti, kteří se '
    'učili zkoušením sebe sama, dosáhli v průměru o 4,5 bodu lepšího výsledku. Odhad je nepřesný: s daty jsou '
    'slučitelné rozdíly průměrů od necelé poloviny bodu po 8,6 bodu. Studenti byli do skupin náhodně přiřazeni, '
    'rozdíl lze proto číst jako odhad účinku způsobu učení. Před výpočtem je vhodné obě skupiny prohlédnout '
    'v grafu (odlehlé hodnoty, tvar rozdělení).')


SHEETS.append(dict(
    name='U2_dve_skupiny', title='Úkol 2: Zkoušení sebe sama, nebo opakované čtení?',
    sub='31 studentů bylo náhodně rozděleno do dvou skupin podle způsobu učení; body v závěrečném testu po týdnu (0–40).',
    in_head=['Zkoušení: body', 'Čtení: body'], c_width=12, aux_width=16, work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[[U2_A[i], U2_B[i] if i < len(U2_B) else None] for i in range(len(U2_A))],
    text=['Skupina 1 (16 studentů, sloupec C) se učila text zkoušením sebe sama, skupina 2 (15 studentů, sloupec D) '
          'jej opakovaně četla. Po týdnu všichni psali stejný test. Každý student je jen v jedné skupině.',
          'Úkol 2. a) Spočítejte průměr a směrodatnou odchylku každé skupiny. b) Spočítejte společný odhad rozptylu '
          'a proveďte klasický *t*-test pro dva nezávislé výběry (oboustranně, α = 0,05). c) Spočítejte 95% interval '
          'pro rozdíl průměrů. d) Spočítejte Cohenovo *d*. e) Zapište rozhodnutí testu a věcnou interpretaci.'],
    postup=('Postup: počítejte po krocích ve žluté oblasti; odchylky od průměru skupiny a jejich čtverce patří do '
            'žluté tabulky K4:N19. Kvantil vrací T.INV, plochu pod křivkou T.DIST. ' + CHECK_NOTE),
    zdroj=SRC_SIM,
    eqs=[dict(EQ_MEAN, legend=f'Průměr spočítejte pro každou skupinu zvlášť: {m1} (zkoušení) a {m2} (opakované čtení).'),
         dict(EQ_SD, legend=f'Výběrová směrodatná odchylka každé skupiny, {s1} a {s2}; jejich druhé mocniny jsou '
                            f'výběrové rozptyly.'),
         dict(EQ_SP2, legend=f'{sp2} = společný odhad rozptylu: vážený průměr obou výběrových rozptylů; {n1} a {n2} '
                             f'jsou velikosti skupin. Odmocnina {sp} je společná směrodatná odchylka.'),
         dict(EQ_SDIF, legend='Odhad směrodatné chyby rozdílu průměrů dvou nezávislých skupin.'),
         dict(EQ_TC, legend='Klasický *t*-test: μ_{1} − μ_{2} je rozdíl populačních průměrů podle nulové hypotézy '
                            f'(zde 0); *v* = {n1} + {n2} − 2.'),
         dict(EQ_CIC, legend='95% interval pro rozdíl populačních průměrů μ_{1} − μ_{2}.'),
         dict(EQ_D, legend='Cohenovo *d*: rozdíl průměrů v jednotkách společné směrodatné odchylky.')],
    items=[
        ('h', 'a) Průměry a směrodatné odchylky skupin'),
        dict(id='n1', label=f'Zkoušení: počet studentů {n1}', f=lambda g, r: '=POČET($C$4:$C$19)', fmt='0'),
        dict(id='sum1', label='Zkoušení: součet bodů', f=lambda g, r: '=SUMA($C$4:$C$19)', fmt='0'),
        dict(id='m1', label=f'Zkoušení: průměr {m1} = součet / {n1}', f=lambda g, r: f'={r("sum1")}/{r("n1")}', fmt='0,0000'),
        dict(id='ss1', label='Zkoušení: součet čtverců odchylek od průměru',
             f=lambda g, r: '=SUMA($W$4:$W$19)', fmt='0,0000'),
        dict(id='var1', label=f'Zkoušení: rozptyl *s*_{{1}}^{{2}} = součet čtverců / ({n1} − 1)',
             f=lambda g, r: f'={r("ss1")}/({r("n1")}-1)', fmt='0,0000'),
        dict(id='s1', label=f'Zkoušení: směrodatná odchylka {s1} = odmocnina z rozptylu', f=lambda g, r: f'=ODMOCNINA({r("var1")})', fmt='0,0000'),
        dict(id='n2', label=f'Čtení: počet studentů {n2}', f=lambda g, r: '=POČET($D$4:$D$18)', fmt='0'),
        dict(id='sum2', label='Čtení: součet bodů', f=lambda g, r: '=SUMA($D$4:$D$18)', fmt='0'),
        dict(id='m2', label=f'Čtení: průměr {m2} = součet / {n2}', f=lambda g, r: f'={r("sum2")}/{r("n2")}', fmt='0,0000'),
        dict(id='ss2', label='Čtení: součet čtverců odchylek od průměru',
             f=lambda g, r: '=SUMA($Y$4:$Y$18)', fmt='0,0000'),
        dict(id='var2', label=f'Čtení: rozptyl *s*_{{2}}^{{2}} = součet čtverců / ({n2} − 1)',
             f=lambda g, r: f'={r("ss2")}/({r("n2")}-1)', fmt='0,0000'),
        dict(id='s2', label=f'Čtení: směrodatná odchylka {s2} = odmocnina z rozptylu', f=lambda g, r: f'=ODMOCNINA({r("var2")})', fmt='0,0000'),
        ('h', f'b) Klasický *t*-test, {H0}: μ_{{1}} = μ_{{2}}'),
        dict(id='dif', label=f'Rozdíl průměrů {m1} − {m2}', f=lambda g, r: f'={r("m1")}-{r("m2")}', fmt='0,0000'),
        dict(id='sp2', label=f'Společný odhad rozptylu {sp2} (rovnice 3)',
             f=lambda g, r: f'=(({r("n1")}-1)*{r("var1")}+({r("n2")}-1)*{r("var2")})/({r("n1")}+{r("n2")}-2)', fmt='0,0000'),
        dict(id='sp', label=f'Společná směrodatná odchylka {sp} = odmocnina z {sp2}',
             f=lambda g, r: f'=ODMOCNINA({r("sp2")})', fmt='0,0000'),
        dict(id='se', label=f'Odhad směrodatné chyby rozdílu {sdif} (rovnice 4)',
             f=lambda g, r: f'={r("sp")}*ODMOCNINA(1/{r("n1")}+1/{r("n2")})', fmt='0,0000'),
        dict(id='v', label=f'Stupně volnosti *v* = {n1} + {n2} − 2', f=lambda g, r: f'={r("n1")}+{r("n2")}-2', fmt='0'),
        dict(id='t', label=f'*t* = ({m1} − {m2} − 0) / {sdif}', f=lambda g, r: f'=({r("dif")}-0)/{r("se")}', fmt='0,0000'),
        dict(id='p', label='*p*-hodnota oboustranně = 2 × (1 − T.DIST(|*t*|; *v*; PRAVDA))',
             f=lambda g, r: PV(r('t'), r('v')), fmt='0,0000'),
        dict(id='rej', label=f'Zamítáme {H0}? (1 = ano, 0 = ne): *p*-hodnota ≤ 0,05',
             f=lambda g, r: f'=KDYŽ({r("p")}<=0,05;1;0)', fmt='0'),
        ('h', 'c) 95% interval pro rozdíl průměrů'),
        dict(id='q', label=f'Kvantil {q975} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label=f'Mezní chyba odhadu = kvantil × {sdif}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='Dolní mez = rozdíl průměrů − mezní chyba', f=lambda g, r: f'={r("dif")}-{r("me")}', fmt='0,00'),
        dict(id='hi', label='Horní mez = rozdíl průměrů + mezní chyba', f=lambda g, r: f'={r("dif")}+{r("me")}', fmt='0,00'),
        ('h', 'd) Cohenovo *d*'),
        dict(id='d', label=f'Cohenovo *d* = ({m1} − {m2}) / {sp}', f=lambda g, r: f'={r("dif")}/{r("sp")}', fmt='0,0000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='m1', label=f'PRŮMĚR (AVERAGE)(zkoušení) = {m1}', f=lambda g, r: '=PRŮMĚR($C$4:$C$19)', fmt='0,0000'),
        dict(check='m2', label=f'PRŮMĚR (AVERAGE)(čtení) = {m2}', f=lambda g, r: '=PRŮMĚR($D$4:$D$18)', fmt='0,0000'),
        dict(check='s1', label=f'SMODCH.VÝBĚR.S (STDEV.S)(zkoušení) = {s1}', f=lambda g, r: '=SMODCH.VÝBĚR.S($C$4:$C$19)', fmt='0,0000'),
        dict(check='s2', label=f'SMODCH.VÝBĚR.S (STDEV.S)(čtení) = {s2}', f=lambda g, r: '=SMODCH.VÝBĚR.S($D$4:$D$18)', fmt='0,0000'),
        dict(check='p', label='T.TEST (T.TEST)(zkoušení; čtení; 2; 2), společný rozptyl',
             f=lambda g, r: '=T.TEST($C$4:$C$19;$D$4:$D$18;2;2)', fmt='0,0000'),
        dict(check='q', label='T.INV.2T (T.INV.2T)(0,05; *v*)', f=lambda g, r: f'=T.INV.2T(0,05;{r("v")})', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h=f'Zkoušení: odchylka od {m1}', rn=19, f=lambda row, A, S: f'=C{row}-{S["m1"][0]}', fmt='0,00'),
        dict(h='Zkoušení: čtverec odchylky', rn=19, f=lambda row, A, S: f'={A[0]}{row}^2', fmt='0,00'),
        dict(h=f'Čtení: odchylka od {m2}', rn=18, f=lambda row, A, S: f'=D{row}-{S["m2"][0]}', fmt='0,00'),
        dict(h='Čtení: čtverec odchylky', rn=18, f=lambda row, A, S: f'={A[2]}{row}^2', fmt='0,00')])],
    interp=U2_INTERP,
))

U3_INTERP = (
    'a) Intervence: součet změn 48, průměrná změna 48 / 14 ≈ 3,43 bodu, směrodatná odchylka změn ≈ 4,16. Kontrola: '
    'součet změn 29, průměrná změna 29 / 14 ≈ 2,07 bodu, směrodatná odchylka změn ≈ 5,28. b) Intervence: odhad '
    'směrodatné chyby 4,16 / √14 ≈ 1,11, *t* ≈ 3,08, *v* = 13, *p*-hodnota ≈ 0,009; průměrná změna je statisticky '
    'významná. Kontrola: odhad směrodatné chyby ≈ 1,41, *t* ≈ 1,47, *p*-hodnota ≈ 0,166; průměrná změna statisticky '
    f'významná není. c) Rozdíl průměrných změn je 3,43 − 2,07 ≈ 1,36 bodu. {sp2} ≈ 22,63, odhad směrodatné chyby '
    'rozdílu ≈ 1,80, *v* = 26, *t* ≈ 0,75, *p*-hodnota ≈ 0,457; mezní chyba odhadu ≈ 3,70 a 95% interval '
    '(−2,34; 5,05) bodu. Rozhodnutí testu: na hladině 0,05 nezamítáme nulovou hypotézu, že se populační průměrné '
    'změny obou skupin neliší. d) Věcná interpretace: intervenční skupina se zlepšila v průměru o 1,4 bodu víc než '
    'kontrolní, ale odhad je velmi nepřesný; s daty je slučitelný nulový i mírně opačný účinek stejně jako zlepšení '
    'o 5 bodů. Závěr „program funguje, protože jen v intervenční skupině je změna významná“ není oprávněný: '
    'významný a nevýznamný výsledek se od sebe nemusí významně lišit. O účinku programu vypovídá přímé porovnání '
    'změn. Zlepšila se i kontrolní skupina (opakování dotazníku, společně strávený čas, plynutí semestru); bez ní '
    'bychom celou změnu 3,43 bodu mohli mylně připsat programu. Studie se 14 studenty ve skupině účinek nedokázala '
    'odhadnout dost přesně.')


def u3_group(tag, rows, nid, word):
    a, b = rows
    k = '1' if nid == '1' else '2'
    return [
        dict(id=f'n{k}', label=f'{word}: počet studentů *n*_{{{k}}}', f=lambda g, r: f'=POČET($V${a}:$V${b})', fmt='0'),
        dict(id=f'sum{k}', label=f'{word}: součet změn', f=lambda g, r: f'=SUMA($V${a}:$V${b})', fmt='0'),
        dict(id=f'm{k}', label=f'{word}: průměrná změna *m*_{{{k}}} = součet / *n*_{{{k}}}',
             f=lambda g, r: f'={r(f"sum{k}")}/{r(f"n{k}")}', fmt='0,0000'),
        dict(id=f'ss{k}', label=f'{word}: součet čtverců odchylek změn od *m*_{{{k}}}',
             f=lambda g, r: f'=SUMA($X${a}:$X${b})', fmt='0,0000'),
        dict(id=f'var{k}', label=f'{word}: rozptyl změn = součet čtverců / (*n*_{{{k}}} − 1)',
             f=lambda g, r: f'={r(f"ss{k}")}/({r(f"n{k}")}-1)', fmt='0,0000'),
        dict(id=f's{k}', label=f'{word}: směrodatná odchylka změn *s*_{{{k}}}',
             f=lambda g, r: f'=ODMOCNINA({r(f"var{k}")})', fmt='0,0000'),
        dict(id=f'se{k}', label=f'{word}: odhad směrodatné chyby {sm} = *s*_{{{k}}} / √*n*_{{{k}}}',
             f=lambda g, r: f'={r(f"s{k}")}/ODMOCNINA({r(f"n{k}")})', fmt='0,0000'),
        dict(id=f'v{k}', label=f'{word}: stupně volnosti *v* = *n*_{{{k}}} − 1', f=lambda g, r: f'={r(f"n{k}")}-1', fmt='0'),
        dict(id=f't{k}', label=f'{word}: *t* = (*m*_{{{k}}} − 0) / {sm}', f=lambda g, r: f'=({r(f"m{k}")}-0)/{r(f"se{k}")}', fmt='0,0000'),
        dict(id=f'p{k}', label=f'{word}: *p*-hodnota oboustranně', f=lambda g, r: PV(r(f't{k}'), r(f'v{k}')), fmt='0,0000'),
    ]


SHEETS.append(dict(
    name='U3_zmeny_skupin', title='Úkol 3: Pomohl program duševní pohodě?',
    sub='Skór duševní pohody (0–50, vyšší = lepší) 28 studentů před čtyřtýdenním programem a po něm; náhodné '
        'přiřazení do intervenční a aktivní kontrolní skupiny po 14.',
    in_head=['Skupina', 'Před: skór', 'Po: skór'], c_width=12, aux_width=16, work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[list(r) for r in U3_DATA],
    text=['Intervenční skupina (řádky 4–17) absolvovala program na zvládání stresu, aktivní kontrolní skupina '
          '(řádky 18–31) se stejně dlouho scházela ke společnému čtení. Sloupce D a E obsahují skór před programem '
          'a po něm.',
          'Úkol 3. a) Spočítejte změnu po − před u každého studenta a průměrnou změnu v obou skupinách. b) Otestujte '
          'změnu v každé skupině párovým *t*-testem. c) Klasickým *t*-testem porovnejte změny obou skupin a spočítejte '
          '95% interval pro rozdíl průměrných změn. d) Co lze říci o účinku programu?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti; změny po − před, jejich odchylky od průměrné změny vlastní '
            'skupiny a čtverce odchylek patří do žluté tabulky K4:M31. Kvantil vrací T.INV, plochu pod křivkou '
            'T.DIST. ' + CHECK_NOTE),
    zdroj=SRC_SIM,
    eqs=[dict(EQ_SM, legend=f'Uvnitř skupiny: {sD} je směrodatná odchylka změn (po − před), *n* počet studentů ve '
                            f'skupině.'),
         dict(EQ_TP, legend=f'Párový *t*-test změny uvnitř skupiny: {mD} je průměrná změna skupiny (v řešení {m1}, '
                            f'resp. {m2}), {mu0} = 0; *v* = *n* − 1.'),
         dict(EQ_SP2, legend=f'Mezi skupinami: {s1} a {s2} jsou směrodatné odchylky změn v intervenční a kontrolní '
                             f'skupině, {n1} a {n2} velikosti skupin.'),
         dict(EQ_SDIF, legend=f'Odhad směrodatné chyby rozdílu průměrných změn; {sp} je odmocnina z {sp2}.'),
         dict(EQ_TC, legend=f'Klasický *t*-test rozdílu průměrných změn {m1} − {m2}; podle nulové hypotézy je rozdíl '
                            f'populačních průměrných změn 0; *v* = {n1} + {n2} − 2.'),
         dict(EQ_CIC, legend='95% interval pro rozdíl populačních průměrných změn.')],
    items=([('h', 'a), b) Intervenční skupina: změny a párový t-test (řádky 4–17)')]
           + u3_group('i', (4, 17), '1', 'Intervenční skupina')
           + [('h', 'a), b) Kontrolní skupina: změny a párový t-test (řádky 18–31)')]
           + u3_group('k', (18, 31), '2', 'Kontrolní skupina')
           + [('h', 'c) Rozdíl průměrných změn: klasický t-test a 95% interval'),
              dict(id='dif', label=f'Rozdíl průměrných změn {m1} − {m2} (intervence − kontrola)',
                   f=lambda g, r: f'={r("m1")}-{r("m2")}', fmt='0,0000'),
              dict(id='sp2', label=f'Společný odhad rozptylu změn {sp2} (rovnice 3)',
                   f=lambda g, r: f'=(({r("n1")}-1)*{r("var1")}+({r("n2")}-1)*{r("var2")})/({r("n1")}+{r("n2")}-2)',
                   fmt='0,0000'),
              dict(id='sp', label=f'Společná směrodatná odchylka {sp} = odmocnina z {sp2}',
                   f=lambda g, r: f'=ODMOCNINA({r("sp2")})', fmt='0,0000'),
              dict(id='se', label=f'Odhad směrodatné chyby rozdílu {sdif} (rovnice 4)',
                   f=lambda g, r: f'={r("sp")}*ODMOCNINA(1/{r("n1")}+1/{r("n2")})', fmt='0,0000'),
              dict(id='v', label=f'Stupně volnosti *v* = {n1} + {n2} − 2', f=lambda g, r: f'={r("n1")}+{r("n2")}-2', fmt='0'),
              dict(id='t', label=f'*t* = ({m1} − {m2} − 0) / {sdif}', f=lambda g, r: f'=({r("dif")}-0)/{r("se")}', fmt='0,0000'),
              dict(id='p', label='*p*-hodnota oboustranně = 2 × (1 − T.DIST(|*t*|; *v*; PRAVDA))',
                   f=lambda g, r: PV(r('t'), r('v')), fmt='0,0000'),
              dict(id='rej', label=f'Zamítáme {H0}? (1 = ano, 0 = ne): *p*-hodnota ≤ 0,05',
                   f=lambda g, r: f'=KDYŽ({r("p")}<=0,05;1;0)', fmt='0'),
              dict(id='q', label=f'Kvantil {q975} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
              dict(id='me', label=f'Mezní chyba odhadu = kvantil × {sdif}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
              dict(id='lo', label='Dolní mez = rozdíl − mezní chyba', f=lambda g, r: f'={r("dif")}-{r("me")}', fmt='0,00'),
              dict(id='hi', label='Horní mez = rozdíl + mezní chyba', f=lambda g, r: f'={r("dif")}+{r("me")}', fmt='0,00'),
              ('hc', 'Kontrola funkcí Excelu'),
              dict(check='m1', label=f'PRŮMĚR (AVERAGE)(změny, intervence) = {m1}', f=lambda g, r: '=PRŮMĚR($V$4:$V$17)', fmt='0,0000'),
              dict(check='m2', label=f'PRŮMĚR (AVERAGE)(změny, kontrola) = {m2}', f=lambda g, r: '=PRŮMĚR($V$18:$V$31)', fmt='0,0000'),
              dict(check='p1', label='T.TEST (T.TEST)(po; před; 2; 1), intervence',
                   f=lambda g, r: '=T.TEST($E$4:$E$17;$D$4:$D$17;2;1)', fmt='0,0000'),
              dict(check='p2', label='T.TEST (T.TEST)(po; před; 2; 1), kontrola',
                   f=lambda g, r: '=T.TEST($E$18:$E$31;$D$18:$D$31;2;1)', fmt='0,0000'),
              dict(check='p', label='T.TEST (T.TEST)(změny; změny; 2; 2), rozdíl změn',
                   f=lambda g, r: '=T.TEST($V$4:$V$17;$V$18:$V$31;2;2)', fmt='0,0000')]),
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h='Změna po − před', rn=31, f=lambda row, A, S: f'=E{row}-D{row}', fmt='0'),
        dict(h='Odchylka od průměru skupiny', rn=31,
             f=lambda row, A, S: f'={A[0]}{row}-{S["m1" if row <= 17 else "m2"][0]}', fmt='0,00'),
        dict(h='Čtverec odchylky', rn=31, f=lambda row, A, S: f'={A[1]}{row}^2', fmt='0,00')])],
    interp=U3_INTERP,
))

U4_INTERP = (
    f'Rozdíl průměrů je v obou studiích 61,4 − 60,2 = 1,2 bodu (prezenčně − online) a {sp} ≈ 12,19. a) Velká studie: '
    f'odhad směrodatné chyby rozdílu {sdif} = 12,19 × √(1/120 + 1/110) ≈ 1,61, *v* = 228, *t* ≈ 0,75, oboustranná '
    '*p*-hodnota ≈ 0,457; 95% interval (−1,97; 4,37). Malá studie: odhad směrodatné chyby ≈ 3,60, *v* = 44, '
    '*t* ≈ 0,33, *p*-hodnota ≈ 0,740; 95% interval (−6,05; 8,45). Rozhodnutí testu rozdílu: v obou studiích na '
    'hladině 0,05 nezamítáme nulovou hypotézu, že se populační průměry obou způsobů administrace neliší. '
    f'b) {H0}: rozdíl populačních průměrů je nejvýše −5 nebo nejméně 5; {H1}: leží mezi −5 a 5. Dva jednostranné '
    'testy na hladině 0,05 zamítají, právě když 90% interval pro rozdíl průměrů leží mezi hranicemi (dotyk hranice '
    'stačí). Velká studie: 90% interval (−1,46; 3,86) leží celý mezi −5 a 5, ekvivalence je doložena. Malá studie: '
    '90% interval (−4,84; 7,24) přesahuje horní hranici, ekvivalence doložena není. c) Věcná interpretace: obě '
    'studie mají stejný rozdíl průměrů a v obou je test rozdílu nevýznamný, liší se ale přesností. Velká studie '
    'dokládá, že se průměry obou způsobů administrace liší méně než o předem stanovených 5 bodů. Malá studie je '
    'nerozhodná: data jsou slučitelná s nulovým rozdílem i s rozdílem větším než 5 bodů. Nevýznamný test rozdílu '
    'tedy sám ekvivalenci nedokládá. Závěr se týká průměrů, ne výsledků jednotlivých lidí, a platí jen pro předem '
    'zvolenou hranici Δ = 5. Oproti kapitole 7 jsou zde odhadnuté obě strany srovnání, proto do odhadu směrodatné '
    'chyby vstupují obě skupiny.')
U4C = ['$D', '$E']
u4 = lambda g, row: f'{U4C[g]}${row}'

SHEETS.append(dict(
    name='U4_ekvivalence', title='Úkol 4: Je online administrace rovnocenná prezenční?',
    sub='Test slovní zásoby zadaný prezenčně a online dvěma náhodně vytvořeným skupinám; souhrny velké a malé '
        'studie se stejnými průměry.',
    in_head=['Vstup', 'Velká studie', 'Malá studie'], c_width=34, work_head=['Velká studie', 'Malá studie'],
    groups=['Velká studie', 'Malá studie'],
    inputs=[list(r) for r in U4_IN], in_fmt=[('D5:E5', '0,0'), ('D6:E6', '0,0'), ('D8:E8', '0,0'), ('D9:E9', '0,0')],
    text=['Vydavatel předem stanovil, že rozdíl průměrů obou způsobů administrace do 5 bodů je pro použití testu '
          'zanedbatelný (Δ = 5). Velká studie má 120 a 110 lidí, malá 24 a 22 lidí; průměry a směrodatné odchylky '
          'jsou v obou studiích stejné.',
          'Úkol 4. Pro obě studie: a) proveďte test rozdílu a spočítejte 95% interval pro rozdíl průměrů; b) spočítejte '
          '90% interval a rozhodněte o ekvivalenci; c) porovnejte závěry obou studií.'],
    postup=('Postup: počítejte po krocích ve žluté oblasti, každou studii ve vlastním sloupci (společný odhad '
            'rozptylu, odhad směrodatné chyby rozdílu, kvantily funkcí T.INV, meze intervalů). ' + CHECK_NOTE),
    zdroj='Zdroj: vlastní modelové souhrny pro tuto výuku, nejde o skutečnou studii ani o normy skutečného testu.',
    eqs=[dict(EQ_SP2, legend=f'{sp2} = společný odhad rozptylu ze souhrnů obou skupin; odmocnina {sp} je společná '
                             f'směrodatná odchylka.'),
         dict(EQ_SDIF, legend='Odhad směrodatné chyby rozdílu průměrů dvou nezávislých skupin.'),
         dict(EQ_TC, legend='Test rozdílu: podle nulové hypotézy se populační průměry neliší, μ_{1} − μ_{2} = 0; '
                            f'*v* = {n1} + {n2} − 2.'),
         dict(EQ_CIC, legend='95% interval: patří k oboustrannému testu rozdílu na hladině 0,05.'),
         dict(EQ_CI90, legend='90% interval: patří k testu ekvivalence (dva jednostranné testy, každý na hladině 0,05).'),
         dict(EQ_EKV, legend='Ekvivalence je doložena, leží-li celý 90% interval pro rozdíl průměrů mezi hranicemi −Δ '
                             'a Δ (dotyk hranice stačí); Δ = 5 bodů.')],
    items=[
        ('h', 'a) Test rozdílu a 95% interval'),
        dict(id='dif', label=f'Rozdíl průměrů {m1} − {m2}', f=lambda g, r: f'={u4(g, 5)}-{u4(g, 8)}', fmt='0,00'),
        dict(id='sp2', label=f'Společný odhad rozptylu {sp2} (rovnice 1)',
             f=lambda g, r: f'=(({u4(g, 4)}-1)*{u4(g, 6)}^2+({u4(g, 7)}-1)*{u4(g, 9)}^2)/({u4(g, 4)}+{u4(g, 7)}-2)', fmt='0,0000'),
        dict(id='sp', label=f'Společná směrodatná odchylka {sp} = odmocnina z {sp2}',
             f=lambda g, r: f'=ODMOCNINA({r("sp2")})', fmt='0,0000'),
        dict(id='se', label=f'Odhad směrodatné chyby rozdílu {sdif} (rovnice 2)',
             f=lambda g, r: f'={r("sp")}*ODMOCNINA(1/{u4(g, 4)}+1/{u4(g, 7)})', fmt='0,0000'),
        dict(id='v', label=f'Stupně volnosti *v* = {n1} + {n2} − 2', f=lambda g, r: f'={u4(g, 4)}+{u4(g, 7)}-2', fmt='0'),
        dict(id='t', label=f'*t* = ({m1} − {m2} − 0) / {sdif}', f=lambda g, r: f'=({r("dif")}-0)/{r("se")}', fmt='0,0000'),
        dict(id='p', label='*p*-hodnota oboustranně = 2 × (1 − T.DIST(|*t*|; *v*; PRAVDA))',
             f=lambda g, r: PV(r('t'), r('v')), fmt='0,0000'),
        dict(id='rej', label=f'Test rozdílu zamítá {H0}? (1 = ano, 0 = ne): *p*-hodnota ≤ 0,05',
             f=lambda g, r: f'=KDYŽ({r("p")}<=0,05;1;0)', fmt='0'),
        dict(id='q', label=f'Kvantil {q975} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label=f'Mezní chyba odhadu 95% intervalu = kvantil × {sdif}',
             f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='95% interval: dolní mez = rozdíl − mezní chyba', f=lambda g, r: f'={r("dif")}-{r("me")}', fmt='0,00'),
        dict(id='hi', label='95% interval: horní mez = rozdíl + mezní chyba', f=lambda g, r: f'={r("dif")}+{r("me")}', fmt='0,00'),
        ('h', 'b) Test ekvivalence: dva jednostranné testy pomocí 90% intervalu'),
        dict(id='q9', label=f'Kvantil {q95} = T.INV(0,95; *v*)', f=lambda g, r: f'=T.INV(0,95;{r("v")})', fmt='0,0000'),
        dict(id='me9', label=f'Mezní chyba odhadu 90% intervalu = kvantil × {sdif}',
             f=lambda g, r: f'={r("q9")}*{r("se")}', fmt='0,0000'),
        dict(id='lo9', label='90% interval: dolní mez = rozdíl − mezní chyba', f=lambda g, r: f'={r("dif")}-{r("me9")}', fmt='0,00'),
        dict(id='hi9', label='90% interval: horní mez = rozdíl + mezní chyba', f=lambda g, r: f'={r("dif")}+{r("me9")}', fmt='0,00'),
        dict(id='tl', label='Test vůči dolní hranici zamítá: dolní mez ≥ −Δ (1 = ano)',
             f=lambda g, r: f'=KDYŽ({r("lo9")}>=-{u4(g, 10)};1;0)', fmt='0'),
        dict(id='tu', label='Test vůči horní hranici zamítá: horní mez ≤ Δ (1 = ano)',
             f=lambda g, r: f'=KDYŽ({r("hi9")}<={u4(g, 10)};1;0)', fmt='0'),
        dict(id='ekv', label='Ekvivalence doložena, jen když zamítají oba testy (1 = ano)',
             f=lambda g, r: f'={r("tl")}*{r("tu")}', fmt='0'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='p', label='T.DIST.2T (T.DIST.2T)(|*t*|; *v*)', f=lambda g, r: f'=T.DIST.2T(ABS({r("t")});{r("v")})', fmt='0,0000'),
        dict(check='q', label='T.INV.2T (T.INV.2T)(0,05; *v*)', f=lambda g, r: f'=T.INV.2T(0,05;{r("v")})', fmt='0,0000'),
        dict(check='q9', label='T.INV.2T (T.INV.2T)(0,1; *v*)', f=lambda g, r: f'=T.INV.2T(0,1;{r("v")})', fmt='0,0000'),
    ],
    aux=[], interp=U4_INTERP,
))


# ---------------------------------------------------------------------------------------------------------------
# Rich text: '*m*' italic, '_{...}' subscript, '^{...}' superscript.
def parse_rich(markup):
    out, runs, italic, vert, i = [], [], False, [], 0
    while i < len(markup):
        if markup.startswith('_{', i) or markup.startswith('^{', i):
            vert.append(markup[i]); i += 2; continue
        ch = markup[i]
        if ch == '}' and vert:
            vert.pop()
        elif ch == '*':
            italic = not italic
        else:
            out.append(ch); runs.append((italic, vert[-1] if vert else ''))
        i += 1
    if italic or vert:
        raise ValueError('unbalanced markup: ' + markup)
    spans, k = [], 0
    while k < len(runs):
        m = k
        while m < len(runs) and runs[m] == runs[k]:
            m += 1
        if runs[k] != (False, ''):
            spans.append((k + 1, m - k) + runs[k])
        k = m
    return ''.join(out), spans


def put_text(c, text, raw=False):
    plain_, spans = (text, []) if raw else parse_rich(text)
    c.Value = ("'" + plain_) if plain_.startswith('=') else plain_
    for start, length, italic, vert in spans:
        f = c.GetCharacters(start, length).Font
        if italic: f.Italic = True
        if vert == '_': f.Subscript = True
        if vert == '^': f.Superscript = True


def plain(text):
    return parse_rich(text)[0]


def fill(r, color):
    r.Interior.Color = bgr(color)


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
    put_text(c, text, raw)


def rows_for(text, per_line=54):
    return math.ceil(len(plain(text)) / per_line) + 1


def block(sh, col, r1, text, color=None, italic=False, per_line=54, rows=None):
    n = rows or rows_for(text, per_line)
    sh.Range(f'{col}{r1}:{col}{r1 + n - 1}').Merge()
    textcell(sh, f'{col}{r1}', text, color=color, italic=italic)
    return r1 + n


def row_height(texts, widths):
    lines = max(math.ceil(len(plain(t)) / (w * 1.15)) for t, w in zip(texts, widths))
    return max(18, 15 * lines + 4)


# ---------------------------------------------------------------------------------------------------------------
def build_prehled(sh):
    sh.Activate(); sh.Application.ActiveWindow.DisplayGridlines = False
    for c, w in zip('ABC', (22, 44, 70)):
        sh.Columns(c).ColumnWidth = w
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Porovnání dvou průměrů: párová data a nezávislé skupiny '
                       '(kapitola 8)', bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_parova_data', 'C4:E17: číslo studenta a počet vybavených slov v tichu a při hluku u 14 studentů; dvě buňky '
                           'jsou prázdné (měření chybí)',
         'Úkol 1: úplné dvojice a rozdíly, párový *t*-test, 95% interval pro průměrný rozdíl, rozhodnutí a věcná '
         'interpretace; srovnání s rozdílem průměrů sloupců'),
        ('U2_dve_skupiny', 'C4:C19: body 16 studentů po učení zkoušením sebe sama; D4:D18: body 15 studentů po '
                           'opakovaném čtení',
         'Úkol 2: souhrny skupin, společný odhad rozptylu, klasický *t*-test pro dva nezávislé výběry, 95% interval '
         'pro rozdíl průměrů a Cohenovo *d*'),
        ('U3_zmeny_skupin', 'C4:E31: skupina a skór duševní pohody před programem a po něm u 28 studentů (řádky 4–17 '
                            'intervence, 18–31 aktivní kontrola)',
         'Úkol 3: změny jednotlivých studentů, párový *t*-test změny v každé skupině, klasický *t*-test a 95% interval '
         'pro rozdíl průměrných změn; co plyne ze dvou samostatných testů'),
        ('U4_ekvivalence', 'D4:E10: velikosti skupin, průměry a výběrové směrodatné odchylky prezenční a online '
                           'administrace testu ve velké a v malé studii, hranice ekvivalence Δ = 5',
         'Úkol 4: test rozdílu s 95% intervalem a test ekvivalence pomocí 90% intervalu pro rozdíl průměrů v obou '
         'studiích; srovnání závěrů'),
    ]
    for i, row in enumerate(rows):
        r = 5 + i
        for c, t in zip('ABC', row):
            textcell(sh, f'{c}{r}', t)
        sh.Rows(r).RowHeight = row_height(row, (22, 44, 70))
    textcell(sh, 'A10', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', None, 'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice '
         'a s vysvětlením symbolů. Řešení po krocích ukazuje, jak do nich dosadit.'),
        ('Žluté buňky (sloupce G až I)', YELLOW, 'Pracovní oblast pro vlastní výpočty, vyplňte ji dříve, než se podíváte '
         'na řešení. Výpočet je rozdělen na malé kroky: každý žlutý řádek je jeden mezivýsledek se stejným číslem, '
         'popiskem a řádkem jako v řešení po krocích, takže chybu snadno najdete. V U4 má každá studie vlastní sloupec.'),
        ('Žluté tabulky (sloupce K až N)', YELLOW, 'Pracovní tabulky pro výpočty po jednotlivých studentech: úplné '
         'dvojice a rozdíly (U1), změny (U3), odchylky od průměru a jejich čtverce (U1 až U3). Mají stejný tvar jako '
         'hotové pomocné tabulky v řešení a stejné řádky jako data.'),
        ('Modrý blok „Řešení po krocích“', SOL, 'Výpočet rozepsaný základními operacemi: počty, součty, průměry, '
         'odchylky a jejich čtverce, podíly a odmocniny. Kvantil *t*-rozdělení a plochu pod jeho křivkou základními '
         'operacemi spočítat nelze; tyto kroky dělají funkce T.INV a T.DIST.'),
        ('Světle modré pomocné tabulky', HELP, 'Hotové pomocné tabulky stojí v bloku řešení vpravo, za sloupcem '
         '„Shoda s kroky“ (sloupce V až Y).'),
        ('Zelené řádky', CHECK, 'Kontrola přímou funkcí Excelu (s anglickým názvem), například PRŮMĚR, SMODCH.VÝBĚR.S, '
         'T.TEST, T.DIST.2T, T.INV.2T nebo CONFIDENCE.T. Sloupec „Shoda s kroky“ ukazuje, zda funkce vrací totéž co '
         'výpočet po krocích.'),
        ('Konvence', None, 'České názvy funkcí, desetinná čárka, středník mezi argumenty. Značení učebnice: výběrové '
         f'průměry skupin {m1} a {m2}, směrodatné odchylky {s1} a {s2}, velikosti skupin {n1} a {n2}; průměr rozdílů '
         f'(změn) {mD} a jejich směrodatná odchylka {sD} (index *D* jako rozdíl), populační průměr rozdílů {muD}; '
         f'společný odhad rozptylu {sp2} a společná směrodatná odchylka {sp}; odhad směrodatné chyby průměru {sm} '
         f'a rozdílu dvou průměrů {sdif}; kvantil *t*-rozdělení {q975} s *v* stupni volnosti; hodnota podle nulové '
         f'hypotézy {mu0}; hranice ekvivalence Δ. Všechny testy jsou oboustranné na hladině významnosti 0,05. '
         'Mezivýpočty nezaokrouhlujte; meze intervalů uvádějte na dvě desetinná místa, *p*-hodnoty na tři. Welchův '
         '*t*-test se v sešitu nepočítá. Funkce jsou dostupné v Excelu 2010 a novějším.'),
    ]
    for i, (a, color, b) in enumerate(legend):
        r = 11 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
        if color: fill(sh.Range(f'A{r}'), color)
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    textcell(sh, 'A19', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        'Všechny čtyři úlohy pracují s modelovými daty vytvořenými pro tuto výuku; nejde o skutečné studie ani o normy '
        'skutečných testů.',
        'U1 až U3: jednotlivé hodnoty vznikly simulací z normálního modelu a zaokrouhlením na celá čísla. U2 a U3 byly '
        'vybrány tak, aby ukázaly středně velký rozdíl průměrů (U2) a situaci, kdy je průměrná změna statisticky '
        'významná jen v jedné skupině, ale rozdíl průměrných změn ne (U3). U4: zadané souhrny.',
        'Data k výkladu kapitoly 8 jsou ve studentském sešitu kapitoly (data/kapitola_08.xlsx); tento sešit '
        'k prezentaci jej nenahrazuje.',
    ]
    for i, t in enumerate(origin):
        r = 20 + i
        sh.Range(f'A{r}:C{r}').Merge(); textcell(sh, f'A{r}', t)
        sh.Rows(r).RowHeight = row_height((t,), (136,))


def build_task(xl, sh, spec, step_map):
    G = len(spec['groups'])
    VC = ['R', 'S'][:G]
    FCOL = shift(VC[-1], 1); CCOL = shift(FCOL, 1)
    AUX = [shift(CCOL, 2 + k) for k in range(5)]
    has_aux = bool(spec['aux'])
    if has_aux and AUX[0] != 'V':
        raise RuntimeError(f'{spec["name"]}: helper tables expected from column V')
    sh.Activate(); win = sh.Application.ActiveWindow
    widths = {'A': 54, 'B': 2, 'C': spec.get('c_width', 30), 'D': 12, 'E': 12, 'F': 2, 'G': 60, 'H': 13, 'I': 13,
              'J': 2, 'P': 2, 'Q': 60, FCOL: 50, CCOL: 13}
    aux_w = spec.get('aux_width', 14)
    for c in WORK_T:
        widths[c] = aux_w if has_aux else 2
    for c in VC:
        widths[c] = 13
    if has_aux:
        widths[shift(CCOL, 1)] = 2
        for c in AUX:
            widths[c] = aux_w
    for c, w in widths.items():
        sh.Columns(c).ColumnWidth = w
    sh.Rows(f'4:{LAST_ROW}').RowHeight = 18
    textcell(sh, 'A1', spec['title'], bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', spec['sub'], color=GREY, wrap=False)
    head(sh, 'A3', 'Zadání')
    for c, h in zip('CDE', spec['in_head']):
        head(sh, f'{c}3', h)
    head(sh, 'G3', 'Pracovní oblast')
    for c, h in zip('HI', spec['work_head']):
        head(sh, f'{c}3', h)
    head(sh, 'Q3', 'Řešení po krocích', BLUE)
    for c, h in zip(VC, spec['groups']):
        head(sh, f'{c}3', h, BLUE)
    head(sh, f'{FCOL}3', 'Vzorec pro sloupec R', BLUE); head(sh, f'{CCOL}3', 'Shoda s kroky', BLUE)
    sh.Rows(3).RowHeight = 32
    # inputs
    inp = spec['inputs']
    for i, row in enumerate(inp):
        for k, v in enumerate(row):
            if v is None:
                continue
            c = sh.Range(f'{"CDE"[k]}{4 + i}')
            if isinstance(v, str):
                put_text(c, v)
            else:
                c.Value = v
    sh.Range(f'C4:C{3 + len(inp)}').WrapText = False
    for addr, f in spec.get('in_fmt', []):
        sh.Range(addr).NumberFormat = f
    # task text
    r = 4
    for t in spec['text']:
        r = block(sh, 'A', r, t) + 1
    r = block(sh, 'A', r, spec['postup'], italic=True) + 1
    r = block(sh, 'A', r, spec['zdroj'], color=GREY, rows=2)
    if r > EQ_HEAD:
        raise RuntimeError(f'{spec["name"]}: task text ends on row {r}, equations start on row {EQ_HEAD}')
    head(sh, f'A{EQ_HEAD}', 'Potřebné vztahy', BLUE)
    eqs = []
    r = EQ_HEAD + 1
    for e in spec['eqs']:
        legend_rows = max(1, math.ceil(len(plain(e['legend'])) / 58))
        eqs.append(dict(e, eqRow=r))
        block(sh, 'A', r + e['rows'], e['legend'], color=GREY, rows=legend_rows)
        r += e['rows'] + legend_rows + 1
    if r - 2 > 85:
        raise RuntimeError(f'{spec["name"]}: equations end on row {r - 2}')
    # steps: assign rows
    rows, r = {}, 4
    placed = []
    for it in spec['items']:
        placed.append((it, r))
        if isinstance(it, dict) and 'id' in it:
            if it['id'] in rows:
                raise RuntimeError(f'{spec["name"]}: duplicate step id {it["id"]}')
            rows[it['id']] = r
        r += 1
    end = r - 1
    S = {k: [f'${c}${v}' for c in VC] for k, v in rows.items()}
    step_map[spec['name']] = {k: [f'{c}{v}' for c in VC] for k, v in rows.items()}
    n = 0
    for it, row in placed:
        if isinstance(it, tuple):
            kind, text = it
            text = text.replace('t-test', '*t*-test')
            if len(plain(text)) > LABEL_MAX + 4:
                raise RuntimeError(f'{spec["name"]}: heading too long: {plain(text)}')
            for a in ([f'Q{row}'] if kind == 'hc' else [f'Q{row}', f'G{row}']):
                textcell(sh, a, text, bold=True, color=BLUE, wrap=False)
            continue
        ref = lambda g: (lambda i: S[i][g])
        check = 'check' in it
        if check:
            label = f'Kontrola: {it["label"]}'
        else:
            n += 1; label = f'{n}. {it["label"]}'
            textcell(sh, f'G{row}', label)
            w = sh.Range(f'H{row}:{"HI"[G - 1]}{row}'); fill(w, YELLOW); w.NumberFormat = it['fmt']; w.VerticalAlignment = -4160
        if len(plain(label)) > LABEL_MAX:
            raise RuntimeError(f'{spec["name"]}: label too long ({len(plain(label))}): {plain(label)}')
        textcell(sh, f'Q{row}', label)
        for g, c in enumerate(VC):
            cell = sh.Range(f'{c}{row}')
            cell.FormulaLocal = it['f'](g, ref(g))
            fill(cell, CHECK if check else SOL); cell.NumberFormat = it['fmt']; cell.VerticalAlignment = -4160
        textcell(sh, f'{FCOL}{row}', it['f'](0, ref(0)).replace('$', '').replace('=', '= ', 1), wrap=False, raw=True)
        if check:
            cmp = [f'ABS({c}{row}-{S[it["check"]][g]})<0,000001' for g, c in enumerate(VC)]
            cond = f'A({";".join(cmp)})' if G > 1 else cmp[0]
            s = sh.Range(f'{CCOL}{row}'); s.FormulaLocal = f'=KDYŽ({cond};"ano";"ne")'
            fill(s, CHECK); s.HorizontalAlignment = -4108; s.VerticalAlignment = -4160
    # helper tables (finished in AUX, empty yellow copy in WORK_T)
    for t in spec['aux']:
        acols = [AUX[k] for k in range(len(t['cols']))]
        wcols = [WORK_T[k] for k in range(len(t['cols']))]
        for k, col in enumerate(t['cols']):
            head(sh, f'{wcols[k]}{t["title_row"]}', col['h'], INK)
            head(sh, f'{acols[k]}{t["title_row"]}', col['h'], BLUE)
            r1, rn = t['r1'], col['rn']
            for cols, work in ((acols, False), (wcols, True)):
                rng = sh.Range(f'{cols[k]}{r1}:{cols[k]}{rn}')
                rng.NumberFormat = col['fmt']
                if work:
                    fill(rng, YELLOW)
                else:
                    rng.FormulaLocal = [[col['f'](rr, cols, S)] for rr in range(r1, rn + 1)]
                    fill(rng, HELP)
    # interpretation
    r = end + 2
    head(sh, f'Q{r}', 'Postup a interpretace', BLUE); sh.Range(f'Q{r}:{FCOL}{r}').Merge()
    per_line = 0.95 * (60 + 13 * G + 50)
    nrows = math.ceil(len(plain(spec['interp'])) / per_line) + 2
    sh.Range(f'Q{r + 1}:{FCOL}{r + nrows}').Merge()
    textcell(sh, f'Q{r + 1}', spec['interp'])
    if r + nrows > LAST_ROW:
        raise RuntimeError(f'{spec["name"]}: interpretation ends on row {r + nrows}')
    sh.Rows(f'4:{LAST_ROW}').RowHeight = 18  # writing rich text may autofit single rows
    win.ScrollRow = 1; win.ScrollColumn = 1
    win.SplitColumn = 0; win.SplitRow = 3; win.FreezePanes = True
    sh.Range('A1').Select()
    # placeholder text boxes for the equations (replaced by OMML in inject_equations)
    for i, e in enumerate(eqs):
        top = sh.Range(f'A{e["eqRow"]}').Top + 2
        shp = sh.Shapes.AddTextbox(1, sh.Range('A1').Left + 1.5, top, 280.3, e['rows'] * 18 - 4)
        shp.Name = f'Rovnice {i + 1}'; shp.AlternativeText = e['alt']
        shp.Fill.Visible = False; shp.Line.Visible = False
        shp.TextFrame2.TextRange.Text = e['alt']
        shp.Placement = 2  # move but do not size with cells
    return eqs


def build_stage1():
    pythoncom.CoInitialize()
    xl = win32com.client.DispatchEx('Excel.Application')
    xl.Visible = False; xl.DisplayAlerts = False; xl.ScreenUpdating = False
    wb = None
    step_map = {}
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
            eq_layout[spec['name']] = build_task(xl, sh, spec, step_map)
        xl.CalculateFull()
        prehled.Activate(); prehled.Range('A1').Select()
        if os.path.exists(STAGE1): os.remove(STAGE1)
        wb.SaveAs(STAGE1, 51)
        wb.Close(False); wb = None
        return eq_layout, step_map
    finally:
        if wb is not None: wb.Close(False)
        xl.Quit(); del xl
        pythoncom.CoUninitialize()


# ---------------------------------------------------------------------------------------------------------------
# Equations: replace the placeholder text boxes by OMML (with the placeholder text as fallback).
BODY = ('<xdr:txBody><a:bodyPr vertOverflow="clip" horzOverflow="clip" wrap="square" lIns="36000" tIns="0" rIns="0" '
        'bIns="0" rtlCol="0" anchor="ctr"><a:noAutofit/></a:bodyPr><a:lstStyle/>{}</xdr:txBody>')


def math_paras(lines):
    return ''.join('<a:p><a:pPr algn="l"/><a14:m><m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
                   f'<m:oMathParaPr><m:jc m:val="left"/></m:oMathParaPr><m:oMath>{l}</m:oMath></m:oMathPara></a14:m></a:p>'
                   for l in lines)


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
        dm = re.search(r'<drawing r:id="([^"]+)"/>', txt(part))
        rel = [x for x in re.findall(r'<Relationship\b[^>]*>', txt(relp)) if f'Id="{dm.group(1)}"' in x][0]
        dpart = 'xl/drawings/' + re.search(r'Target="(?:\.\./drawings/|/xl/drawings/)([^"]+)"', rel).group(1)
        dx = txt(dpart)
        for i, e in enumerate(eq_layout[name]):
            sps = [s for s in re.findall(r'<xdr:sp\b.*?</xdr:sp>', dx, flags=re.S) if f'name="Rovnice {i + 1}"' in s]
            if len(sps) != 1:
                raise RuntimeError(f'{name}: placeholder Rovnice {i + 1} found {len(sps)}x')
            sp_ = sps[0]
            choice = re.sub(r'<xdr:txBody>.*?</xdr:txBody>', lambda _: BODY.format(math_paras(e['lines'])), sp_, flags=re.S)
            alt = ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
                   '<mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">'
                   f'{choice}</mc:Choice><mc:Fallback>{sp_}</mc:Fallback></mc:AlternateContent>')
            dx = dx.replace(sp_, alt, 1)
            total += 1
        files[dpart] = dx.encode('utf-8')
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(infos[n], data)
    return total


# ---------------------------------------------------------------------------------------------------------------
def finalize(eq_expected, step_map):
    pythoncom.CoInitialize()
    xl = win32com.client.DispatchEx('Excel.Application')
    xl.Visible = False; xl.DisplayAlerts = False
    wb = None
    report = {'sheets': {}, 'steps': step_map}
    try:
        wb = xl.Workbooks.Open(STAGE2)
        xl.CalculateFullRebuild()
        eq = errors = 0
        for sh in wb.Worksheets:
            info = {'checks': [], 'values': {}, 'yellow_nonempty': 0, 'yellow': 0, 'equations': []}
            for s in sh.Shapes:
                if s.TextFrame2.TextRange.MathZones.Count < 1:
                    raise RuntimeError(f'Shape without equation: {sh.Name} {s.Name}')
                eq += 1; info['equations'].append([s.Name, s.AlternativeText])
            uv = sh.UsedRange.Value
            uv = uv if isinstance(uv, tuple) else ((uv,),)
            errors += sum(1 for row in uv for v in row if isinstance(v, int) and v <= -2146826200)
            if sh.Name != 'Prehled':
                wf = sh.Range(f'G4:O{LAST_ROW}').Formula
                for i, row in enumerate(wf):
                    for j, v in enumerate(row):
                        if sh.Cells(4 + i, 7 + j).Interior.Color == bgr(YELLOW):
                            info['yellow'] += 1
                            if v != '':
                                info['yellow_nonempty'] += 1
                last = col_letter(sh.UsedRange.Column + sh.UsedRange.Columns.Count - 1)
                sf, sv = sh.Range(f'Q4:{last}{LAST_ROW}').Formula, sh.Range(f'Q4:{last}{LAST_ROW}').Value
                for i, (frow, vrow) in enumerate(zip(sf, sv)):
                    for j, (f, v) in enumerate(zip(frow, vrow)):
                        if isinstance(f, str) and f.startswith('='):
                            info['values'][col_letter(17 + j) + str(4 + i)] = v
                            if isinstance(v, str) and v in ('ano', 'ne'):
                                info['checks'].append(v)
            report['sheets'][sh.Name] = info
        report.update(equations=eq, errors=errors)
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
    eq_layout, step_map = build_stage1()
    n_eq = inject_equations(STAGE1, STAGE2, eq_layout)
    rep = finalize(n_eq, step_map)
    shutil.copyfile(FINAL, TARGET)
    print(f'Chapter 8 exercise workbook: {rep["equations"]} equations, '
          f'{sum(len(i["checks"]) for i in rep["sheets"].values())} checks "ano", '
          f'{sum(i["yellow"] for i in rep["sheets"].values())} empty yellow cells -> {os.path.relpath(TARGET, ROOT)}')
