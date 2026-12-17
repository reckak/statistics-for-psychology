# Companion workbook for the chapter 2 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_02/kapitola_02_cetnosti_a_rozdeleni_cviceni.xlsx
#
# Layout follows the exercise workbooks of chapters 9 and 10 (Prehled sheet, then one sheet per task): title and
# task, "Potřebné vztahy" with equations in column A; inputs from column C (here the same 72-row exercise data on every
# sheet, C3:I75); a yellow work area (K labels, L:Q values) whose numbered rows mirror the step-by-step solution
# (S labels, T:Y values, Z formula text); "Kontrola funkcí Excelu" rows with direct Excel functions at the end of the
# solution (green, column AA "Shoda s kroky"); "Postup a interpretace" below. Unlike chapters 9 and 10 the results
# here are mostly frequency tables, so tables stand in the step column, and solution charts follow from column AC.
# Equations are native Excel equations (OMML in drawing text boxes) with alternative text.
#
# Build: desktop Excel for Windows in its own hidden instance (pywin32 COM), Czech formulas through FormulaLocal.
# pywin32 calls Excel with the user locale, so number formats are written in Czech notation ('0,000', '0,0%');
# chart tick labels use NumberFormatLocal for the same reason.
# Steps: Excel builds stage1.xlsx in tmp/ -> equations are injected into the package (stdlib zipfile) -> a second
# hidden Excel instance recalculates, verifies equations, formula errors and empty yellow cells, writes the values
# of all solution cells to JSON (for the independent check) and saves the final file; only then is the target
# replaced. The target is not touched when any step fails.
#
# Run from the project root (Windows, desktop Excel with Czech formula names, Python 3 with pywin32):
#   py scripts/kapitola_02-prezentace-cviceni.py
# Sleep intervals: more than 3.5 to 4.5 h inclusive ... more than 8.5 to 9.5 h inclusive, midpoints 4-9 h (the
# author's solution, chosen by the author on 2026-12-17).
import argparse, json, math, os, re, shutil, sys, zipfile
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_02/kapitola_02_cetnosti_a_rozdeleni_cviceni.xlsx')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter02-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

# ---------------------------------------------------------------------------------------------------------------
# Data: 72 fictitious participants (unchanged from the former kapitola_02_cvicna_data.xlsx, sheet Data, A2:G73).
# id, podminka, gender, spanek_h, odpocatost, slova, poznamka; None = empty cell (missing value).
DATA = [
    ('S01', 'ticho', 'nebinární', 7.7, 2, 10, None),
    ('S02', 'hluk', 'muž', 6.0, None, 9, 'odpočatost neuvedena'),
    ('S03', 'ticho', 'žena', 7.8, 2, 11, None),
    ('S04', 'ticho', 'žena', 6.0, 3, 8, None),
    ('S05', 'hluk', 'muž', 6.7, 2, 10, None),
    ('S06', 'ticho', 'muž', 8.8, 2, 11, None),
    ('S07', 'hluk', 'žena', None, 3, 9, 'spánek neuveden'),
    ('S08', 'ticho', 'žena', 5.0, 4, 7, None),
    ('S09', 'ticho', 'žena', 9.0, 4, 5, None),
    ('S10', 'hluk', 'muž', None, 2, 10, 'spánek neuveden'),
    ('S11', 'ticho', 'žena', 7.7, 4, 6, None),
    ('S12', 'hluk', 'žena', 7.0, 3, 11, None),
    ('S13', 'hluk', 'žena', 7.2, 1, 8, None),
    ('S14', 'hluk', 'žena', 6.2, 1, 5, None),
    ('S15', 'ticho', 'nebinární', 7.0, 4, 7, None),
    ('S16', 'ticho', 'žena', 6.0, 3, 7, None),
    ('S17', 'ticho', 'žena', 9.2, 3, 7, None),
    ('S18', 'ticho', 'muž', 8.2, 4, 6, None),
    ('S19', 'hluk', 'nebinární', 6.2, 3, 3, None),
    ('S20', 'ticho', 'žena', 8.0, 1, 6, None),
    ('S21', 'hluk', 'muž', 6.5, 2, None, 'výsledek nedostupný při chybě záznamu'),
    ('S22', 'hluk', 'žena', None, 3, 9, 'spánek neuveden'),
    ('S23', 'ticho', 'žena', 7.2, 3, 12, None),
    ('S24', 'ticho', 'žena', 7.5, 2, 9, None),
    ('S25', 'hluk', 'muž', 7.8, 2, 7, None),
    ('S26', 'ticho', 'muž', None, 4, 9, 'spánek neuveden'),
    ('S27', 'ticho', 'žena', 7.8, 3, 4, None),
    ('S28', 'ticho', 'žena', 5.7, 3, 10, None),
    ('S29', 'ticho', 'žena', None, 2, 8, 'spánek neuveden'),
    ('S30', 'hluk', 'muž', None, 3, 9, 'spánek neuveden'),
    ('S31', 'ticho', 'muž', 6.5, 3, 5, None),
    ('S32', 'ticho', 'muž', 7.0, 3, 4, None),
    ('S33', 'hluk', 'muž', 5.2, 1, 6, None),
    ('S34', 'ticho', 'muž', 8.8, 2, 7, None),
    ('S35', 'ticho', 'nebinární', 6.7, 3, None, 'výsledek nedostupný při chybě záznamu'),
    ('S36', 'hluk', 'žena', 6.8, 4, 7, None),
    ('S37', 'ticho', None, 7.0, 2, 7, 'gender neuveden'),
    ('S38', 'hluk', 'žena', 4.2, 3, 5, None),
    ('S39', 'ticho', 'muž', 8.0, 3, 9, None),
    ('S40', 'ticho', 'žena', 6.2, 3, 8, None),
    ('S41', 'hluk', None, 6.0, 3, 4, 'gender neuveden'),
    ('S42', 'ticho', 'nebinární', 4.0, 3, 8, None),
    ('S43', 'ticho', 'žena', 5.5, 3, 2, None),
    ('S44', 'ticho', 'muž', None, 3, 7, 'spánek neuveden'),
    ('S45', 'ticho', 'žena', 6.8, 1, 9, None),
    ('S46', 'ticho', 'žena', 5.2, 4, 3, None),
    ('S47', 'ticho', 'muž', 8.7, 2, 10, None),
    ('S48', 'hluk', 'muž', 5.7, 2, 2, None),
    ('S49', 'ticho', 'žena', 8.5, 3, 8, None),
    ('S50', 'hluk', 'muž', 7.5, 3, None, 'výsledek nedostupný při chybě záznamu'),
    ('S51', 'ticho', 'muž', None, None, 10, 'spánek neuveden; odpočatost neuvedena'),
    ('S52', 'hluk', 'žena', 8.2, 2, 7, None),
    ('S53', 'ticho', None, 7.2, 2, 7, 'gender neuveden'),
    ('S54', 'ticho', 'žena', 7.2, 2, 8, None),
    ('S55', 'hluk', 'muž', 8.0, 2, 12, None),
    ('S56', 'hluk', 'nebinární', 7.0, 1, 10, None),
    ('S57', 'hluk', 'žena', 5.5, None, 8, 'odpočatost neuvedena'),
    ('S58', 'ticho', 'muž', 7.8, 4, 8, None),
    ('S59', 'ticho', 'muž', 7.7, 3, 8, None),
    ('S60', 'ticho', 'muž', 8.2, 1, 0, None),
    ('S61', 'hluk', 'nebinární', 7.7, 2, 8, None),
    ('S62', 'ticho', 'žena', 8.5, 4, 8, None),
    ('S63', 'ticho', 'žena', 7.5, 4, 5, None),
    ('S64', 'ticho', 'nebinární', 8.7, 3, 6, None),
    ('S65', 'hluk', 'žena', 9.0, 4, 6, None),
    ('S66', 'ticho', 'žena', 6.2, 3, 9, None),
    ('S67', 'hluk', 'muž', 5.0, 4, None, 'výsledek nedostupný při chybě záznamu'),
    ('S68', 'hluk', 'muž', 6.5, 3, 0, None),
    ('S69', 'hluk', 'žena', 4.0, 2, 8, None),
    ('S70', 'ticho', 'žena', 6.5, 4, 6, None),
    ('S71', 'ticho', 'žena', 7.5, 3, None, 'výsledek nedostupný při chybě záznamu'),
    ('S72', 'hluk', 'nebinární', 7.2, 2, 8, None),
]
assert len(DATA) == 72
D_HEAD = ['id', 'podminka', 'gender', 'spanek_h', 'odpocatost', 'slova', 'poznamka']
D_COLS = 'CDEFGHI'
R0, R1 = 4, 75  # data rows
COL = {n: c for n, c in zip(D_HEAD, D_COLS)}


def rng(var):
    c = COL[var]
    return f'${c}${R0}:${c}${R1}'


