# Companion workbook for the chapter 6 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani_cviceni.xlsx
#
# Layout follows the exercise workbooks of chapters 3, 9 and 10: the Prehled sheet, then one sheet per data set
# (sheet names U1_cislice, U2_prumer, U3_binom_test and U4_z_test are listed on the last slide of the presentation).
# Column A holds the task and, from row 32, the block "Potřebné vztahy" with native Excel equations (OMML in text
# boxes, with alternative text); inputs stand in C:E. The yellow work area mirrors the step-by-step solution: every
# numbered step has a yellow cell in H (and I for a second group) on the same row, with the same number and label as
# in the solution (Q label, R:S values, formula text and "Shoda s kroky"); calculations per data row or per category
# have an empty yellow table in K:O of the same shape as the finished helper table, which stands in the solution
# block to the right of "Shoda s kroky". Green rows "Kontrola funkcí Excelu" check the steps with direct functions;
# "Postup a interpretace" follows.
#
# Build: desktop Excel for Windows in its own hidden instance (pywin32 COM), Czech formulas through FormulaLocal.
# pywin32 calls Excel with the user locale, so number formats are written in Czech notation ('0,000').
# Steps: Excel builds stage1.xlsx in tmp/ with placeholder text boxes for the equations -> the placeholders are
# replaced by OMML in the package (stdlib zipfile) -> a second hidden Excel instance recalculates, verifies equations,
# formula errors, empty yellow cells and checks, writes the values of all solution cells to JSON (for the
# independent check) and saves the final file; only then is the target replaced. The target is not touched when any
# step fails.
#
# Run from the project root (Windows, desktop Excel with Czech formula names, Python 3 with pywin32):
#   py scripts/kapitola_06-prezentace-cviceni.py
# Task texts and data are unchanged from the former workbook (Howell 2013 adaptations U1-U3, model example U4).
import argparse, json, math, os, re, shutil, zipfile
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_06/kapitola_06_vyberove_rozdeleni_a_testovani_cviceni.xlsx')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter06-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

INK, BLUE, YELLOW, SOL, HELP, CHECK, GREY, WHITE = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'EEF5FB', 'E2EFDA', '576574', 'FFFFFF'
WORK_T = 'KLMNO'          # yellow work tables
EQ_HEAD, LAST_ROW = 32, 110
SRC = 'Howell, D. C. (2013). Statistical methods for psychology (8. vyd.). Wadsworth, Cengage Learning.'
POSTUP = ('Postup: počítejte nejprve po krocích základními operacemi ve žluté oblasti. Každý žlutý řádek je jeden '
          'mezivýsledek; stejný řádek řešení po krocích ukazuje jeho hodnotu. Funkce Excelu ze zelených řádků '
          'použijte až nakonec, jen pro kontrolu výsledku.')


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
# Equations (OMML). Notation of the textbook: m, s, n, x_i, μ, σ, σ_m, μ_0, z, X, k, π (Greek upright, Latin italic).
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
def RAD(e): return f'<m:rad><m:radPr><m:degHide m:val="1"/>{CTRL}</m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'
def PAR(e): return f'<m:d><m:dPr>{CTRL}</m:dPr><m:e>{e}</m:e></m:d>'
def BIN(a, b): return (f'<m:d><m:dPr>{CTRL}</m:dPr><m:e><m:f><m:fPr><m:type m:val="noBar"/>{CTRL}</m:fPr>'
                       f'<m:num>{a}</m:num><m:den>{b}</m:den></m:f></m:e></m:d>')
def SUM(lo, hi, e): return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{CTRL}</m:naryPr>'
                            f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{e}</m:e></m:nary>')


EQ_ = M(' = ')
TM = M(' × ')
MU, SG, PI = M('μ'), M('σ'), M('π')
XI, SGM, MU0 = SUB(R('x'), R('i')), SUB(M('σ'), R('m')), SUB(M('μ'), M('0'))
SUM_I = lambda e: SUM(R('i') + M('=1'), R('n'), e)
ONEPI = PAR(M('1 − ') + PI)
PX = lambda inner: R('P') + PAR(inner)
EQ_MEAN = dict(lines=[R('m') + EQ_ + F(M('1'), R('n')) + SUM_I(XI)], rows=3, alt='m = (1/n) × součet x_i pro i = 1 až n')
EQ_SD = dict(lines=[R('s') + EQ_ + RAD(F(SUM_I(SUP(PAR(XI + M(' − ') + R('m')), M('2'))), R('n') + M(' − 1')))], rows=3,
             alt='s = odmocnina ze (součtu (x_i − m)^2 pro i = 1 až n děleného (n − 1))')
EQ_SE = dict(lines=[SGM + EQ_ + F(SG, RAD(R('n')))], rows=3, alt='σ_m = σ / √n')
EQ_ZX = dict(lines=[R('z') + EQ_ + F(R('x') + M(' − ') + MU, SG)], rows=3, alt='z = (x − μ) / σ')
EQ_ZM = dict(lines=[R('z') + EQ_ + F(R('m') + M(' − ') + MU, SGM)], rows=3, alt='z = (m − μ) / σ_m')
EQ_MID = dict(lines=[MU + M(' ± 1,96') + TM + SGM], rows=2, alt='μ ± 1,96 × σ_m')
EQ_BINOM = dict(lines=[PX(R('X') + M(' = ') + R('k')) + EQ_ + BIN(R('n'), R('k')) + TM + SUP(PI, R('k')) + TM
                       + SUP(ONEPI, R('n') + M(' − ') + R('k'))], rows=3,
                alt='P(X = k) = (n nad k) × π^k × (1 − π)^(n − k)')
EQ_MS = dict(lines=[MU + EQ_ + R('n') + TM + PI + M(',    ') + SG + EQ_ + RAD(R('n') + TM + PI + TM + ONEPI)], rows=2,
             alt='μ = n × π, σ = odmocnina z (n × π × (1 − π))')
EQ_PBIN = dict(lines=[R('p') + N('\u2011hodnota') + EQ_ + PX(R('X') + M(' ≥ ') + R('k')) + M(' + ')
                      + PX(R('X') + M(' ≤ ') + R('n') + M(' − ') + R('k'))], rows=2,
               alt='p-hodnota = P(X ≥ k) + P(X ≤ n − k)')
EQ_ZT = dict(lines=[R('z') + EQ_ + F(R('m') + M(' − ') + MU0, SGM)], rows=3, alt='z = (m − μ_0) / σ_m')
EQ_PZ = dict(lines=[R('p') + N('\u2011hodnota') + EQ_ + M('2') + TM + N('plocha nad ') + M('|') + R('z') + M('|')], rows=2,
             alt='p-hodnota = 2 × plocha normovaného normálního rozdělení nad |z|')
EQ_KRIT = dict(lines=[MU0 + M(' ± 1,96') + TM + SGM], rows=2, alt='μ_0 ± 1,96 × σ_m')