# Sleep intervals (lower, upper, include lower limit)
INTERVALS = [(3.5 + k, 4.5 + k, False) for k in range(6)]
INT_TEXT = ('Intervaly mají šířku 1 hodina: více než 3,5 až 4,5 hodiny včetně, více než 4,5 až 5,5 hodiny včetně '
            'atd. až více než 8,5 až 9,5 hodiny včetně. Dolní mez do intervalu nepatří, horní ano, stejně jako '
            'v kapitole. Intervaly začínají pod nejnižším platným údajem, takže žádná hodnota nevypadne.')


def num_cs(x):
    s = f'{x:.1f}'.replace('.', ',')
    return s[:-2] if s.endswith(',0') else s


INT_LABEL = [f'{num_cs(d)}–{num_cs(h)}' for d, h, _ in INTERVALS]

# ---------------------------------------------------------------------------------------------------------------
INK, BLUE, YELLOW, SOL, CHECK, GREY, WHITE, HEADGREY = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'E2EFDA', '576574', 'FFFFFF', 'EEF2F3'
C_TICHO, C_HLUK, C_ALL = '176A83', 'B16A26', '92ADB1'


def bgr(hexrgb):
    r, g, b = int(hexrgb[0:2], 16), int(hexrgb[2:4], 16), int(hexrgb[4:6], 16)
    return r + 256 * g + 65536 * b


WCOL, WVAL = 'K', 'LMNOPQ'    # work area: label column, value columns
SCOL, SVAL = 'S', 'TUVWXY'    # solution: label column, value columns
FCOL, CCOL = 'Z', 'AA'        # formula text, check result
CHART_COL = 'AC'
OFFSET = {s: w for s, w in zip(SCOL + SVAL, WCOL + WVAL)}
SOURCE = 'Zdroj: vlastní modelová data pro tuto výuku (72 fiktivních účastníků), nejde o skutečnou studii.'
POSTUP = ('Postup: počítejte po krocích ve žluté oblasti. Každý žlutý řádek či tabulka je jeden mezivýsledek; stejný '
          'řádek řešení po krocích ukazuje jeho hodnotu. Funkce ze zelených řádků „Kontrola funkcí Excelu“ použijte '
          'až jako kontrolu.')

# ---------------------------------------------------------------------------------------------------------------
# Equations (OMML). Notation of the textbook: f_j, p_j, n, f_kum,j, p_kum,j; sums over categories j = 1..k.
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
def SUB(e, s): return f'<m:sSub><m:sSubPr>{CTRL}</m:sSubPr><m:e>{e}</m:e><m:sub>{s}</m:sub></m:sSub>'
def SUM(lo, hi, e): return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{CTRL}</m:naryPr>'
                            f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{e}</m:e></m:nary>')


FJ, PJ, F1 = SUB(R('f'), R('j')), SUB(R('p'), R('j')), SUB(R('f'), M('1'))
FKUM, PKUM = SUB(R('f'), M('kum') + M(',') + R('j')), SUB(R('p'), M('kum') + M(',') + R('j'))
SUMJ = lambda e: SUM(R('j') + M('=1'), R('k'), e)
EQ_P = dict(lines=[PJ + N(' = ') + F(FJ, R('n'))], rows=3, alt='p_j = f_j / n')
EQ_PCT = dict(lines=[N('procenta = 100 · ') + PJ], rows=2, alt='procenta = 100 · p_j')
EQ_SUMF = dict(lines=[SUMJ(FJ) + N(' = ') + R('n')], rows=3, alt='součet f_j pro j od 1 do k = n')
EQ_SUMP = dict(lines=[SUMJ(PJ) + N(' = 1')], rows=3, alt='součet p_j pro j od 1 do k = 1')
EQ_MID = dict(lines=[N('střed = dolní mez + ') + F(N('horní mez − dolní mez'), M('2'))], rows=3,
              alt='střed = dolní mez + (horní mez − dolní mez) / 2')
EQ_FKUM = dict(lines=[FKUM + N(' = ') + F1 + N(' + ⋯ + ') + FJ], rows=2, alt='f_kum,j = f_1 + … + f_j')
EQ_PKUM = dict(lines=[PKUM + N(' = ') + F(FKUM, R('n'))], rows=3, alt='p_kum,j = f_kum,j / n')

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications. Items: ('h', text) heading; ('step', dict) scalar step; ('table', dict) table.
# Formulas are functions of a context X (addresses in the solution block) and return Czech FormulaLocal strings.
f_ = lambda x: x  # readability


def cnt(var, cond=None, crit=None):
    parts = [f'{rng(var)};{crit}'] if crit is not None else []
    if cond:
        parts.append(f'{rng("podminka")};"{cond}"')
    return f'COUNTIFS({";".join(parts)})'


SHEETS = []

# --- U1: experimental condition
SHEETS.append(dict(
    name='U1_podminka', title='Úkol 1: Kolik účastníků se učilo v tichu a kolik při hluku?',
    sub='Data C4:I75 jsou na všech listech stejná; zde pracujete se sloupcem D (podminka).',
    text=['Oblast C4:I75 obsahuje 72 účastníků cvičné studie, jeden řádek = jeden účastník. Proměnná podminka '
          '(sloupec D) udává, zda se účastník učil seznam slov v tichu, nebo při hluku. U podmínky žádný údaj nechybí.',
          'Úkol 1. a) Určete absolutní četnosti obou podmínek. b) Určete počet všech účastníků n jako součet četností. '
          'c) Vypočítejte relativní četnosti (podíly na 3 desetinná místa) a procenta (na 1 desetinné místo). '
          'd) Vytvořte sloupcový graf absolutních četností podmínek. e) Jsou skupiny stejně velké? Co z toho plyne '
          'pro porovnávání dalších proměnných mezi podmínkami?'],
    eqs=[dict(EQ_P, legend='*f*_{*j*} = absolutní četnost kategorie *j*, *n* = počet zahrnutých případů, *p*_{*j*} = relativní '
                           'četnost (podíl) kategorie *j*.'),
         dict(EQ_PCT, legend='Procenta vyjadřují podíl v setinách celku. V Excelu stačí podílu nastavit procentní formát.'),
         dict(EQ_SUMF, legend='Součet četností přes všech *k* kategorií je *n* (zde *k* = 2), pokud každý případ patří '
                              'právě do jedné kategorie.')],
    items=[
        ('h', 'a)–c) Četnosti, podíly a procenta'),
        ('table', dict(id='t', head=['Podmínka', '*f*', '*p*', '%'], fmts=['0', '0,000', '0,0%'],
                       rows=[('ticho', [lambda X: f'={cnt("podminka", crit=X.lab())}', lambda X: f'={X.c(0)}/{X.t("t", "Celkem", 0)}', lambda X: f'={X.c(1)}']),
                             ('hluk', [lambda X: f'={cnt("podminka", crit=X.lab())}', lambda X: f'={X.c(0)}/{X.t("t", "Celkem", 0)}', lambda X: f'={X.c(1)}']),
                             ('Celkem', [lambda X: f'=SUMA({X.col_range("t", 0, ["ticho", "hluk"])})', lambda X: f'={X.c(0)}/{X.t("t", "Celkem", 0)}', lambda X: f'={X.c(1)}'])])),
    ],
    checks=[('POČET2 (COUNTA)(id) = *n*', lambda X: f'=POČET2({rng("id")})', lambda X: X.t('t', 'Celkem', 0)),
            ('SUMA (SUM)(*p* ticho; *p* hluk) = 1', lambda X: f'=SUMA({X.col_range("t", 1, ["ticho", "hluk"])})', lambda X: '1')],
    interp=('a) V tichu se učilo 44 účastníků, při hluku 28. b) *n* = 44 + 28 = 72; funkce POČET2 vrací také 72 '
            'záznamů. c) Relativní četnosti jsou 44 / 72 = 0,611 (61,1 %) a 28 / 72 = 0,389 (38,9 %), jejich součet '
            'je 1. d) Sloupcový graf má dva sloupce, 44 a 28, a osu četností od nuly. e) Skupiny nejsou stejně velké. '
            'Když budeme porovnávat další proměnné mezi podmínkami, porovnáme proto relativní četnosti a u každé '
            'skupiny uvedeme počet případů, z něhož jsou spočítány.'),
    charts=[dict(kind='bar', title='Experimentální podmínka', ytitle='Absolutní četnost', xtitle=None,
                 cats=('t', ['ticho', 'hluk']), series=[('Absolutní četnost', 't', 0, C_TICHO)], legend=False,
                 alt='Sloupcový graf absolutních četností podmínek: ticho 44, hluk 28.')],
))

# --- U2: gender identity, missing values and two bases of percentages
GEN = ['žena', 'muž', 'nebinární']
SHEETS.append(dict(
    name='U2_gender', title='Úkol 2: Genderová identita a dva základy procent',
    sub='Data C4:I75 jsou na všech listech stejná; zde pracujete se sloupcem E (gender).',
    text=['Proměnná gender (sloupec E) zachycuje genderovou identitu uvedenou před úlohou: žena, muž, nebo '
          'nebinární. Prázdná buňka znamená chybějící údaj (neuvedeno); důvod uvádí sloupec I.',
          'Úkol 2. a) Určete absolutní četnosti tří kategorií a počet chybějících údajů. b) Určete počet všech '
          'účastníků a počet platných údajů. c) Vypočítejte relativní četnosti ze všech účastníků a z platných '
          'údajů. d) Vytvořte sloupcový graf relativních četností ze všech účastníků včetně kategorie neuvedeno. '
          'e) Jakou část souboru tvoří ženy? Odpovězte pro oba základy a vysvětlete, proč se výsledky liší.'],
    eqs=[dict(EQ_P, legend='*p*_{*j*} = *f*_{*j*} / *n*; *n* je buď počet všech účastníků, nebo počet platných údajů. Vždy uveďte, '
                           'z jakého celku podíl počítáte.'),
         dict(EQ_SUMF, legend='Se všemi účastníky je kategorie „neuvedeno“ jednou z *k* kategorií; bez ní se '
                              'četnosti sečtou na počet platných údajů.')],
    items=[
        ('h', 'a)–c) Četnosti a podíly ze dvou základů'),
        ('table', dict(id='t', head=['Genderová identita', '*f*', '*p* ze všech', '*p* z platných'], fmts=['0', '0,000', '0,000'],
                       rows=[(g, [lambda X: f'={cnt("gender", crit=X.lab())}',
                                  lambda X: f'={X.c(0)}/{X.t("t", "Celkem (všichni)", 0)}',
                                  lambda X: f'={X.c(0)}/{X.t("t", "Platné údaje", 0)}']) for g in GEN] + [
                             ('neuvedeno', [lambda X: f'={cnt("gender", crit=chr(34) * 2)}',
                                            lambda X: f'={X.c(0)}/{X.t("t", "Celkem (všichni)", 0)}', None]),
                             ('Celkem (všichni)', [lambda X: f'=SUMA({X.col_range("t", 0, GEN + ["neuvedeno"])})',
                                                   lambda X: f'={X.c(0)}/{X.t("t", "Celkem (všichni)", 0)}', None]),
                             ('Platné údaje', [lambda X: f'=SUMA({X.col_range("t", 0, GEN)})',
                                               lambda X: f'={X.c(0)}/{X.t("t", "Celkem (všichni)", 0)}',
                                               lambda X: f'={X.c(0)}/{X.t("t", "Platné údaje", 0)}'])])),
    ],
    checks=[('POČET2 (COUNTA)(id) = počet všech účastníků', lambda X: f'=POČET2({rng("id")})', lambda X: X.t('t', 'Celkem (všichni)', 0)),
            ('POČET2 (COUNTA)(gender) = platné údaje', lambda X: f'=POČET2({rng("gender")})', lambda X: X.t('t', 'Platné údaje', 0)),
            ('SUMA (SUM)(*p* z platných) = 1', lambda X: f'=SUMA({X.col_range("t", 2, GEN)})', lambda X: '1')],
    interp=('a) Žena 35, muž 25, nebinární 9; genderovou identitu neuvedli 3 účastníci. b) Všech účastníků je 72, '
            'platných údajů 72 − 3 = 69. c) Ze všech účastníků: žena 0,486, muž 0,347, nebinární 0,125, neuvedeno '
            '0,042; z platných údajů: žena 0,507, muž 0,362, nebinární 0,130. Nezaokrouhlené podíly se v obou '
            'případech sečtou na 1. d) Graf má čtyři sloupce včetně kategorie neuvedeno, takže chybějící údaje '
            'zůstávají vidět. e) Ženy tvoří 35 ze 72 všech účastníků (0,486; 48,6 %), ale 35 z 69 platných údajů '
            '(0,507; 50,7 %). Oba výsledky jsou správné, odpovídají však na jiné otázky: první popisuje všechny '
            'účastníky včetně tří, o nichž údaj nemáme, druhý jen ty, kteří odpověděli. Proto vždy uvádíme základ '
            'procent i počet chybějících údajů.'),
    charts=[dict(kind='bar', title='Genderová identita', ytitle='Relativní četnost (ze všech)', xtitle=None,
                 cats=('t', GEN + ['neuvedeno']), series=[('Relativní četnost ze všech', 't', 1, C_TICHO)],
                 legend=False, yfmt='0,00',
                 alt='Sloupcový graf relativních četností genderové identity ze všech 72 účastníků: žena 0,486, '
                     'muž 0,347, nebinární 0,125, neuvedeno 0,042.')],
))

# --- U3: sleep in class intervals, by condition
IKEYS = [f'i{k}' for k in range(len(INTERVALS))]


def int_count(X, k, cond):
    d_ref, h_ref = X.c(0), X.c(1)
    lo = '">="' if INTERVALS[k][2] else '">"'
    parts = [f'{rng("spanek_h")};{lo}&{d_ref}', f'{rng("spanek_h")};"<="&{h_ref}', f'{rng("podminka")};"{cond}"']
    return f'=COUNTIFS({";".join(parts)})'


SHEETS.append(dict(
    name='U3_spanek', title='Úkol 3: Délka spánku v intervalech a v obou podmínkách',
    sub='Data C4:I75 jsou na všech listech stejná; zde pracujete se sloupci D (podminka) a F (spanek_h).',
    text=['Proměnná spanek_h (sloupec F) je odhad délky spánku předchozí noci v hodinách, zaznamenaný na desetiny. '
          'Prázdná buňka znamená chybějící údaj. ' + INT_TEXT,
          'Úkol 3. a) Zjistěte nejmenší a největší platný údaj a ověřte, že je intervaly pokrývají. b) Určete středy '
          'intervalů. c) Určete absolutní četnosti intervalů v tichu, při hluku a celkem a počty platných údajů. '
          'd) Vypočítejte relativní četnosti v obou podmínkách a celkem. e) Vytvořte histogram všech platných údajů '
          'a do jednoho grafu polygony relativních četností obou podmínek. f) Porovnejte rozdělení spánku v obou '
          'skupinách. Proč porovnáváme relativní, a ne absolutní četnosti?'],
    eqs=[dict(EQ_MID, legend='Střed leží stejně daleko od obou mezí; nezávisí na tom, která mez do intervalu patří.'),
         dict(EQ_P, legend='*f*_{*j*} = četnost intervalu *j* v dané skupině, *n* = počet platných údajů v téže skupině.')],
    items=[
        ('h', 'a) Rozsah platných údajů'),
        ('step', dict(id='min', label='Nejmenší platný údaj (h): MIN', f=lambda X: f'=MIN({rng("spanek_h")})', fmt='0,0')),
        ('step', dict(id='max', label='Největší platný údaj (h): MAX', f=lambda X: f'=MAX({rng("spanek_h")})', fmt='0,0')),
        ('h', 'b)–c) Meze, středy a absolutní četnosti'),
        ('table', dict(id='t', head=['Interval (h)', 'dolní mez', 'horní mez', 'střed', '*f* ticho', '*f* hluk', '*f* celkem'],
                       fmts=['0,0', '0,0', '0,0', '0', '0', '0'],
                       rows=[(lab, [('pre', d), ('pre', h), lambda X: f'={X.c(0)}+({X.c(1)}-{X.c(0)})/2',
                                    (lambda k: lambda X: int_count(X, k, 'ticho'))(k),
                                    (lambda k: lambda X: int_count(X, k, 'hluk'))(k),
                                    lambda X: f'={X.c(3)}+{X.c(4)}'])
                             for k, ((d, h, _), lab) in enumerate(zip(INTERVALS, INT_LABEL))] + [
                             ('Platné údaje', [None, None, None,
                                               lambda X: f'=SUMA({X.col_range("t", 3, INT_LABEL)})',
                                               lambda X: f'=SUMA({X.col_range("t", 4, INT_LABEL)})',
                                               lambda X: f'=SUMA({X.col_range("t", 5, INT_LABEL)})'])])),
        ('h', 'd) Relativní četnosti'),
        ('table', dict(id='p', head=['Interval (h)', '*p* ticho', '*p* hluk', '*p* celkem'], fmts=['0,000', '0,000', '0,000'],
                       rows=[(lab, [(lambda lab, j: lambda X: f'={X.t("t", lab, 3 + j)}/{X.t("t", "Platné údaje", 3 + j)}')(lab, j)
                                    for j in range(3)]) for lab in INT_LABEL])),
    ],
    checks=[('POČET (COUNT)(spanek_h) = platné údaje celkem', lambda X: f'=POČET({rng("spanek_h")})',
             lambda X: X.t('t', 'Platné údaje', 5)),
            ('COUNTIFS (COUNTIFS)(podminka; "ticho"; spanek_h; "<>")',
             lambda X: f'=COUNTIFS({rng("podminka")};"ticho";{rng("spanek_h")};"<>")', lambda X: X.t('t', 'Platné údaje', 3)),
            ('SUMA (SUM)(*p* ticho) = 1', lambda X: f'=SUMA({X.col_range("p", 0, INT_LABEL)})', lambda X: '1'),
            ('SUMA (SUM)(*p* hluk) = 1', lambda X: f'=SUMA({X.col_range("p", 1, INT_LABEL)})', lambda X: '1')],
    interp=None,  # filled below from the interval choice
    charts=[dict(kind='hist', title='Délka spánku (všechny platné údaje)', ytitle='Absolutní četnost',
                 xtitle='Interval délky spánku (h)', cats=('t', INT_LABEL), series=[('f celkem', 't', 5, C_TICHO)],
                 legend=False, alt=None),
            dict(kind='line', title='Délka spánku podle podmínky', ytitle='Relativní četnost',
                 xtitle='Interval délky spánku (h)', cats=('p', INT_LABEL),
                 series=[('ticho', 'p', 0, C_TICHO), ('hluk', 'p', 1, C_HLUK)], legend=True, yfmt='0,00', alt=None)],
))