# ---------------------------------------------------------------------------------------------------------------
# Data of U1 (Howell 2013, exercises 7.1-7.3): 100 random digits and the means of 50 samples of 5 digits.
DIGITS = [6, 4, 8, 7, 8, 7, 0, 8, 2, 8, 5, 7, 4, 8, 2, 6, 9, 0, 2, 6, 4, 9, 0, 4, 9, 3, 4, 2, 8, 2, 0, 4, 1, 4, 7, 4,
          1, 7, 4, 2, 4, 1, 4, 2, 8, 7, 9, 7, 3, 7, 4, 7, 3, 1, 6, 7, 1, 8, 7, 2, 7, 6, 2, 1, 8, 6, 2, 3, 3, 6, 5, 4,
          1, 7, 2, 1, 0, 2, 6, 0, 8, 3, 2, 4, 3, 8, 4, 5, 7, 0, 8, 4, 2, 8, 6, 3, 7, 3, 5, 1]
MEANS = [2.8, 6.2, 4.4, 5.0, 1.0, 4.6, 3.8, 2.6, 4.0, 4.8, 6.6, 4.6, 6.2, 4.6, 5.6, 6.4, 3.4, 5.4, 5.2, 7.2,
         5.4, 2.6, 4.4, 4.2, 4.4, 5.2, 4.0, 2.6, 5.2, 4.0, 3.6, 4.6, 4.4, 5.0, 5.6, 3.4, 3.2, 4.4, 4.8, 3.8,
         4.4, 2.8, 3.8, 4.6, 5.4, 4.6, 2.4, 5.8, 4.6, 4.8]
assert len(DIGITS) == 100 and len(MEANS) == 50
BINS = [('0,0 až 1,4', '0', '1,5'), ('1,6 až 2,4', '1,5', '2,5'), ('2,6 až 3,4', '2,5', '3,5'), ('3,6 až 4,4', '3,5', '4,5'),
        ('4,6 až 5,4', '4,5', '5,5'), ('5,6 až 6,4', '5,5', '6,5'), ('6,6 až 9,0', '6,5', '9,5')]

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications.
#   items: ('h', text) heading in work area and solution; dict(id, label, f, fmt) numbered step;
#          ('hc', text) heading of the checks (solution only); dict(check=id, label, f, fmt) check row.
#   f(g, r) returns a Czech FormulaLocal for group g; r(id) is the absolute address of a step in the same group.
#   aux: helper tables, each dict(head, cols=[dict(h, f(row), fmt, pre)], r1, rn, title_row); pre = prefilled in the
#   work table too. Helper columns: work table WORK_T[k], finished table AUX[k] (right of "Shoda s kroky").
SHEETS = []

U1_INTERP = (
    'a) Číslice: *n* = 100, součet 447, *m* = 4,47, součet čtverců odchylek 718,91, *s* = odmocnina z 718,91 / 99 ≈ 2,695. '
    'Průměry: *n* = 50, součet 222,4, *m* = 4,448, součet čtverců odchylek 70,365, *s* ≈ 1,198. '
    'b) Oba soubory mají střed blízko μ = 4,5. Výběrová směrodatná odchylka číslic 2,695 je blízko σ = 2,872: popisuje, '
    'jak se od sebe liší jednotlivé číslice. Směrodatná chyba průměru je podle rovnice σ_{*m*} = σ / √5 = 2,872 / 2,236 ≈ 1,285; '
    'směrodatná odchylka 50 průměrů vyšla 1,198. Průměry tedy kolísají přibližně 2,2krát méně než jednotlivé číslice, '
    'jak předpovídá odmocnina z 5. Rozdíl 1,198 proti 1,285 je běžná výběrová variabilita: máme jen 50 výběrů, nikoli '
    'všechny možné. c) Četnosti průměrů v intervalech (Y57:Z63): 1, 1, 8, 14, 18, 6 a 2. Četnosti jednotlivých číslic '
    'jsou zhruba vyrovnané (každá se vyskytla 4krát až 16krát), kdežto průměry tvoří jeden vrchol uprostřed a ubývají '
    'ke krajům: rozdělení průměrů je souměrné a připomíná normální tvar, přestože rozdělení populace normální není. '
    'To je centrální limitní věta v praxi; už pět hodnot stačí, protože rovnoměrné rozdělení populace je souměrné a nemá '
    'těžké chvosty. d) 500 výběrů po 5: stejné výběrové rozdělení (střed 4,5, směrodatná chyba asi 1,28), jen hladší '
    'histogram a přesnější čísla. 50 výběrů po 15: jiné, užší výběrové rozdělení se směrodatnou chybou 2,872 / √15 ≈ 0,74 '
    'a tvarem ještě bližším normálnímu; histogram z 50 hodnot bude stále zubatý.')