# --- U4: words recalled 0-12, by condition
WK = [str(k) for k in range(13)]
SHEETS.append(dict(
    name='U4_slova', title='Úkol 4: Počet vybavených slov v tichu a při hluku',
    sub='Data C4:I75 jsou na všech listech stejná; zde pracujete se sloupci D (podminka) a H (slova).',
    text=['Proměnná slova (sloupec H) je počet různých správně vybavených slov z 12, tedy celé číslo 0 až 12. '
          'Prázdná buňka znamená, že výsledek není k dispozici; nula je platný výsledek.',
          'Úkol 4. a) Určete absolutní četnosti všech možných výsledků 0 až 12 v tichu, při hluku a celkem, včetně '
          'výsledků s nulovou četností. b) Určete počty platných výsledků. c) Vypočítejte relativní četnosti '
          'v obou podmínkách a celkem. d) Vytvořte histogram absolutních četností všech platných výsledků (každý '
          'možný výsledek tvoří vlastní interval šířky 1) a do jednoho grafu polygony relativních četností obou podmínek. e) Porovnejte rozdělení výsledků '
          'v obou podmínkách. Proč nestačí porovnat absolutní četnosti?'],
    eqs=[dict(EQ_P, legend='*j* = možný výsledek (0 až 12 slov), *f*_{*j*} = jeho četnost v dané skupině, *n* = počet '
                           'platných výsledků v téže skupině.'),
         dict(EQ_SUMP, legend='Součet relativních četností všech *k* = 13 možných výsledků je v každé skupině 1.')],
    items=[
        ('h', 'a)–c) Četnosti a relativní četnosti podle podmínky'),
        ('table', dict(id='t', head=['Počet slov', '*f* ticho', '*f* hluk', '*f* celkem', '*p* ticho', '*p* hluk', '*p* celkem'],
                       fmts=['0', '0', '0', '0,000', '0,000', '0,000'], numlabels=True,
                       rows=[(w, [lambda X: f'={cnt("slova", "ticho", X.lab())}', lambda X: f'={cnt("slova", "hluk", X.lab())}',
                                  lambda X: f'={X.c(0)}+{X.c(1)}'] +
                              [(lambda j: lambda X: f'={X.c(j)}/{X.t("t", "Platné výsledky", j)}')(j) for j in range(3)])
                             for w in WK] + [
                             ('Platné výsledky', [(lambda j: lambda X: f'=SUMA({X.col_range("t", j, WK)})')(j) for j in range(3)]
                              + [None, None, None])])),
    ],
    checks=[('POČET (COUNT)(slova) = platné výsledky celkem', lambda X: f'=POČET({rng("slova")})', lambda X: X.t('t', 'Platné výsledky', 2)),
            ('COUNTIFS (COUNTIFS)(podminka; "hluk"; slova; "<>")',
             lambda X: f'=COUNTIFS({rng("podminka")};"hluk";{rng("slova")};"<>")', lambda X: X.t('t', 'Platné výsledky', 1)),
            ('SUMA (SUM)(*p* ticho) = 1', lambda X: f'=SUMA({X.col_range("t", 3, WK)})', lambda X: '1'),
            ('SUMA (SUM)(*p* hluk) = 1', lambda X: f'=SUMA({X.col_range("t", 4, WK)})', lambda X: '1')],
    interp=('a) Nejčastějším výsledkem je v obou podmínkách 8 slov (ticho 9, hluk 5). Výsledek 1 slovo nemá nikdo, '
            'v tabulce je proto s nulovou četností; nula slov u dvou účastníků je platný výsledek, ne chybějící údaj. '
            'b) Platných výsledků je 67 (ticho 42, hluk 25), pět chybí. c) Relativní četnost 8 slov je 9 / 42 = 0,214 '
            'v tichu a 5 / 25 = 0,200 při hluku; relativní četnosti každé skupiny se sečtou na 1. d) Histogram má '
            '13 sousedících sloupců, jeden pro každý možný výsledek; polygony obou podmínek leží v jednom grafu. '
            'e) V obou podmínkách leží většina výsledků mezi 6 a 10 slovy a polygony se překrývají, výrazný rozdíl '
            'mezi podmínkami nevidíme. Absolutní četnosti by byly v tichu vyšší už jen proto, že v tichu je více '
            'platných výsledků (42 proti 25). Jde o popis fiktivních dat, nikoli o doklad účinku hluku.'),
    charts=[dict(kind='hist', title='Počet vybavených slov (všechny platné výsledky)', ytitle='Absolutní četnost',
                 xtitle='Počet vybavených slov', cats=('t', WK), series=[('f celkem', 't', 2, C_TICHO)], legend=False,
                 alt='Histogram absolutních četností 67 platných výsledků 0 až 12 slov; nejvyšší sloupec u 8 slov '
                     '(14), u 1 slova nulová četnost.'),
            dict(kind='line', title='Počet vybavených slov podle podmínky', ytitle='Relativní četnost',
                 xtitle='Počet vybavených slov', cats=('t', WK), series=[('ticho', 't', 3, C_TICHO), ('hluk', 't', 4, C_HLUK)],
                 legend=True, yfmt='0,00',
                 alt='Polygony relativních četností počtu vybavených slov v tichu a při hluku; oba mají vrchol u 8 slov '
                     'a většinu výsledků mezi 6 a 10 slovy.')],
))

# --- U5: restedness by condition, cumulative frequencies
OK = ['vůbec', 'trochu', 'dost', 'zcela']
SHEETS.append(dict(
    name='U5_odpocatost', title='Úkol 5: Odpočatost před úlohou a kumulativní četnosti',
    sub='Data C4:I75 jsou na všech listech stejná; zde pracujete se sloupci D (podminka) a G (odpocatost).',
    text=['Proměnná odpocatost (sloupec G) je odpověď před úlohou na otázku, jak odpočatě se účastník cítí: '
          '1 = vůbec, 2 = trochu, 3 = dost, 4 = zcela. Kategorie mají přirozené pořadí. Prázdná buňka znamená '
          'chybějící údaj.',
          'Úkol 5. a) Určete absolutní četnosti kategorií v tichu, při hluku a celkem a počty chybějících a platných '
          'údajů. b) Vypočítejte relativní četnosti z platných údajů. c) Vypočítejte kumulativní absolutní '
          'a relativní četnosti. d) Vytvořte sloupcový graf absolutních četností všech odpovědí včetně neuvedeno '
          'a skupinový sloupcový graf relativních četností obou podmínek. e) Jaká část účastníků se v každé '
          'podmínce cítila nejvýše trochu odpočatá? Proč má kumulace smysl u odpočatosti, ale ne u genderové identity?'],
    eqs=[dict(EQ_P, legend='*f*_{*j*} = četnost odpovědi *j* v dané skupině, *n* = počet platných údajů v téže skupině.'),
         dict(EQ_FKUM, legend='Kumulativní četnost: součet četností od první kategorie (vůbec) po kategorii *j* včetně.'),
         dict(EQ_PKUM, legend='Kumulativní relativní četnost; „kum“ v indexu jen připomíná kumulaci.')],
    items=[
        ('h', 'a) Absolutní četnosti'),
        ('table', dict(id='t', head=['Odpověď', 'kód', '*f* ticho', '*f* hluk', '*f* celkem'], fmts=['0', '0', '0', '0'],
                       rows=[(o, [('pre', k + 1), lambda X: f'={cnt("odpocatost", "ticho", X.c(0))}',
                                  lambda X: f'={cnt("odpocatost", "hluk", X.c(0))}', lambda X: f'={X.c(1)}+{X.c(2)}'])
                             for k, o in enumerate(OK)] + [
                             ('neuvedeno', [None, lambda X: f'={cnt("odpocatost", "ticho", chr(34) * 2)}',
                                            lambda X: f'={cnt("odpocatost", "hluk", chr(34) * 2)}', lambda X: f'={X.c(1)}+{X.c(2)}']),
                             ('Celkem (všichni)', [None] + [(lambda j: lambda X: f'=SUMA({X.col_range("t", j, OK + ["neuvedeno"])})')(j) for j in (1, 2, 3)]),
                             ('Platné údaje', [None] + [(lambda j: lambda X: f'=SUMA({X.col_range("t", j, OK)})')(j) for j in (1, 2, 3)])])),
        ('h', 'b) Relativní četnosti z platných údajů'),
        ('table', dict(id='p', head=['Odpověď', '*p* ticho', '*p* hluk', '*p* celkem'], fmts=['0,000', '0,000', '0,000'],
                       rows=[(o, [(lambda o, j: lambda X: f'={X.t("t", o, 1 + j)}/{X.t("t", "Platné údaje", 1 + j)}')(o, j)
                                  for j in range(3)]) for o in OK])),
        ('h', 'c) Kumulativní četnosti'),
        ('table', dict(id='k', head=['Odpověď', '*f*_{kum} ticho', '*f*_{kum} hluk', '*f*_{kum} celkem', '*p*_{kum} ticho', '*p*_{kum} hluk', '*p*_{kum} celkem'],
                       fmts=['0', '0', '0', '0,000', '0,000', '0,000'], formula_row=1,
                       rows=[(o, [(lambda o, j: lambda X: (f'={X.t("t", o, 1 + j)}' if o == OK[0] else
                                                           f'={X.above(j)}+{X.t("t", o, 1 + j)}'))(o, j) for j in range(3)] +
                              [(lambda j: lambda X: f'={X.c(j)}/{X.t("t", "Platné údaje", 1 + j)}')(j) for j in range(3)])
                             for o in OK])),
    ],
    checks=[('POČET (COUNT)(odpocatost) = platné údaje celkem', lambda X: f'=POČET({rng("odpocatost")})', lambda X: X.t('t', 'Platné údaje', 3)),
            ('COUNTIFS (COUNTIFS)(odpocatost; "<=2") = *f*_{kum} celkem',
             lambda X: f'=COUNTIFS({rng("odpocatost")};"<=2")', lambda X: X.t('k', 'trochu', 2)),
            ('SUMA (SUM)(*p* ticho) = 1', lambda X: f'=SUMA({X.col_range("p", 0, OK)})', lambda X: '1'),
            ('SUMA (SUM)(*p* hluk) = 1', lambda X: f'=SUMA({X.col_range("p", 1, OK)})', lambda X: '1')],
    interp=('a) Odpovědi vůbec, trochu, dost a zcela mají v tichu četnosti 3, 10, 19 a 11, při hluku 4, 10, 9 a 3. '
            'Odpočatost neuvedli 3 účastníci (ticho 1, hluk 2); platných údajů je 69 (ticho 43, hluk 26). b) Z platných '
            'údajů převažuje v tichu odpověď dost (19 / 43 = 0,442), při hluku trochu (10 / 26 = 0,385). '
            'c) Kumulativní četnosti jsou v tichu 3, 13, 32 a 43, při hluku 4, 14, 23 a 26; poslední kumulativní '
            'četnost se rovná počtu platných údajů a poslední kumulativní relativní četnost je 1. d) První graf '
            'ukazuje i kategorii neuvedeno; ve skupinovém grafu relativních četností lze obě podmínky porovnat i přes '
            'různý počet platných údajů. e) Nejvýše trochu odpočatých bylo v tichu 13 ze 43 (0,302; 30,2 %), při '
            'hluku 14 z 26 (0,538; 53,8 %), celkem 27 z 69 (0,391; 39,1 %). Skupina učící se při hluku tedy byla už '
            'před úlohou méně odpočatá; jde o rozdíl ve výchozím složení skupin, nikoli o účinek hluku, protože '
            'odpočatost byla zaznamenána před podmínkou. Kumulace má smysl, protože odpovědi mají přirozené pořadí; '
            'u genderové identity by výsledek závisel na libovolně zvoleném pořadí kategorií.'),
    charts=[dict(kind='bar', title='Odpočatost (všichni účastníci)', ytitle='Absolutní četnost', xtitle=None,
                 cats=('t', OK + ['neuvedeno']), series=[('f celkem', 't', 3, C_TICHO)], legend=False,
                 alt='Sloupcový graf absolutních četností odpočatosti všech 72 účastníků: vůbec 7, trochu 20, dost 28, '
                     'zcela 14, neuvedeno 3.'),
            dict(kind='bar', title='Odpočatost podle podmínky', ytitle='Relativní četnost', xtitle=None,
                 cats=('p', OK), series=[('ticho', 'p', 0, C_TICHO), ('hluk', 'p', 1, C_HLUK)], legend=True, yfmt='0,00',
                 alt='Skupinový sloupcový graf relativních četností odpočatosti z platných údajů: v tichu převažuje '
                     'dost (0,442), při hluku trochu (0,385).'),
            dict(kind='bar_by_group', title='Složení skupin podle odpočatosti', ytitle='Relativní četnost', xtitle=None,
                 table='p', keys=OK, cols=[0, 1], col_names=['ticho', 'hluk'],
                 colors=['C9DFE6', '92ADB1', '176A83', '142A3B'], legend=True, yfmt='0,00',
                 alt='Skupinový sloupcový graf: pro ticho a hluk vedle sebe relativní četnosti odpovědí vůbec, trochu, '
                     'dost a zcela.')],
))


# ---------------------------------------------------------------------------------------------------------------
def independent():
    """Pure-Python results used both for the interpretation of U3 and for the independent check."""
    res = {}
    valid = lambda i, cond=None: [r for r in DATA if r[i] is not None and (cond is None or r[1] == cond)]
    sp = {c: [r[3] for r in valid(3, c)] for c in ('ticho', 'hluk')}
    sp[None] = sp['ticho'] + sp['hluk']

    def inint(x, k):
        d, h, incl = INTERVALS[k]
        return (x >= d if incl else x > d) and x <= h
    res['U3'] = {c: [sum(inint(x, k) for x in sp[c]) for k in range(len(INTERVALS))] for c in sp}
    res['U3_n'] = {c: len(sp[c]) for c in sp}
    res['U3_minmax'] = (min(sp[None]), max(sp[None]))
    return res


IND = independent()


def u3_interp():
    f, n = IND['U3'], IND['U3_n']
    p = {c: [x / n[c] for x in f[c]] for c in ('ticho', 'hluk')}
    def top(c):
        m = max(p[c]); ks = [k for k in range(len(INTERVALS)) if abs(p[c][k] - m) < 1e-12]
        return ' a '.join(INT_LABEL[k] for k in ks), m
    (tt, tm), (ht, hm) = top('ticho'), top('hluk')
    cs = lambda x: f'{x:.3f}'.replace('.', ',')
    lo, hi = IND['U3_minmax']
    lo, hi = (f'{x:.1f}'.replace('.', ',') for x in (lo, hi))
    mids = ', '.join(num_cs((d + h) / 2) for d, h, _ in INTERVALS)
    return (f'a) Nejkratší uvedený spánek je {lo} h a nejdelší {hi} h, takže intervaly od více než '
            f'{num_cs(INTERVALS[0][0])} do {num_cs(INTERVALS[-1][1])} h včetně pokrývají všechny platné údaje. '
            f'b) Středy intervalů jsou {mids} h. c) Platných údajů je {n[None]} (ticho {n["ticho"]}, hluk '
            f'{n["hluk"]}), {72 - n[None]} chybí; součet četností intervalů je {n[None]}. d) V tichu je nejčetnější '
            f'interval {tt} h ({cs(tm)}), při hluku {ht} h ({'oba ' if ' a ' in ht else ''}{cs(hm)}). e) Histogram má sousedící sloupce bez '
            f'mezer; polygony obou podmínek v jednom grafu ukazují rozdělení při hluku posunuté ke kratšímu spánku. '
            f'f) Účastníci ve skupině s hlukem tedy uváděli spíše kratší spánek. Jde o rozdíl ve výchozím složení '
            f'skupin, nikoli o účinek hluku: spánek předcházel podmínce. Porovnání absolutních četností by zkreslil '
            f'rozdílný počet platných údajů v obou skupinách ({n["ticho"]} a {n["hluk"]}).')


SHEETS[2]['interp'] = u3_interp()
SHEETS[2]['charts'][0]['alt'] = ('Histogram absolutních četností všech platných údajů o spánku v intervalech '
                                 + '; '.join(f'{l} h: {v}' for l, v in zip(INT_LABEL, IND['U3'][None])) + '.')
SHEETS[2]['charts'][1]['alt'] = ('Polygony relativních četností délky spánku v tichu a při hluku nad intervaly '
                                 + ', '.join(INT_LABEL) + ' h; skupina s hlukem má rozdělení posunuté ke kratšímu spánku.')