SHEETS.append(dict(
    name='U1_cislice', title='Úkol 1: Číslice a průměry výběrů po pěti',
    sub='Populace stejně pravděpodobných číslic 0 až 9 (E4 = μ, E5 = σ); 100 vylosovaných číslic a průměry 50 výběrů po 5 číslicích.',
    in_head=['Číslice (100)', 'Průměry (50)', 'μ a σ'], c_width=14, aux_width=16, work_head=['Číslice', 'Průměry'],
    groups=['Číslice', 'Průměry výběrů'],
    inputs=[[d, MEANS[i] if i < 50 else None, 4.5 if i == 0 else (math.sqrt(8.25) if i == 1 else None)]
            for i, d in enumerate(DIGITS)],
    in_fmt=[('D4:D53', '0,0'), ('E4:E5', '0,000')],
    text=['Číslice 0 až 9 jsou v populaci stejně pravděpodobné (rovnoměrné rozdělení): μ = 4,5, σ ≈ 2,872. Ve sloupci C '
          'je 100 náhodně vylosovaných číslic, ve sloupci D průměry 50 výběrů po 5 číslicích z téže populace.',
          'Úkol 1. a) Spočítejte průměr a výběrovou směrodatnou odchylku číslic i průměrů. b) Co podle rovnice pro '
          'směrodatnou chybu a podle centrální limitní věty čekáte u průměrů? Souhlasí to? c) Roztřiďte průměry do '
          'intervalů a popište tvar jejich rozdělení. d) Co by se změnilo při 500 výběrech po 5 a při 50 výběrech po 15?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti (počet, součet, průměr, odchylky a jejich čtverce, dělení '
            '*n* − 1, odmocnina); odchylky a čtverce pro každou hodnotu patří do žluté tabulky K4:N103, četnosti průměrů '
            'do žluté tabulky M57:N64. PRŮMĚR a SMODCH.VÝBĚR.S použijte až nakonec jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 221–222, úlohy 7.1–7.3. Česká adaptace.',
    eqs=[dict(EQ_MEAN, legend='*m* = výběrový průměr, *x*_{*i*} = jednotlivé hodnoty, *n* = jejich počet.'),
         dict(EQ_SD, legend='*s* = výběrová směrodatná odchylka; součet čtverců odchylek od průměru dělíme *n* − 1.'),
         dict(EQ_SE, legend='σ_{*m*} = směrodatná chyba průměru: o kolik se průměry výběrů velikosti *n* typicky liší; '
                            'σ = směrodatná odchylka populace.')],
    items=[
        ('h', 'a) Průměr'),
        dict(id='n', label='Počet hodnot *n*', f=lambda g, r: f'=POČET({["$C$4:$C$103", "$D$4:$D$53"][g]})', fmt='0'),
        dict(id='sum', label='Součet hodnot', f=lambda g, r: f'=SUMA({["$C$4:$C$103", "$D$4:$D$53"][g]})', fmt='0,0'),
        dict(id='m', label='Průměr *m* = součet / *n*', f=lambda g, r: f'={r("sum")}/{r("n")}', fmt='0,0000'),
        ('h', 'a) Výběrová směrodatná odchylka (žlutá tabulka K4:N103)'),
        dict(id='ss', label='Součet čtverců odchylek od průměru', f=lambda g, r: f'=SUMA({["$X$4:$X$103", "$Z$4:$Z$53"][g]})', fmt='0,000'),
        dict(id='var', label='Výběrový rozptyl = součet čtverců / (*n* − 1)', f=lambda g, r: f'={r("ss")}/({r("n")}-1)', fmt='0,0000'),
        dict(id='s', label='Výběrová směrodatná odchylka *s* = odmocnina z rozptylu', f=lambda g, r: f'=ODMOCNINA({r("var")})', fmt='0,0000'),
        ('h', 'b) Očekávání podle modelu'),
        dict(id='mu', label='Očekávaný střed: μ (pro číslice i průměry)', f=lambda g, r: '=$E$4', fmt='0,000'),
        dict(id='exp', label='Očekávaná směrodatná odchylka: číslice σ, průměry σ_{*m*} = σ / √5',
             f=lambda g, r: '=$E$5' if g == 0 else '=$E$5/ODMOCNINA(5)', fmt='0,0000'),
        dict(id='rat', label='Poměr *s* / očekávaná hodnota', f=lambda g, r: f'={r("s")}/{r("exp")}', fmt='0,000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='m', label='PRŮMĚR (AVERAGE)', f=lambda g, r: f'=PRŮMĚR({["$C$4:$C$103", "$D$4:$D$53"][g]})', fmt='0,0000'),
        dict(check='s', label='SMODCH.VÝBĚR.S (STDEV.S)', f=lambda g, r: f'=SMODCH.VÝBĚR.S({["$C$4:$C$103", "$D$4:$D$53"][g]})', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
            dict(h='Odchylka číslice od *m*', rn=103, f=lambda row, A, S: f'=C{row}-{S["m"][0]}', fmt='0,00'),
            dict(h='Čtverec odchylky číslice', rn=103, f=lambda row, A, S: f'={A[0]}{row}^2', fmt='0,00'),
            dict(h='Odchylka průměru od *m*', rn=53, f=lambda row, A, S: f'=D{row}-{S["m"][1]}', fmt='0,00'),
            dict(h='Čtverec odchylky průměru', rn=53, f=lambda row, A, S: f'={A[2]}{row}^2', fmt='0,00')]),
         dict(title_row=56, r1=57, offset=2, total=True, cols=[
            dict(h='Interval průměrů', rn=63, pre=True, values=[b[0] for b in BINS], fmt='@'),
            dict(h='Četnost', rn=63, fmt='0',
                 f=lambda row, A, S: f'=COUNTIFS($D$4:$D$53;">={BINS[row - 57][1]}";$D$4:$D$53;"<{BINS[row - 57][2]}")')])],
    interp=U1_INTERP,
    chart=dict(title='Rozdělení 50 průměrů výběrů po 5 číslicích', xtitle='Průměr výběru (interval)', ytitle='Četnost',
               alt='Sloupcový graf četností 50 průměrů výběrů po 5 číslicích v sedmi intervalech od 0,0 až 1,4 po 6,6 až 9,0: '
                   '1, 1, 8, 14, 18, 6 a 2. Rozdělení má jeden vrchol uprostřed a je přibližně souměrné.'),
))

U2_INTERP = (
    'a) *z* = (490 − 650) / 50 = −3,2. Výsledek 490 a nižší by mělo jen asi 0,0007 přijatých, tedy přibližně 7 z 10 000. '
    'Mezi přijatými je to tedy velmi neobvyklý výsledek. K závěru o protekci to ale nestačí: výpočet říká, jak vzácný by '
    'byl takový výsledek u typického přijatého studenta, ne proč byl tento student přijat. O přijetí mohla rozhodovat i '
    'jiná kritéria (praxe, doporučení, jiné testy) a vysvětlení je třeba hledat mimo statistiku. b) Směrodatná odchylka '
    '50 je malá, protože jde o přijaté studenty, tedy o výběr s omezeným rozsahem: slabší uchazeči přijati nebyli. Ze '
    'stejného důvodu rozdělení nemusí být normální: dolní část je „useknutá“ přijímací hranicí a zbylé výsledky se mohou '
    'hromadit nad ní. Pak je i podíl 0,0007 jen přibližný. c) Směrodatná chyba je σ_{*m*} = 50 / √25 = 10 bodů, '
    '*z* = (630 − 650) / 10 = −2 a průměr 630 a nižší by vyšel asi u 0,023 skupin po 25 studentech, tedy asi u jedné ze '
    'čtyřiceti čtyř. Průměr skupiny je o 20 bodů nižší než průměr přijatých, výsledek jednoho studenta o 160 bodů; přesto '
    'je i průměr skupiny neobvyklý, protože průměry kolísají pětkrát méně než jednotlivci. d) Prostředních 95 % '
    'jednotlivců: 552,0 až 748,0 bodu; prostředních 95 % průměrů 25 studentů: 630,4 až 669,6 bodu. Rozmezí pro průměry '
    'je pětkrát užší (σ_{*m*} = σ / 5). Nejde o interval spolehlivosti: populační průměr 650 známe a ptáme se, kde budou '
    'ležet výsledky jednotlivců a průměry skupin.')

SHEETS.append(dict(
    name='U2_prumer', title='Úkol 2: Jeden výsledek a průměr skupiny',
    sub='Přijímací test: výsledky přijatých studentů mají přibližně normální rozdělení s průměrem 650 a směrodatnou odchylkou 50 bodů.',
    in_head=['Vstup', 'Hodnota'], work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[['Průměr přijatých μ', 650], ['Směrodatná odchylka σ', 50], ['Výsledek jednoho studenta *x*', 490],
            ['Počet studentů ve skupině *n*', 25], ['Průměr skupiny *m*', 630]],
    text=['Nově přijatí studenti magisterského studia mají ve standardizovaném přijímacím testu průměr 650 a směrodatnou '
          'odchylku 50 bodů (rozdělení přibližně normální). Jeden student byl přijat s výsledkem 490 bodů.',
          'Úkol 2. a) Jak neobvyklý je výsledek 490 mezi přijatými? Stačí to k závěru o protekci? b) Proč je σ = 50 tak '
          'malá a proč nemusí být rozdělení normální? c) Ve skupině 25 přijatých je průměr 630. Jak neobvyklý je takový '
          'průměr? d) Mezi kterými hodnotami leží prostředních 95 % jednotlivců a průměrů 25 studentů?'],
    postup=('Postup: *z*-skóry a meze počítejte po krocích ve žluté oblasti; plochu pod křivkou vrací NORM.S.DIST, '
            'kvantil 1,96 funkce NORM.S.INV. NORM.DIST a NORM.INV použijte jen jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 104, úlohy 4.7–4.9. Česká adaptace; c) a d) doplněny.',
    eqs=[dict(EQ_ZX, legend='*z*-skór jednoho výsledku *x* v normálním modelu s průměrem μ a směrodatnou odchylkou σ.'),
         dict(EQ_SE, legend='Směrodatná chyba průměru výběru *n* lidí.'),
         dict(EQ_ZM, legend='*z*-skór výběrového průměru *m*: místo σ dělíme směrodatnou chybou σ_{*m*}.'),
         dict(EQ_MID, legend='Prostředních 95 % výběrových průměrů v normálním modelu; pro jednotlivce μ ± 1,96 × σ.')],
    items=[
        ('h', 'a) Jeden student'),
        dict(id='zx', label='*z* = (*x* − μ) / σ', f=lambda g, r: '=($D$6-$D$4)/$D$5', fmt='0,000'),
        dict(id='px', label='Podíl přijatých s výsledkem *x* a nižším = NORM.S.DIST(*z*; PRAVDA)',
             f=lambda g, r: f'=NORM.S.DIST({r("zx")};PRAVDA)', fmt='0,00000'),
        ('h', 'c) Průměr skupiny'),
        dict(id='se', label='Směrodatná chyba σ_{*m*} = σ / odmocnina z *n*', f=lambda g, r: '=$D$5/ODMOCNINA($D$7)', fmt='0,000'),
        dict(id='zm', label='*z* = (*m* − μ) / σ_{*m*}', f=lambda g, r: f'=($D$8-$D$4)/{r("se")}', fmt='0,000'),
        dict(id='pm', label='Podíl skupin s průměrem *m* a nižším = NORM.S.DIST(*z*; PRAVDA)',
             f=lambda g, r: f'=NORM.S.DIST({r("zm")};PRAVDA)', fmt='0,0000'),
        ('h', 'd) Prostředních 95 %'),
        dict(id='q', label='Kvantil 1,96 = NORM.S.INV(0,975)', f=lambda g, r: '=NORM.S.INV(0,975)', fmt='0,000'),
        dict(id='li', label='Jednotlivci: dolní mez μ − 1,96 × σ', f=lambda g, r: f'=$D$4-{r("q")}*$D$5', fmt='0,0'),
        dict(id='ui', label='Jednotlivci: horní mez μ + 1,96 × σ', f=lambda g, r: f'=$D$4+{r("q")}*$D$5', fmt='0,0'),
        dict(id='lm', label='Průměry 25 studentů: dolní mez μ − 1,96 × σ_{*m*}', f=lambda g, r: f'=$D$4-{r("q")}*{r("se")}', fmt='0,0'),
        dict(id='um', label='Průměry 25 studentů: horní mez μ + 1,96 × σ_{*m*}', f=lambda g, r: f'=$D$4+{r("q")}*{r("se")}', fmt='0,0'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='px', label='NORM.DIST (NORM.DIST) pro *x* s μ a σ', f=lambda g, r: '=NORM.DIST($D$6;$D$4;$D$5;PRAVDA)', fmt='0,00000'),
        dict(check='pm', label='NORM.DIST pro *m* s μ a σ_{*m*}', f=lambda g, r: f'=NORM.DIST($D$8;$D$4;{r("se")};PRAVDA)', fmt='0,0000'),
        dict(check='lm', label='NORM.INV (NORM.INV) pro 0,025 s μ a σ_{*m*}', f=lambda g, r: f'=NORM.INV(0,025;$D$4;{r("se")})', fmt='0,0'),
    ],
    aux=[], interp=U2_INTERP,
))

U3_INTERP = (
    'a) π je podíl žen mezi lidmi s depresí v populaci, ze které případy pocházejí. H_{0}: π = 0,5; H_{1}: π ≠ 0,5 '
    '(oboustranný test, zvolený předem). Při π = 0,5 čekáme 50 žen se směrodatnou odchylkou 5; 61 žen leží 2,2 '
    'směrodatné odchylky nad očekáváním. b) *P*(*X* ≥ 61) = 0,0176. Stejně extrémní na druhé straně je 39 žen a méně, se '
    'stejnou pravděpodobností 0,0176 (rozdělení je souměrné). Oboustranná *p*-hodnota je 0,0352. c) Kritický obor tvoří '
    'počty 0 až 39 a 61 až 100. Jeho pravděpodobnost je 0,0352, ne 0,05: počet je diskrétní a přesně 0,05 nastavit nelze; '
    's hranicemi 40 a 60 by tato pravděpodobnost vzrostla na 0,057. d) Rozhodnutí testu: na hladině 0,05 zamítáme nulovou '
    'hypotézu, že ženy tvoří polovinu případů; *p*-hodnota je 0,035. Věcná interpretace: ženy tvořily 61 % případů, tedy '
    'víc než polovinu, ve směru, který odpovídá známé převaze deprese u žen. Výsledek je ale těsně pod hranicí a velikost '
    'převahy je nejistá. e) Při π = 0,75 čekáme 75 žen; 61 a méně má pravděpodobnost 0,0014, oboustranná *p*-hodnota je '
    '0,0028. Na hladině 0,05 zamítáme i nulovou hypotézu π = 0,75. Data tedy svědčí proti poměru 50 : 50 i proti 75 : 25; '
    's poměrem „dvakrát víc žen“ (π = 2/3) jsou slučitelná (*p*-hodnota přibližně 0,27). f) Případy pocházejí z praxe '
    'psychologů, ne z náhodného výběru lidí s depresí. Ženy vyhledávají odbornou pomoc častěji než muži, takže podíl žen '
    'mezi klienty může být vyšší než mezi všemi lidmi s depresí: jde o systematické zkreslení, které větší výběr '
    'neodstraní. Test navíc předpokládá nezávislé případy; případy od téhož psychologa nemusejí být nezávislé.')

SHEETS.append(dict(
    name='U3_binom_test', title='Úkol 3: Kolik žen je mezi lidmi s depresí?',
    sub='Výběr 100 případů deprese z praxe místních psychologů; 61 z nich jsou ženy.',
    in_head=['Vstup', 'Hodnota'], work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[['Počet případů *n*', 100], ['Počet žen *k*', 61], ['π podle nulové hypotézy, a) až d)', 0.5],
            ['π podle nulové hypotézy, e)', 0.75], ['Hladina významnosti α', 0.05]],
    in_fmt=[('D6:D8', '0,00')],
    text=['Deprese se u žen vyskytuje zhruba dvakrát častěji než u mužů. Studentka získala od místních psychologů 100 '
          'případů deprese; 61 z nich jsou ženy. Test je oboustranný, α = 0,05.',
          'Úkol 3. a) Zapište hypotézy pro „ženy a muži stejně často“ (π = 0,5). b) Spočítejte oboustrannou *p*-hodnotu. '
          'c) Určete kritický obor a jeho skutečnou pravděpodobnost (pravděpodobnost chyby I. druhu). d) Zapište '
          'rozhodnutí a věcnou interpretaci. e) Otestujte π = 0,75. f) Lze z těchto případů usuzovat na všechny lidi s depresí?'],
    postup=('Postup: pravděpodobnosti počítejte ve žluté tabulce K4:O104 (kombinační číslo a mocniny) a sčítáním. '
            'BINOM.DIST a BINOM.INV použijte až nakonec jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 106, úloha 4.27. Česká adaptace bez simulace.',
    eqs=[dict(EQ_BINOM, legend='*n* = počet případů, *k* = počet žen, π = podíl žen podle nulové hypotézy, *X* = počet žen ve výběru.'),
         dict(EQ_MS, legend='Střední hodnota a směrodatná odchylka počtu žen, kdyby platila nulová hypotéza.'),
         dict(EQ_PBIN, legend='Oboustranná *p*-hodnota při π = 0,5, kdy je rozdělení souměrné: oba stejně vzdálené chvosty. '
                              'Jinak dvojnásobek menšího chvostu.')],
    items=[
        ('h', 'a) Očekávání při π = 0,5'),
        dict(id='mu', label='Očekávaný počet žen μ = *n* × π', f=lambda g, r: '=$D$4*$D$6', fmt='0,0'),
        dict(id='sd', label='Směrodatná odchylka počtu σ = odmocnina z *n* × π × (1 − π)',
             f=lambda g, r: '=ODMOCNINA($D$4*$D$6*(1-$D$6))', fmt='0,000'),
        dict(id='zk', label='Vzdálenost *k* od μ v jednotkách σ', f=lambda g, r: f'=($D$5-{r("mu")})/{r("sd")}', fmt='0,00'),
        dict(id='sum', label='Součet *P*(*X* = *k*) v tabulce (má být 1)', f=lambda g, r: '=SUMA($X$4:$X$104)', fmt='0,0000'),
        ('h', 'b) Oboustranná p-hodnota při π = 0,5'),
        dict(id='up', label='*P*(*X* ≥ 61) = součet *P*(*X* = *k*) pro *k* = 61 až 100',
             f=lambda g, r: '=SUMIF($V$4:$V$104;">="&$D$5;$X$4:$X$104)', fmt='0,0000'),
        dict(id='lo', label='Stejně extrémní opačně: *P*(*X* ≤ *n* − 61) = *P*(*X* ≤ 39)',
             f=lambda g, r: '=SUMIF($V$4:$V$104;"<="&($D$4-$D$5);$X$4:$X$104)', fmt='0,0000'),
        dict(id='p2', label='*p*-hodnota = součet obou chvostů', f=lambda g, r: f'={r("up")}+{r("lo")}', fmt='0,0000'),
        ('h', 'c) Kritický obor při π = 0,5'),
        dict(id='cu', label='Horní kritická hodnota = nejmenší *k* s *P*(*X* ≥ *k*) ≤ α / 2',
             f=lambda g, r: '=$D$4+1-COUNTIF($Z$4:$Z$104;"<="&$D$8/2)', fmt='0'),
        dict(id='cl', label='Dolní kritická hodnota = *n* − horní (rozdělení je souměrné)', f=lambda g, r: f'=$D$4-{r("cu")}', fmt='0'),
        dict(id='act', label='Pravděpodobnost kritického oboru = *P*(*X* ≥ horní) + *P*(*X* ≤ dolní)',
             f=lambda g, r: f'=SUMIF($V$4:$V$104;">="&{r("cu")};$X$4:$X$104)+SUMIF($V$4:$V$104;"<="&{r("cl")};$X$4:$X$104)',
             fmt='0,0000'),
        ('h', 'e) Nulová hypotéza π = 0,75'),
        dict(id='mu2', label='Očekávaný počet žen μ = *n* × 0,75', f=lambda g, r: '=$D$4*$D$7', fmt='0,0'),
        dict(id='lo2', label='*P*(*X* ≤ 61) = součet *P*(*X* = *k*) pro *k* = 0 až 61',
             f=lambda g, r: '=SUMIF($V$4:$V$104;"<="&$D$5;$Y$4:$Y$104)', fmt='0,0000'),
        dict(id='p22', label='*p*-hodnota oboustranně = 2 × menší chvost', f=lambda g, r: f'=2*{r("lo2")}', fmt='0,0000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='up', label='1 − BINOM.DIST (BINOM.DIST)(60; *n*; 0,5; PRAVDA)', f=lambda g, r: '=1-BINOM.DIST($D$5-1;$D$4;$D$6;PRAVDA)', fmt='0,0000'),
        dict(check='lo', label='BINOM.DIST(39; *n*; 0,5; PRAVDA)', f=lambda g, r: '=BINOM.DIST($D$4-$D$5;$D$4;$D$6;PRAVDA)', fmt='0,0000'),
        dict(check='cu', label='BINOM.INV (BINOM.INV)(*n*; 0,5; 1 − α / 2) + 1', f=lambda g, r: '=BINOM.INV($D$4;$D$6;1-$D$8/2)+1', fmt='0'),
        dict(check='lo2', label='BINOM.DIST(61; *n*; 0,75; PRAVDA)', f=lambda g, r: '=BINOM.DIST($D$5;$D$4;$D$7;PRAVDA)', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h='*k*', rn=104, pre=True, f=lambda row, A, S: f'={row - 4}', fmt='0'),
        dict(h='Počet způsobů (*n* nad *k*)', rn=104, f=lambda row, A, S: f'=KOMBINACE($D$4;{A[0]}{row})', fmt='0,00E+00'),
        dict(h='*P*(*X* = *k*), π = 0,5', rn=104, f=lambda row, A, S: f'={A[1]}{row}*$D$6^{A[0]}{row}*(1-$D$6)^($D$4-{A[0]}{row})', fmt='0,0000'),
        dict(h='*P*(*X* = *k*), π = 0,75', rn=104, f=lambda row, A, S: f'={A[1]}{row}*$D$7^{A[0]}{row}*(1-$D$7)^($D$4-{A[0]}{row})', fmt='0,0000'),
        dict(h='*P*(*X* ≥ *k*), π = 0,5', rn=104, f=lambda row, A, S: f'=SUMA({A[2]}{row}:{A[2]}$104)', fmt='0,0000')])],
    interp=U3_INTERP,
))

U4_INTERP = (
    'a) μ je populační průměr sebeúcty studentů po programu. H_{0}: μ = 30; H_{1}: μ ≠ 30. b) Pro 48 studentů '
    'σ_{*m*} = 6 / √48 ≈ 0,866, *z* = (31,8 − 30) / 0,866 ≈ 2,08 a oboustranná *p*-hodnota 2 × 0,0188 ≈ 0,038. '
    'c) Kritické hodnoty jsou 30 ± 1,96 × 0,866, tedy 28,30 a 31,70 bodu. Průměr 31,8 leží těsně nad horní kritickou '
    'hodnotou. Rozhodnutí testu: na hladině 0,05 zamítáme nulovou hypotézu, že se průměr studentů po programu rovná '
    'normě 30 bodů; *p*-hodnota je 0,038. d) Věcná interpretace: průměr je o 1,8 bodu vyšší než norma, ve směru, který '
    'program sledoval. Na škále, kde se lidé typicky liší o 6 bodů, je to malý rozdíl a jeho velikost je nejistá '
    '(výsledek je blízko hranice). Zda jde o účinek programu, z této studie říci nelze: chybí srovnávací skupina bez '
    'programu i měření před programem a program mohli absolvovat studenti se sebeúctou nad průměrem už předem. e) Pro 12 '
    'studentů σ_{*m*} = 6 / √12 ≈ 1,732, *z* ≈ 1,04 a *p*-hodnota ≈ 0,299; kritické hodnoty jsou 26,61 a 33,39. Nulovou '
    'hypotézu nezamítáme. Průměr je od normy vzdálen stejně, o 1,8 bodu, ale menší skupina jej změří méně přesně; '
    'výsledek neposkytl dostatečně přesvědčivou podporu rozdílu, ale rozdíl nevylučuje. f) Jednostranná *p*-hodnota by '
    'byla 0,019 (pro 12 studentů 0,149). Přejít na jednostranný test až po výsledku nelze: směr je součástí pravidla '
    'stanoveného předem a dodatečná volba by zdvojnásobila skutečnou pravděpodobnost chyby I. druhu. Použití σ = 6 '
    'předpokládá, že se studenti po programu mezi sebou liší stejně jako populace, pro kterou vznikly normy; kdybychom σ '
    'neznali a dosadili výběrovou *s*, šlo by o jiný test (jednovýběrový *t*-test, kapitola 7).')

SHEETS.append(dict(
    name='U4_z_test', title='Úkol 4: Program na posílení sebeúcty',
    sub='Modelový příklad: škála sebeúcty s normou μ_{0} = 30 bodů a σ = 6 bodů; průměr po programu 31,8 bodu.',
    in_head=['Vstup', 'Hodnota'], work_head=['*n* = 48', '*n* = 12'], groups=['*n* = 48', '*n* = 12'],
    inputs=[['Průměr podle norem μ_{0}', 30], ['Směrodatná odchylka podle norem σ', 6], ['Počet studentů *n*', 48],
            ['Průměr po programu *m*', 31.8], ['Hladina významnosti α', 0.05], ['Menší skupina *n*, úkol e)', 12]],
    in_fmt=[('D7', '0,0'), ('D8', '0,00')],
    text=['Školní psycholožka nabídla 48 studentům prvního ročníku program na posílení sebeúcty. Škála sebeúcty má podle '
          'norem průměr 30 a směrodatnou odchylku 6 bodů. Po programu je průměr 31,8. Předem zvolila oboustranný test, '
          'α = 0,05.',
          'Úkol 4. a) Zapište hypotézy. b) Spočítejte σ_{*m*}, *z* a oboustrannou *p*-hodnotu. c) Určete kritické hodnoty '
          'a rozhodnutí. d) Zapište věcnou interpretaci. e) Co kdyby stejný průměr měla skupina 12 studentů? f) Smí po '
          'výsledku přejít na jednostranný test? Na čem stojí použití σ = 6?'],
    postup=('Postup: σ_{*m*}, *z* a kritické hodnoty počítejte po krocích ve žluté oblasti; plochu vrací NORM.S.DIST, '
            'kvantil NORM.S.INV. NORM.DIST a NORM.INV použijte jen jako kontrolu.'),
    zdroj='Zdroj: modelový příklad vytvořený pro tuto výuku.',
    eqs=[dict(EQ_SE, legend='Směrodatná chyba průměru; σ je známá směrodatná odchylka podle norem.'),
         dict(EQ_ZT, legend='Testová statistika: vzdálenost průměru *m* od hodnoty μ_{0} podle nulové hypotézy v jednotkách σ_{*m*}.'),
         dict(EQ_PZ, legend='Oboustranná *p*-hodnota; v Excelu 2 × (1 − NORM.S.DIST(|*z*|; PRAVDA)).'),
         dict(EQ_KRIT, legend='Kritické hodnoty průměru pro oboustranný test na hladině 0,05.')],
    items=[
        ('h', 'b) Testová statistika a p-hodnota'),
        dict(id='se', label='Směrodatná chyba σ_{*m*} = σ / odmocnina z *n*', f=lambda g, r: f'=$D$5/ODMOCNINA({["$D$6", "$D$9"][g]})', fmt='0,0000'),
        dict(id='dif', label='Rozdíl průměru od normy *m* − μ_{0} (v bodech)', f=lambda g, r: '=$D$7-$D$4', fmt='0,00'),
        dict(id='z', label='*z* = (*m* − μ_{0}) / σ_{*m*}', f=lambda g, r: f'={r("dif")}/{r("se")}', fmt='0,0000'),
        dict(id='tail', label='Plocha nad |*z*| = 1 − NORM.S.DIST(|*z*|; PRAVDA)', f=lambda g, r: f'=1-NORM.S.DIST(ABS({r("z")});PRAVDA)', fmt='0,0000'),
        dict(id='p2', label='*p*-hodnota oboustranně = 2 × plocha nad |*z*|', f=lambda g, r: f'=2*{r("tail")}', fmt='0,0000'),
        ('h', 'c) Kritické hodnoty průměru'),
        dict(id='q', label='Kvantil *z* pro α / 2 v každém chvostu = NORM.S.INV(1 − α / 2)', f=lambda g, r: '=NORM.S.INV(1-$D$8/2)', fmt='0,000'),
        dict(id='lo', label='Dolní kritická hodnota μ_{0} − kvantil × σ_{*m*}', f=lambda g, r: f'=$D$4-{r("q")}*{r("se")}', fmt='0,00'),
        dict(id='hi', label='Horní kritická hodnota μ_{0} + kvantil × σ_{*m*}', f=lambda g, r: f'=$D$4+{r("q")}*{r("se")}', fmt='0,00'),
        dict(id='rej', label='Zamítáme H_{0}? (1 = ano, 0 = ne): *p*-hodnota ≤ α', f=lambda g, r: f'=KDYŽ({r("p2")}<=$D$8;1;0)', fmt='0'),
        ('h', 'f) Jednostranná p-hodnota (jen pro srovnání)'),
        dict(id='p1', label='Alternativa „více než μ_{0}“: plocha nad *z*', f=lambda g, r: f'=1-NORM.S.DIST({r("z")};PRAVDA)', fmt='0,0000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='p1', label='1 − NORM.DIST (NORM.DIST)(*m*; μ_{0}; σ_{*m*}; PRAVDA)', f=lambda g, r: f'=1-NORM.DIST($D$7;$D$4;{r("se")};PRAVDA)', fmt='0,0000'),
        dict(check='hi', label='NORM.INV (NORM.INV)(1 − α / 2; μ_{0}; σ_{*m*})', f=lambda g, r: f'=NORM.INV(1-$D$8/2;$D$4;{r("se")})', fmt='0,00'),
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
    plain, spans = (text, []) if raw else parse_rich(text)
    c.Value = ("'" + plain) if plain.startswith('=') else plain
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
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Výběrové rozdělení a testování hypotéz (kapitola 6)',
             bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_cislice', 'C4:C103: 100 náhodných číslic; D4:D53: průměry 50 výběrů po 5 číslicích; E4:E5: průměr a směrodatná odchylka populace číslic',
         'Úkol 1: průměr a výběrová směrodatná odchylka obou souborů, srovnání se směrodatnou chybou σ / √5, četnosti průměrů v intervalech a graf (centrální limitní věta)'),
        ('U2_prumer', 'D4:D8: průměr a směrodatná odchylka přijatých studentů, výsledek jednoho studenta, velikost skupiny a její průměr',
         'Úkol 2: jak neobvyklý je jeden výsledek a jak neobvyklý průměr skupiny; prostředních 95 % jednotlivců a průměrů'),
        ('U3_binom_test', 'D4:D8: počet případů, počet žen, podíl podle dvou nulových hypotéz, hladina významnosti',
         'Úkol 3: oboustranný binomický test 61 žen ze 100 pro π = 0,5 a pro π = 0,75, kritický obor, rozhodnutí a věcná interpretace'),
        ('U4_z_test', 'D4:D9: norma (μ_{0}, σ), velikost skupiny, průměr skupiny, hladina významnosti, menší skupina',
         'Úkol 4: oboustranný *z*-test průměru proti normě, kritické hodnoty, rozhodnutí a věcná interpretace, vliv velikosti výběru'),
    ]
    for i, row in enumerate(rows):
        r = 5 + i
        for c, t in zip('ABC', row):
            textcell(sh, f'{c}{r}', t)
        sh.Rows(r).RowHeight = row_height(row, (22, 44, 70))
    textcell(sh, 'A10', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', None, 'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice a s vysvětlením symbolů. Řešení po krocích ukazuje, jak do nich dosadit.'),
        ('Žluté buňky (sloupce G až I)', YELLOW, 'Pracovní oblast pro vlastní výpočty, vyplňte ji dříve, než se podíváte na řešení. Výpočet je rozdělen na malé kroky: každý žlutý řádek je jeden mezivýsledek se stejným číslem, popiskem a řádkem jako v řešení po krocích, takže chybu snadno najdete.'),
        ('Žluté tabulky (sloupce K až O)', YELLOW, 'Pracovní tabulky pro výpočty po jednotlivých hodnotách a kategoriích: odchylky a jejich čtverce a četnosti průměrů v intervalech (U1), binomické rozdělení (U3). Mají stejný tvar jako hotové pomocné tabulky v řešení; předvyplněné jsou jen popisky intervalů a hodnoty *k*.'),
        ('Modrý blok „Řešení po krocích“', SOL, 'Výpočet rozepsaný základními operacemi: počty, součty, průměry, odchylky a jejich čtverce, podíly, odmocniny, kombinační číslo (KOMBINACE) a mocniny. Plochu pod normální křivkou a její kvantil základními operacemi spočítat nelze; tyto kroky dělají funkce NORM.S.DIST a NORM.S.INV.'),
        ('Světle modré pomocné tabulky', HELP, 'Hotové pomocné tabulky stojí v bloku řešení vpravo, za sloupcem „Shoda s kroky“.'),
        ('Zelené řádky', CHECK, 'Kontrola přímou funkcí Excelu (s anglickým názvem), například PRŮMĚR, SMODCH.VÝBĚR.S, BINOM.DIST, BINOM.INV, NORM.DIST nebo NORM.INV. Sloupec „Shoda s kroky“ ukazuje, zda funkce vrací totéž co výpočet po krocích.'),
        ('Konvence', None, 'České názvy funkcí, desetinná čárka, středník mezi argumenty. Značení učebnice: výběrový průměr *m*, výběrová směrodatná odchylka *s*, populační parametry μ, σ a π, směrodatná chyba průměru σ_{*m*}, hodnota podle nulové hypotézy μ_{0}, nulová a alternativní hypotéza H_{0} a H_{1}. Mezivýpočty nezaokrouhlujte; pravděpodobnosti uvádějte na tři desetinná místa, velmi malé na čtyři. Funkce jsou dostupné v Excelu 2016 a novějším.'),
    ]
    for i, (a, color, b) in enumerate(legend):
        r = 11 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
        if color: fill(sh.Range(f'A{r}'), color)
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    textcell(sh, 'A19', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        f'Úlohy U1 až U3 jsou českou adaptací úloh z učebnice: {SRC}',
        'U1: úlohy 7.1–7.3 (s. 221–222), číslice a průměry převzaty beze změny; Howell uvádí směrodatnou odchylku '
        'populace tiskovou chybou „.2.7“, pro stejně pravděpodobné číslice 0 až 9 je σ = odmocnina z 8,25 ≈ 2,872. '
        'U2: úlohy 4.7–4.9 (s. 104), test GRE nahrazen obecným přijímacím testem se stejnou škálou; průměr skupiny 25 '
        'studentů doplněn pro tuto výuku. U3: úloha 4.27 (s. 106), simulace nahrazena přesným binomickým výpočtem.',
        'U4: modelový příklad vytvořený pro tuto výuku (nejde o skutečná data ani o normy skutečné škály).',
        'Data k výkladu kapitoly 6 jsou ve studentském sešitu kapitoly (data/kapitola_06.xlsx); tento sešit k prezentaci jej nenahrazuje.',
    ]
    for i, t in enumerate(origin):
        r = 20 + i
        sh.Range(f'A{r}:C{r}').Merge(); textcell(sh, f'A{r}', t)
        sh.Rows(r).RowHeight = row_height((t,), (136,))


def build_task(xl, sh, spec):
    G = len(spec['groups'])
    VC = ['R', 'S'][:G]
    FCOL = shift(VC[-1], 1); CCOL = shift(FCOL, 1)
    AUX = [shift(CCOL, 2 + k) for k in range(5)]
    has_aux = bool(spec['aux'])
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
    ncol = len(inp[0])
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
    if r - 2 > 80:
        raise RuntimeError(f'{spec["name"]}: equations end on row {r - 2}')
    # steps: assign rows
    rows, r = {}, 4
    placed = []
    for it in spec['items']:
        placed.append((it, r))
        if isinstance(it, dict) and 'id' in it:
            rows[it['id']] = r
        r += 1
    end = r - 1
    S = {k: [f'${c}${v}' for c in VC] for k, v in rows.items()}
    n = 0
    for it, row in placed:
        if isinstance(it, tuple):
            kind, text = it
            for a in ([f'Q{row}'] if kind == 'hc' else [f'Q{row}', f'G{row}']):
                textcell(sh, a, text.replace('p-hodnota', '*p*-hodnota'), bold=True, color=BLUE, wrap=False)
            continue
        ref = lambda g: (lambda i: S[i][g])
        check = 'check' in it
        if check:
            label = f'Kontrola: {it["label"]}'
        else:
            n += 1; label = f'{n}. {it["label"]}'
            textcell(sh, f'G{row}', label)
            w = sh.Range(f'H{row}:{"HI"[G - 1]}{row}'); fill(w, YELLOW); w.NumberFormat = it['fmt']
        textcell(sh, f'Q{row}', label)
        for g, c in enumerate(VC):
            cell = sh.Range(f'{c}{row}')
            cell.FormulaLocal = it['f'](g, ref(g))
            fill(cell, CHECK if check else SOL); cell.NumberFormat = it['fmt']
        textcell(sh, f'{FCOL}{row}', it['f'](0, ref(0)).replace('$', '').replace('=', '= ', 1), wrap=False, raw=True)
        if check:
            cmp = [f'ABS({c}{row}-{S[it["check"]][g]})<0,000001' for g, c in enumerate(VC)]
            cond = f'A({";".join(cmp)})' if G > 1 else cmp[0]
            s = sh.Range(f'{CCOL}{row}'); s.FormulaLocal = f'=KDYŽ({cond};"ano";"ne")'
            fill(s, CHECK); s.HorizontalAlignment = -4108
    # helper tables (finished in AUX, empty yellow copy in WORK_T)
    hist_range = None
    for t in spec['aux']:
        off = t.get('offset', 0)
        acols = [AUX[off + k] for k in range(len(t['cols']))]
        wcols = [WORK_T[off + k] for k in range(len(t['cols']))]
        for k, col in enumerate(t['cols']):
            head(sh, f'{wcols[k]}{t["title_row"]}', col['h'], INK)
            head(sh, f'{acols[k]}{t["title_row"]}', col['h'], BLUE)
            r1, rn = t['r1'], col['rn']
            for cols, work in ((acols, False), (wcols, True)):
                rng = sh.Range(f'{cols[k]}{r1}:{cols[k]}{rn}')
                rng.NumberFormat = col['fmt']
                if 'values' in col:
                    rng.Value = [[v] for v in col['values']]
                    fill(rng, WHITE if work else HELP)
                elif work and not col.get('pre'):
                    fill(rng, YELLOW)
                else:
                    rng.FormulaLocal = [[col['f'](rr, cols, S)] for rr in range(r1, rn + 1)]
                    fill(rng, WHITE if work else HELP)
        if t.get('total'):
            rt = t['cols'][0]['rn'] + 1
            for cols, work in ((acols, False), (wcols, True)):
                lab = sh.Range(f'{cols[0]}{rt}'); lab.Value = 'Celkem'; lab.Font.Bold = True
                tot = sh.Range(f'{cols[1]}{rt}'); tot.NumberFormat = '0'; tot.Font.Bold = True
                if work:
                    fill(lab, WHITE); fill(tot, YELLOW)
                else:
                    tot.FormulaLocal = f'=SUMA({cols[1]}{t["r1"]}:{cols[1]}{rt - 1})'
                    fill(lab, HELP); fill(tot, HELP)
            hist_range = (f'{acols[0]}{t["r1"]}:{acols[0]}{rt - 1}', f'{acols[1]}{t["r1"]}:{acols[1]}{rt - 1}')
    # interpretation
    r = end + 2
    head(sh, f'Q{r}', 'Postup a interpretace', BLUE); sh.Range(f'Q{r}:{FCOL}{r}').Merge()
    per_line = 1.05 * (60 + 13 * G + 50)
    nrows = math.ceil(len(plain(spec['interp'])) / per_line) + 2
    sh.Range(f'Q{r + 1}:{FCOL}{r + nrows}').Merge()
    textcell(sh, f'Q{r + 1}', spec['interp'])
    sh.Rows(f'4:{LAST_ROW}').RowHeight = 18  # writing rich text may autofit single rows
    for t in spec['aux']:
        if t['title_row'] > 3:
            sh.Rows(t['title_row']).RowHeight = 32
    if 'chart' in spec:
        add_chart(sh, spec['chart'], hist_range, r + nrows + 2)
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


def add_chart(sh, ch, ranges, top_row):
    left = sh.Range(f'Q{top_row}').Left; top = sh.Range(f'Q{top_row}').Top
    shp = sh.Shapes.AddChart2(201, 51, left, top, 470, 280)
    shp.Name = ch['title']; shp.AlternativeText = ch['alt']
    c = shp.Chart
    while c.SeriesCollection().Count > 0:
        c.SeriesCollection(1).Delete()
    s = c.SeriesCollection().NewSeries()
    s.Name = ch['ytitle']
    s.Values = sh.Range(ranges[1]); s.XValues = sh.Range(ranges[0])
    s.Format.Fill.ForeColor.RGB = bgr(BLUE); s.Format.Line.Visible = True; s.Format.Line.ForeColor.RGB = bgr(WHITE)
    s.HasDataLabels = True
    c.ChartGroups(1).GapWidth = 0
    c.HasTitle = True; c.ChartTitle.Text = ch['title']
    c.HasLegend = False
    ax = c.Axes(2); ax.MinimumScale = 0; ax.HasTitle = True; ax.AxisTitle.Text = ch['ytitle']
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
        eq_layout = {}
        for sh, spec in zip(sheets, SHEETS):
            eq_layout[spec['name']] = build_task(xl, sh, spec)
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
            sp = sps[0]
            choice = re.sub(r'<xdr:txBody>.*?</xdr:txBody>', lambda _: BODY.format(math_paras(e['lines'])), sp, flags=re.S)
            alt = ('<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
                   '<mc:Choice xmlns:a14="http://schemas.microsoft.com/office/drawing/2010/main" Requires="a14">'
                   f'{choice}</mc:Choice><mc:Fallback>{sp}</mc:Fallback></mc:AlternateContent>')
            dx = dx.replace(sp, alt, 1)
            total += 1
        files[dpart] = dx.encode('utf-8')
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(infos[n], data)
    return total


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
            info = {'checks': [], 'values': {}, 'yellow_nonempty': 0, 'yellow': 0, 'equations': []}
            for s in sh.Shapes:
                if s.HasChart:
                    charts += 1; continue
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
    print(f'Chapter 6 exercise workbook: {rep["equations"]} equations, {rep["charts"]} chart(s), '
          f'{sum(len(i["checks"]) for i in rep["sheets"].values())} checks "ano", '
          f'{sum(i["yellow"] for i in rep["sheets"].values())} empty yellow cells -> {os.path.relpath(TARGET, ROOT)}')