# ---------------------------------------------------------------------------------------------------------------
# Layout: assign rows to items in the solution block (rows mirror the work area).
class Layout:
    def __init__(self, items, start=5):
        self.rows, self.tables, self.place = {}, {}, []
        r = start
        n = 0
        for kind, spec in items:
            if kind == 'h':
                if self.place and self.place[-1][0] == 'step':
                    r += 1
                self.place.append((kind, spec, r)); r += 1
            elif kind == 'step':
                n += 1
                self.rows[spec['id']] = r; self.place.append((kind, dict(spec, num=n), r)); r += 1
            else:
                n += 1
                keys = [k for k, _ in spec['rows']]
                self.tables[spec['id']] = dict(head=r, rows={k: r + 1 + i for i, k in enumerate(keys)})
                self.place.append((kind, dict(spec, num=n), r)); r += 2 + len(keys)
        self.end = r


class Ctx:
    def __init__(self, lay, row=None, table=None, label=None):
        self.L, self.row, self.table, self.label = lay, row, table, label

    def lab(self):
        return f'${SCOL}{self.row}'

    def c(self, k):
        return f'{SVAL[k]}{self.row}'

    def above(self, k):
        return f'{SVAL[k]}{self.row - 1}'

    def t(self, tid, key, k):
        return f'${SVAL[k]}${self.L.tables[tid]["rows"][key]}'

    def s(self, sid):
        return f'${SVAL[0]}${self.L.rows[sid]}'

    def col_range(self, tid, k, keys):
        rows = [self.L.tables[tid]['rows'][x] for x in keys]
        assert rows == list(range(rows[0], rows[0] + len(rows))), 'non-contiguous range'
        return f'{SVAL[k]}{rows[0]}:{SVAL[k]}{rows[-1]}'


def col_letter(n):
    s = ''
    while n:
        n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s


def plain_formula(f):
    return f.replace('$', '').replace('=', '= ', 1) if f.startswith('=') else f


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
            sh = wb.Worksheets.Add(None, wb.Worksheets(wb.Worksheets.Count)); sh.Name = spec['name']  # (Before, After)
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


def fill(r, color):
    r.Interior.Color = bgr(color)


def parse_rich(markup):
    """'*f*_{*j*}' -> ('fj', [(start, length, italic, subscript)]); * toggles italic, _{...} is a subscript."""
    out, runs, italic, depth, i = [], [], False, 0, 0
    while i < len(markup):
        if markup.startswith('_{', i):
            depth += 1; i += 2; continue
        ch = markup[i]
        if ch == '}' and depth:
            depth -= 1
        elif ch == '*':
            italic = not italic
        else:
            out.append(ch); runs.append((italic, depth > 0))
        i += 1
    spans, k = [], 0
    while k < len(runs):
        m = k
        while m < len(runs) and runs[m] == runs[k]:
            m += 1
        if runs[k] != (False, False):
            spans.append((k + 1, m - k) + runs[k])
        k = m
    return ''.join(out), spans


def put_text(c, text):
    plain, spans = parse_rich(text)
    c.Value = ("'" + plain) if plain.startswith('=') else plain
    for start, length, italic, sub in spans:
        f = c.GetCharacters(start, length).Font
        if italic: f.Italic = True
        if sub: f.Subscript = True


def head(sh, addr, text, color=INK):
    c = sh.Range(addr)
    fill(c, color); c.Font.Bold = True; c.Font.Color = bgr(WHITE); c.WrapText = True; c.VerticalAlignment = -4108
    put_text(c, text)


def textcell(sh, addr, text, bold=False, color=None, italic=False, size=None, wrap=True):
    c = sh.Range(addr)
    c.WrapText = wrap; c.VerticalAlignment = -4160
    if bold: c.Font.Bold = True
    if italic: c.Font.Italic = True
    if color: c.Font.Color = bgr(color)
    if size: c.Font.Size = size
    put_text(c, text)


def block(sh, r, text, color=None, italic=False, per_line=56):
    n = math.ceil(len(text) / per_line) + 1
    sh.Range(f'A{r}:A{r + n - 1}').Merge()
    textcell(sh, f'A{r}', text, color=color, italic=italic)
    return r + n + 1


def row_height(texts, widths):
    """Row height (pt) for wrapped texts in columns of the given widths (Aptos Narrow 11: ~1.15 characters per
    width unit, 15 pt per line, 4 pt padding); at least 18 pt."""
    lines = max(math.ceil(len(parse_rich(t)[0]) / (w * 1.15)) for t, w in zip(texts, widths))
    return max(18, 15 * lines + 4)


def build_prehled(sh):
    sh.Activate(); xlw = sh.Application.ActiveWindow; xlw.DisplayGridlines = False
    for c, w in zip('ABC', (22, 44, 70)):
        sh.Columns(c).ColumnWidth = w
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Četnosti, rozdělení dat a jejich zobrazení (kapitola 2)',
             bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_podminka', 'C4:I75, sloupec D: podmínka (ticho, hluk)', 'Úkol 1: absolutní a relativní četnosti a procenta podmínek, kontrola součtem, sloupcový graf'),
        ('U2_gender', 'C4:I75, sloupec E: genderová identita', 'Úkol 2: chybějící údaje, relativní četnosti ze všech účastníků a z platných údajů, sloupcový graf'),
        ('U3_spanek', 'C4:I75, sloupce D a F: podmínka a délka spánku', 'Úkol 3: intervalové třídění, středy intervalů, četnosti podle podmínky, histogram a polygony'),
        ('U4_slova', 'C4:I75, sloupce D a H: podmínka a počet slov', 'Úkol 4: četnosti výsledků 0 až 12 podle podmínky, relativní četnosti, sloupcový graf a polygony'),
        ('U5_odpocatost', 'C4:I75, sloupce D a G: podmínka a odpočatost', 'Úkol 5: četnosti uspořádaných kategorií, kumulativní četnosti, sloupcové grafy'),
    ]
    sh.Range('A5:C9').Value = rows
    sh.Range('A5:C9').WrapText = True; sh.Range('A5:C9').VerticalAlignment = -4160
    for i, row in enumerate(rows):
        sh.Rows(5 + i).RowHeight = row_height(row, (22, 44, 70))
    textcell(sh, 'A11', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', 'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice a s vysvětlením symbolů. Řešení po krocích ukazuje, jak do nich dosadit.'),
        ('Žluté buňky a tabulky (sloupce K až Q)', 'Pracovní oblast pro vlastní výpočty, vyplňte ji dříve, než se podíváte na řešení. Výpočet je rozdělen na malé kroky: každý žlutý řádek či tabulka je jeden mezivýsledek se stejným číslem, popiskem a řádkem jako v řešení po krocích, takže chybu snadno najdete. Popisky kategorií a zadané meze intervalů jsou předvyplněné. Grafy vytvořte pod svými tabulkami.'),
        ('Modrý blok „Řešení po krocích“', 'Hotové výpočty vzorci Excelu ve sloupcích S až Y: četnosti funkcí COUNTIFS, součty funkcí SUMA, podíly dělením, kumulace postupným sčítáním. Sloupec Z ukazuje použitý vzorec bez znaků $, u tabulky pro jeden řádek.'),
        ('Zelené řádky', 'Kontrola přímou funkcí Excelu (s anglickým názvem), například POČET2 (COUNTA), která počítá neprázdné buňky, nebo POČET (COUNT), která počítá čísla. Sloupec AA „Shoda s kroky“ ukazuje, zda funkce vrací totéž co výpočet po krocích.'),
        ('Grafy řešení (od sloupce AC)', 'Hotové grafy k úkolu; sloupcové grafy a histogramy mají osu četností od nuly.'),
        ('Konvence', 'České názvy funkcí, desetinná čárka, středník mezi argumenty. Absolutní četnosti jako celá čísla, podíly na 3 desetinná místa, procenta na 1 desetinné místo; mezivýpočty nezaokrouhlujte. Procenta získáte procentním formátem podílu, stem už nenásobte. Značení učebnice: *f*_{*j*} = absolutní četnost kategorie *j*, *p*_{*j*} = relativní četnost, *n* = počet zahrnutých případů, *k* = počet kategorií, *f*_{kum} a *p*_{kum} = kumulativní absolutní a relativní četnost. Funkce MIN a MAX vracejí nejmenší a největší číselnou hodnotu oblasti.'),
    ]
    for i, (a, b) in enumerate(legend):
        r = 12 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
    fill(sh.Range('A13'), YELLOW); fill(sh.Range('A14'), SOL); fill(sh.Range('A15'), CHECK)
    for i, (a, b) in enumerate(legend):
        sh.Rows(12 + i).RowHeight = row_height((a, b), (22, 114))
    textcell(sh, 'A19', 'Data (stejná na všech listech, oblast C3:I75)', bold=True, color=BLUE, wrap=False)
    for a, t in zip(('A20', 'B20'), ('Proměnná', 'Popis')):
        head(sh, a, t)
    sh.Range('B20:C20').Merge()
    vars_ = [
        ('id', 'Textový identifikátor S01 až S72. Nominální označení účastníka, nikoli pořadí výkonu. Jeden řádek = jeden účastník při jedné návštěvě.'),
        ('podminka', 'Experimentální podmínka při učení: ticho, nebo hluk. Nominální nezávislá proměnná; údaj nechybí u nikoho.'),
        ('gender', 'Genderová identita uvedená před úlohou: žena, muž, nebo nebinární. Nominální proměnná bez přirozeného pořadí. Prázdná buňka = neuvedeno.'),
        ('spanek_h', 'Odhad délky spánku předchozí noci v hodinách, zaznamenaný na desetiny. Spojitá veličina zaznamenaná s omezenou přesností. Prázdná buňka = neuvedeno.'),
        ('odpocatost', 'Odpověď před úlohou: 1 = vůbec, 2 = trochu, 3 = dost, 4 = zcela. Ordinální proměnná. Prázdná buňka = neuvedeno.'),
        ('slova', 'Počet různých správně vybavených slov z 12; celé číslo 0 až 12. Diskrétní proměnná; nula je platný výsledek. Prázdná buňka = výsledek není k dispozici.'),
        ('poznamka', 'Důvod chybění údaje; prázdná buňka = žádný ze čtyř měřených údajů nechybí. Nejde o další měřenou proměnnou.'),
    ]
    for i, (a, b) in enumerate(vars_):
        r = 21 + i
        sh.Range(f'A{r}').Value = a; sh.Range(f'B{r}').Value = b; sh.Range(f'B{r}:C{r}').Merge()
        sh.Range(f'A{r}:C{r}').WrapText = True; sh.Range(f'A{r}:C{r}').VerticalAlignment = -4160
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    textcell(sh, 'A29', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        'Fiktivní studie: před úlohou účastník uvedl genderovou identitu, odhad délky spánku předchozí noci a aktuální odpočatost. Potom se jednu minutu učil seznam 12 slov v tichu, nebo při stejné zvukové nahrávce hluku, a následovala minuta vybavování v tichu. Seznam slov, instrukce i čas jsou pro obě skupiny stejné.',
        'Data byla záměrně sestavena pro výuku (72 fiktivních účastníků); nejde o výsledky skutečné studie. Okrajové četnosti a chybění byly zvoleny didakticky a hodnoty uvnitř skupin promíchány. Data nedokládají randomizaci, skutečný účinek hluku ani realistické vztahy mezi proměnnými.',
        'Spánek, odpočatost a genderová identita byly zaznamenány před podmínkou. Jejich porovnání mezi skupinami popisuje výchozí složení skupin; rozdíly nemohou být následkem pozdějšího hluku.',
        'Pokud úloha neurčí jinak, počítejte podíly z platných údajů dané proměnné v příslušné skupině a zvlášť uveďte počet chybějících údajů. ' + INT_TEXT,
        'Data k výkladu kapitoly 2 jsou ve studentském sešitu kapitoly (data/kapitola_02.xlsx); tento sešit k prezentaci jej nenahrazuje.',
    ]
    for i, t in enumerate(origin):
        r = 30 + i
        sh.Range(f'A{r}').Value = t; sh.Range(f'A{r}:C{r}').Merge()
        sh.Range(f'A{r}').WrapText = True; sh.Range(f'A{r}').VerticalAlignment = -4160
        sh.Rows(r).RowHeight = row_height((t,), (136,))


def build_task(xl, sh, spec):
    lay = Layout(spec['items'])
    sh.Activate()
    widths = {'A': 54, 'B': 2, 'C': 12, 'D': 12, 'E': 12, 'F': 12, 'G': 12, 'H': 12, 'I': 34, 'J': 2, 'K': 60,
              'R': 2, 'S': 60, 'Z': 50, 'AA': 13, 'AB': 2}
    for c in WVAL + SVAL:
        widths[c] = 13
    for c, w in widths.items():
        sh.Columns(c).ColumnWidth = w
    sh.Rows('4:140').RowHeight = 18
    textcell(sh, 'A1', spec['title'], bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', spec['sub'], color=GREY, wrap=False)
    head(sh, 'A3', 'Zadání')
    for c, h in zip(D_COLS, D_HEAD):
        head(sh, f'{c}3', h)
    head(sh, 'K3', 'Pracovní oblast'); head(sh, 'L3', 'Výsledek')
    for c in WVAL[1:]:
        head(sh, f'{c}3', '')
    head(sh, 'S3', 'Řešení po krocích', BLUE); head(sh, 'T3', 'Výsledek', BLUE)
    for c in SVAL[1:]:
        head(sh, f'{c}3', '', BLUE)
    head(sh, 'Z3', 'Vzorec pro sloupce T až Y (u tabulky jeden řádek)', BLUE); head(sh, 'AA3', 'Shoda s kroky', BLUE)
    sh.Rows(3).RowHeight = 32
    # data
    vals = [[v for v in row] for row in DATA]
    sh.Range(f'C{R0}:I{R1}').Value = vals
    sh.Range(f'F{R0}:F{R1}').NumberFormat = '0,0'
    sh.Range(f'I{R0}:I{R1}').WrapText = False
    sh.Range(f'I{R0}:I{R1}').Font.Color = bgr(GREY)
    # task text
    r = 4
    for t in spec['text']:
        r = block(sh, r, t)
    r = block(sh, r, POSTUP, italic=True)
    r = block(sh, r, SOURCE, color=GREY)
    head(sh, f'A{r}', 'Potřebné vztahy', BLUE)
    eqs = []
    r += 1
    for e in spec['eqs']:
        legend_rows = max(1, math.ceil(len(e['legend']) / 58))
        eqs.append(dict(e, eqRow=r, legendRow=r + e['rows'], legendRows=legend_rows))
        sh.Range(f'A{r + e["rows"]}:A{r + e["rows"] + legend_rows - 1}').Merge()
        textcell(sh, f'A{r + e["rows"]}', e['legend'], color=GREY)
        r += e['rows'] + legend_rows + 1
    if r > R1 + 1:
        raise RuntimeError(f'{spec["name"]}: column A ends on row {r}')
    # work area and solution
    for kind, it, row in lay.place:
        if kind == 'h':
            for a in (f'{WCOL}{row}', f'{SCOL}{row}'):
                textcell(sh, a, it, bold=True, color=BLUE, wrap=False)
        elif kind == 'step':
            label = f'{it["num"]}. {it["label"]}'
            textcell(sh, f'{WCOL}{row}', label); textcell(sh, f'{SCOL}{row}', label)
            w = sh.Range(f'{WVAL[0]}{row}'); fill(w, YELLOW); w.NumberFormat = it['fmt']
            f = it['f'](Ctx(lay, row))
            c = sh.Range(f'{SVAL[0]}{row}'); c.FormulaLocal = f; fill(c, SOL); c.NumberFormat = it['fmt']
            textcell(sh, f'{FCOL}{row}', plain_formula(f), wrap=False)
        else:
            heads = it['head']; ncol = len(heads) - 1
            # header rows (work INK, solution BLUE)
            for col, color in ((WCOL + WVAL, INK), (SCOL + SVAL, BLUE)):
                for k, h in enumerate(heads):
                    head(sh, f'{col[k]}{row}', h if k else f'{it["num"]}. {h}', color)
            first_formulas = [None] * ncol
            for i, (key, cells) in enumerate(it['rows']):
                rr = row + 1 + i
                for colset in (WCOL, SCOL):
                    lc = sh.Range(f'{colset}{rr}')
                    if it.get('numlabels'):
                        lc.NumberFormat = '@'
                    lc.Value = key; lc.HorizontalAlignment = -4131
                    fill(lc, WHITE)
                    if key.startswith(('Celkem', 'Platné')):
                        lc.Font.Bold = True
                ctx = Ctx(lay, rr)
                for k, cell in enumerate(cells):
                    wc, scell = sh.Range(f'{WVAL[k]}{rr}'), sh.Range(f'{SVAL[k]}{rr}')
                    if cell is None:
                        continue
                    if isinstance(cell, tuple) and cell[0] == 'pre':
                        for c_ in (wc, scell):
                            c_.Value = cell[1]; c_.NumberFormat = it['fmts'][k]
                        fill(wc, WHITE); fill(scell, WHITE)
                        continue
                    f = cell(ctx)
                    scell.FormulaLocal = f; fill(scell, SOL); scell.NumberFormat = it['fmts'][k]
                    fill(wc, YELLOW); wc.NumberFormat = it['fmts'][k]
                    if first_formulas[k] is None or i == it.get('formula_row', 0):
                        first_formulas[k] = f
                # percent column: % format for headers named '%'
            for k, h in enumerate(heads[1:]):
                if h == '%':
                    sh.Range(f'{SVAL[k]}{row + 1}:{SVAL[k]}{row + len(it["rows"])}').NumberFormat = '0,0%'
                    sh.Range(f'{WVAL[k]}{row + 1}:{WVAL[k]}{row + len(it["rows"])}').NumberFormat = '0,0%'
            texts = [f'{h}: {plain_formula(f)}' for h, f in zip(heads[1:], first_formulas) if f]
            nrows = len(it['rows'])
            per = math.ceil(len(texts) / nrows)
            for i in range(nrows):
                chunk = texts[i * per:(i + 1) * per]
                if chunk:
                    textcell(sh, f'{FCOL}{row + 1 + i}', '   |   '.join(chunk), wrap=False)
    # checks
    r = lay.end  # the layout already ends with a blank row after the last table
    textcell(sh, f'{SCOL}{r}', 'Kontrola funkcí Excelu', bold=True, color=BLUE, wrap=False)
    r += 1
    for label, fcheck, fexp in spec['checks']:
        ctx = Ctx(lay, r)
        textcell(sh, f'{SCOL}{r}', f'Kontrola: {label}')
        f = fcheck(ctx); exp = fexp(ctx)
        c = sh.Range(f'{SVAL[0]}{r}'); c.FormulaLocal = f; fill(c, CHECK)
        c.NumberFormat = '0' if exp != '1' else '0,000'
        textcell(sh, f'{FCOL}{r}', plain_formula(f), wrap=False)
        s = sh.Range(f'{CCOL}{r}')
        s.FormulaLocal = f'=KDYŽ(ABS({SVAL[0]}{r}-{exp})<0,000001;"ano";"ne")'
        fill(s, CHECK); s.HorizontalAlignment = -4108
        r += 1
    # interpretation
    r += 1
    head(sh, f'{SCOL}{r}', 'Postup a interpretace', BLUE); sh.Range(f'{SCOL}{r}:{FCOL}{r}').Merge()
    n = math.ceil(len(spec['interp']) / 160) + 1
    sh.Range(f'{SCOL}{r + 1}:{FCOL}{r + n}').Merge()
    textcell(sh, f'{SCOL}{r + 1}', spec['interp'])
    sh.Rows(f'4:{R1 + 60}').RowHeight = 18  # writing rich text may autofit single rows
    # charts
    top_row = 5
    for ch in spec['charts']:
        add_chart(sh, lay, ch, top_row)
        top_row += 17
    # freeze header rows, select A1
    sh.Activate(); win = sh.Application.ActiveWindow
    win.ScrollRow = 1; win.ScrollColumn = 1
    win.SplitColumn = 0; win.SplitRow = 3; win.FreezePanes = True
    sh.Range('A1').Select()
    return eqs


def add_chart(sh, lay, ch, top_row):
    left = sh.Range(f'{CHART_COL}{top_row}').Left; top = sh.Range(f'{CHART_COL}{top_row}').Top
    ctype = {'bar': 51, 'hist': 51, 'bar_by_group': 51, 'line': 65}[ch['kind']]
    shp = sh.Shapes.AddChart2(227 if ctype == 65 else 201, ctype, left, top, 470, 280)
    shp.Name = ch['title']; shp.AlternativeText = ch['alt']
    c = shp.Chart
    while c.SeriesCollection().Count > 0:
        c.SeriesCollection(1).Delete()
    if ch['kind'] == 'bar_by_group':
        T = lay.tables[ch['table']]
        xr = tuple(ch['col_names'])
        for key, color in zip(ch['keys'], ch['colors']):
            rr = T['rows'][key]
            s = c.SeriesCollection().NewSeries()
            s.Name = f'={sh.Name}!${SCOL}${rr}'
            s.Values = sh.Range(f'{SVAL[ch["cols"][0]]}{rr}:{SVAL[ch["cols"][-1]]}{rr}')
            s.XValues = xr
            s.Format.Fill.ForeColor.RGB = bgr(color); s.Format.Line.Visible = False; s.Format.Shadow.Visible = False
    else:
        tid, keys = ch['cats']
        T = lay.tables[tid]
        rows = [T['rows'][k] for k in keys]
        xr = sh.Range(f'{SCOL}{rows[0]}:{SCOL}{rows[-1]}')
        for name, stid, k, color in ch['series']:
            S = lay.tables[stid]; srows = [S['rows'][kk] for kk in keys]
            s = c.SeriesCollection().NewSeries()
            s.Name = name
            s.Values = sh.Range(f'{SVAL[k]}{srows[0]}:{SVAL[k]}{srows[-1]}')
            s.XValues = xr
            if ch['kind'] == 'line':
                s.Format.Line.ForeColor.RGB = bgr(color); s.Format.Line.Weight = 2.25; s.Format.Line.DashStyle = 1
                s.MarkerStyle = 8; s.MarkerSize = 6
                s.MarkerBackgroundColor = bgr(color); s.MarkerForegroundColor = bgr(color)
            else:
                s.Format.Fill.ForeColor.RGB = bgr(color); s.Format.Line.Visible = False; s.Format.Shadow.Visible = False
                if ch['kind'] == 'bar':
                    s.HasDataLabels = True
    if ch['kind'] == 'hist':
        c.ChartGroups(1).GapWidth = 0
        s = c.SeriesCollection(1); s.Format.Line.Visible = True; s.Format.Line.ForeColor.RGB = bgr(WHITE)
    elif ch['kind'] in ('bar', 'bar_by_group'):
        c.ChartGroups(1).GapWidth = 80
    c.HasTitle = True; c.ChartTitle.Text = ch['title']
    c.HasLegend = bool(ch['legend'])
    if ch['legend']:
        c.Legend.Position = -4107  # bottom
    ax = c.Axes(2); ax.MinimumScale = 0; ax.HasTitle = True; ax.AxisTitle.Text = ch['ytitle']
    if ch.get('yfmt'):
        ax.TickLabels.NumberFormatLocal = ch['yfmt']
    if ch.get('xtitle'):
        c.Axes(1).HasTitle = True; c.Axes(1).AxisTitle.Text = ch['xtitle']
    if ch['kind'] == 'hist':
        c.SeriesCollection(1).HasDataLabels = True


# ---------------------------------------------------------------------------------------------------------------
# Equations: inject OMML text boxes into the drawing parts of the task sheets.
XDR = 'http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
RELS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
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
            raise RuntimeError(f'{name}: sheet has no drawing (charts expected)')
        rel = [r for r in re.findall(r'<Relationship\b[^>]*>', txt(relp)) if f'Id="{dm.group(1)}"' in r][0]
        dpart = 'xl/drawings/' + re.search(r'Target="(?:\.\./drawings/|/xl/drawings/)([^"]+)"', rel).group(1)
        dx = txt(dpart)
        max_id = max([1] + [int(x) for x in re.findall(r'<xdr:cNvPr id="(\d+)"', dx)])
        root_tag = re.search(r'<xdr:wsDr[^>]*>', dx).group(0)
        if 'xmlns:a="' not in root_tag:
            dx = dx.replace('<xdr:wsDr ', f'<xdr:wsDr xmlns:a="{A}" ', 1)
        dx = dx.replace('</xdr:wsDr>', eq_anchors(eq_layout[name], max_id + 1) + '</xdr:wsDr>')
        files[dpart] = dx.encode('utf-8')
        total += len(eq_layout[name])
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
            info = {'checks': [], 'values': {}, 'yellow_nonempty': 0, 'yellow': 0}
            for s in sh.Shapes:
                if s.HasChart:
                    charts += 1; continue
                if s.TextFrame2.TextRange.MathZones.Count < 1:
                    raise RuntimeError(f'Shape without equation: {sh.Name} {s.Name}')
                eq += 1
            ur = sh.UsedRange
            uv = ur.Value
            uv = uv if isinstance(uv, tuple) else ((uv,),)
            errors += sum(1 for row in uv for v in row if isinstance(v, int) and v <= -2146826200)
            if sh.Name != 'Prehled':
                wf = sh.Range('K4:Q140').Formula
                for i, row in enumerate(wf):
                    for j, v in enumerate(row):
                        cell = sh.Cells(4 + i, 11 + j)
                        if cell.Interior.Color == bgr(YELLOW):
                            info['yellow'] += 1
                            if v != '':
                                info['yellow_nonempty'] += 1
                sf, sv = sh.Range('S4:AA140').Formula, sh.Range('S4:AA140').Value
                for i, (frow, vrow) in enumerate(zip(sf, sv)):
                    for j, (f, v) in enumerate(zip(frow, vrow)):
                        if isinstance(f, str) and f.startswith('='):
                            addr = col_letter(19 + j) + str(4 + i)
                            info['values'][addr] = v
                            if j == 8:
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
    print(f'Chapter 2 exercise workbook: {rep["equations"]} equations, '
          f'{rep["charts"]} charts, all checks "ano" -> {args.out}')
