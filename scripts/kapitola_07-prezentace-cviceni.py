# Companion workbook for the chapter 7 presentation (docs/PREZENTACE.md, R33):
# presentations/kapitola_07/kapitola_07_interval_t_test_a_ekvivalence_cviceni.xlsx
#
# Layout follows the exercise workbooks of chapters 3, 6, 9 and 10: the Prehled sheet, then one sheet per data set
# (sheet names U1_Kruger_Dunning, U2_SAT_bez_textu, U3_lez_skala and U4_tablet_ekvivalence are listed on the last
# slide of the presentation). Column A holds the task and, from row 32, the block "Potřebné vztahy" with native Excel
# equations (OMML in text boxes, with alternative text); inputs stand in C:E at the addresses that
# scripts/kapitola_07-prezentace-cviceni-grafy.R reads. The yellow work area mirrors the step-by-step solution: every
# numbered step has a yellow cell in H (and I for a second group) on the same row, with the same number and label as
# in the solution (Q label, R:S values, formula text and "Shoda s kroky"); calculations per data row have an empty
# yellow table in K:N of the same shape as the finished helper table, which stands in the solution block to the right
# of "Shoda s kroky". Green rows "Kontrola funkcí Excelu" check the steps with direct functions; "Postup a
# interpretace" follows.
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
#   py scripts/kapitola_07-prezentace-cviceni.py
# Task texts and data are those of the former workbook (Howell 2013 adaptations U1-U3, simulated model data U4).
import argparse, json, math, os, re, shutil, zipfile
from xml.sax.saxutils import escape

import pythoncom
import win32com.client

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='presentations/kapitola_07/kapitola_07_interval_t_test_a_ekvivalence_cviceni.xlsx')
args = ap.parse_args()
ROOT = os.getcwd()
TMP = os.path.join(ROOT, 'tmp', 'chapter07-presentation', 'workbook-build')
os.makedirs(TMP, exist_ok=True)
STAGE1, STAGE2, FINAL = (os.path.join(TMP, f) for f in ('stage1.xlsx', 'stage2.xlsx', 'final.xlsx'))
VALUES = os.path.join(TMP, 'values.json')
TARGET = os.path.join(ROOT, args.out)

INK, BLUE, YELLOW, SOL, HELP, CHECK, GREY, WHITE = '142A3B', '176A83', 'FFF2CC', 'DDEBF7', 'EEF5FB', 'E2EFDA', '576574', 'FFFFFF'
WORK_T = 'KLMNO'          # yellow work tables
EQ_HEAD, LAST_ROW = 32, 110
SRC = 'Howell, D. C. (2013). Statistical methods for psychology (8. vyd.). Wadsworth, Cengage Learning.'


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
# Equations (OMML). Notation of the textbook: m, s, n, v, t, x_i, s_m, μ, μ_0, Δ, t_{0,975 (v)} (Greek upright, Latin
# italic); index digits are math runs, so they shrink like the other index characters.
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
def SUM(lo, hi, e): return (f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>{CTRL}</m:naryPr>'
                            f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{e}</m:e></m:nary>')


EQ_ = M(' = ')
TM = M(' × ')
MU, DL = M('μ'), M('Δ')
XI, SM, MU0 = SUB(R('x'), R('i')), SUB(R('s'), R('m')), SUB(M('μ'), M('0'))
SUM_I = lambda e: SUM(R('i') + M('=1'), R('n'), e)
TQ = lambda q: SUB(R('t'), M(q + ' (') + R('v') + M(')'))   # t_{q (v)}
EQ_MEAN = dict(lines=[R('m') + EQ_ + F(M('1'), R('n')) + SUM_I(XI)], rows=3, alt='m = (1/n) × součet x_i pro i = 1 až n')
EQ_SD = dict(lines=[R('s') + EQ_ + RAD(F(SUM_I(SUP(PAR(XI + M(' − ') + R('m')), M('2'))), R('n') + M(' − 1')))], rows=3,
             alt='s = odmocnina ze (součtu (x_i − m)^2 pro i = 1 až n děleného (n − 1))')
EQ_SEM = dict(lines=[SM + EQ_ + F(R('s'), RAD(R('n')))], rows=3, alt='s_m = s / √n')
EQ_T = dict(lines=[R('t') + EQ_ + F(R('m') + M(' − ') + MU0, SM) + M(',    ') + R('v') + EQ_ + R('n') + M(' − 1')], rows=3,
            alt='t = (m − μ_0) / s_m, v = n − 1')
EQ_CI95 = dict(lines=[R('m') + M(' ± ') + TQ('0,975') + TM + SM], rows=2, alt='m ± t_0,975 (v) × s_m')
EQ_CI90 = dict(lines=[R('m') + M(' ± ') + TQ('0,95') + TM + SM], rows=2, alt='m ± t_0,95 (v) × s_m')
EQ_CRIT = dict(lines=[MU0 + M(' + ') + TQ('0,95') + TM + SM], rows=2, alt='μ_0 + t_0,95 (v) × s_m')
EQ_EQUIV = dict(lines=[MU0 + M(' − ') + DL + M(' ≤ ') + R('m') + M(' − ') + TQ('0,95') + TM + SM,
                       R('m') + M(' + ') + TQ('0,95') + TM + SM + M(' ≤ ') + MU0 + M(' + ') + DL], rows=3,
                alt='μ_0 − Δ ≤ m − t_0,95 (v) × s_m a m + t_0,95 (v) × s_m ≤ μ_0 + Δ')

# ---------------------------------------------------------------------------------------------------------------
# Data. U1: Howell (2013), exercise 7.6; U4: model data simulated for this course (normal model, rounded scores).
U1_DATA = [40, 58, 72, 73, 76, 78, 52, 72, 84, 70, 72]
U4_DATA = [104, 93, 112, 122, 101, 105, 84, 110, 101, 88, 122, 86, 109, 96, 93, 101, 122, 87, 97, 128, 107, 83, 126, 86,
           103, 86, 100, 130, 118, 94, 92, 107, 86, 88, 115, 99, 109, 121, 98, 81, 90, 95, 96, 99, 104, 91, 97, 124, 101,
           103, 100, 107, 93, 117, 86, 114, 82, 81, 99, 102]
assert len(U1_DATA) == 11 and len(U4_DATA) == 60

# ---------------------------------------------------------------------------------------------------------------
# Sheet specifications.
#   items: ('h', text) heading in work area and solution; dict(id, label, f, fmt) numbered step;
#          ('hc', text) heading of the checks (solution only); dict(check=id, label, f, fmt) check row.
#   f(g, r) returns a Czech FormulaLocal for group g; r(id) is the absolute address of a step in the same group.
#   aux: helper tables, each dict(title_row, r1, cols=[dict(h, rn, f(row, A, S), fmt)]); helper columns: work table
#   WORK_T[k], finished table AUX[k] (right of "Shoda s kroky"; V:W with one group, W:Z with two groups).
SHEETS = []

U1_INTERP = (
    'a) *n* = 11, součet 747, *m* = 747 / 11 ≈ 67,91. Součet čtverců odchylek je 1 636,91, rozptyl 1 636,91 / 10 ≈ 163,69 '
    'a *s* ≈ 12,79. b) μ je populační průměr odhadovaného percentilu u studentů s nejslabším výkonem. *H*_{1}: μ > 50 '
    '(odhadují se nad průměrem), *H*_{0}: μ ≤ 50; směr je dán výzkumnou otázkou a musí být stanoven před pohledem na data. '
    '*s*_{*m*} = 12,79 / √11 ≈ 3,858, *v* = 10, *t* = (67,91 − 50) / 3,858 ≈ 4,64. *p*-hodnota pro alternativu „větší“ je asi '
    '0,0005, tedy < 0,001; kritická hodnota *t*_{0,95 (*v* = 10)} ≈ 1,812. Rozhodnutí testu: na hladině 0,05 zamítáme nulovou '
    'hypotézu, že populační průměr odhadovaného percentilu je nejvýše 50. c) *t*_{0,975 (*v* = 10)} ≈ 2,228, mezní chyba ≈ 8,60, '
    '95% interval (59,31; 76,50). 90% interval (60,92; 74,90); jeho dolní mez 60,92 leží nad 50, v souladu s jednostranným '
    'testem. d) Věcná interpretace: studenti, kteří ve skutečnosti patřili do nejnižší čtvrtiny, se v průměru zařadili kolem '
    '68. percentilu. S daty jsou slučitelné průměrné odhady přibližně od 59. do 77. percentilu, tedy i v nejpříznivějším '
    'případě výrazně nad průměrem a tím spíš nad jejich skutečným umístěním. e) Omezení: jen 11 hodnot, jedna výrazně nízká '
    '(40), takže tvar rozdělení posoudit nelze a *s* je touto hodnotou zvětšena; percentily jsou ohraničené 0 až 100. '
    'Studenti nebyli náhodným výběrem všech lidí, závěr se týká podobných studentů. Howellova čísla jsou sestavena tak, aby '
    'měla téměř stejný průměr a směrodatnou odchylku jako původní studie. Test porovnává odhady s pevnou hodnotou 50; '
    'porovnání odhadu se skutečným výkonem týchž studentů by vyžadovalo párová data (kapitola 8).')

SHEETS.append(dict(
    name='U1_Kruger_Dunning', title='Úkol 1: Jak se odhadují ti nejslabší?',
    sub='Odhad vlastního percentilu v testu logického uvažování u 11 studentů, jejichž skutečný výkon patřil do nejnižší čtvrtiny.',
    in_head=['Odhad percentilu', 'Vstup', 'Hodnota'], c_width=16, aux_width=16, work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[[x, ('μ_{0}' if i == 0 else 'α' if i == 1 else None), (50 if i == 0 else 0.05 if i == 1 else None)]
            for i, x in enumerate(U1_DATA)],
    in_fmt=[('E5', '0,00')],
    text=['Studenti po testu logického uvažování odhadli, na kolikátém percentilu se umístili. Sloupec C obsahuje odhady '
          '11 studentů z nejnižší čtvrtiny skutečných výsledků. Průměrný student má percentil 50.',
          'Úkol 1. a) Spočítejte *m* a *s*. b) Hypotézu „odhadují se nad průměrem“ otestujte jednostranně (α = 0,05). '
          'c) Spočítejte 95% a 90% interval spolehlivosti. d) Zapište rozhodnutí a věcnou interpretaci. e) Co omezuje závěr?'],
    postup=('Postup: počítejte po krocích ve žluté oblasti (součet, průměr, odchylky a jejich čtverce, dělení *n* − 1, '
            'odmocnina); odchylky a čtverce pro každou hodnotu patří do žluté tabulky K4:L14. Kvantil vrací T.INV, plochu '
            'T.DIST. Ostatní funkce použijte až nakonec jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 222, úlohy 7.6 a 7.7. Česká adaptace.',
    eqs=[dict(EQ_MEAN, legend='*m* = výběrový průměr, *x*_{*i*} = jednotlivé hodnoty, *n* = jejich počet.'),
         dict(EQ_SD, legend='*s* = výběrová směrodatná odchylka; součet čtverců odchylek od průměru dělíme *n* − 1.'),
         dict(EQ_SEM, legend='*s*_{*m*} = odhad směrodatné chyby průměru z výběrové *s* (σ neznáme).'),
         dict(EQ_T, legend='Testová statistika: vzdálenost *m* od μ_{0} v jednotkách *s*_{*m*}; za *H*_{0} (na hranici '
                           'μ = μ_{0}) má *t*-rozdělení s *v* = *n* − 1 stupni volnosti.'),
         dict(EQ_CI95, legend='95% interval; *t*_{0,975 (*v*)} je kvantil *t*-rozdělení s *v* stupni volnosti, pod nímž leží '
                              '97,5 % plochy (T.INV(0,975; *v*)).'),
         dict(EQ_CI90, legend='90% interval; jeho dolní mez rozhoduje jednostranný test „větší“ na hladině 0,05.')],
    items=[
        ('h', 'a) Průměr a výběrová směrodatná odchylka (žlutá tabulka K4:L14)'),
        dict(id='n', label='Počet hodnot *n*', f=lambda g, r: '=POČET($C$4:$C$14)', fmt='0'),
        dict(id='sum', label='Součet hodnot', f=lambda g, r: '=SUMA($C$4:$C$14)', fmt='0'),
        dict(id='m', label='Průměr *m* = součet / *n*', f=lambda g, r: f'={r("sum")}/{r("n")}', fmt='0,0000'),
        dict(id='ss', label='Součet čtverců odchylek od průměru', f=lambda g, r: '=SUMA($W$4:$W$14)', fmt='0,000'),
        dict(id='var', label='Výběrový rozptyl = součet čtverců / (*n* − 1)', f=lambda g, r: f'={r("ss")}/({r("n")}-1)', fmt='0,0000'),
        dict(id='s', label='Výběrová směrodatná odchylka *s* = odmocnina z rozptylu', f=lambda g, r: f'=ODMOCNINA({r("var")})', fmt='0,0000'),
        ('h', 'b) Jednostranný *t*-test, *H*_{1}: μ > 50'),
        dict(id='se', label='Odhad směrodatné chyby *s*_{*m*} = *s* / odmocnina z *n*', f=lambda g, r: f'={r("s")}/ODMOCNINA({r("n")})', fmt='0,0000'),
        dict(id='v', label='Stupně volnosti *v* = *n* − 1', f=lambda g, r: f'={r("n")}-1', fmt='0'),
        dict(id='t', label='*t* = (*m* − μ_{0}) / *s*_{*m*}', f=lambda g, r: f'=({r("m")}-$E$4)/{r("se")}', fmt='0,0000'),
        dict(id='p', label='*p*-hodnota pro alternativu „větší“ = 1 − T.DIST(*t*; *v*; PRAVDA)',
             f=lambda g, r: f'=1-T.DIST({r("t")};{r("v")};PRAVDA)', fmt='0,000000'),
        dict(id='crit', label='Kritická hodnota *t*_{0,95 (*v*)} = T.INV(1 − α; *v*)', f=lambda g, r: f'=T.INV(1-$E$5;{r("v")})', fmt='0,0000'),
        dict(id='rej', label='Zamítáme *H*_{0}? (1 = ano, 0 = ne): *p*-hodnota ≤ α', f=lambda g, r: f'=KDYŽ({r("p")}<=$E$5;1;0)', fmt='0'),
        ('h', 'c) Intervaly spolehlivosti'),
        dict(id='q', label='Kvantil *t*_{0,975 (*v*)} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label='Mezní chyba 95% intervalu = kvantil × *s*_{*m*}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='95% interval: dolní mez *m* − mezní chyba', f=lambda g, r: f'={r("m")}-{r("me")}', fmt='0,00'),
        dict(id='hi', label='95% interval: horní mez *m* + mezní chyba', f=lambda g, r: f'={r("m")}+{r("me")}', fmt='0,00'),
        dict(id='me9', label='Mezní chyba 90% intervalu = *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'={r("crit")}*{r("se")}', fmt='0,0000'),
        dict(id='lo9', label='90% interval: dolní mez (rozhoduje jednostranný test „větší“)', f=lambda g, r: f'={r("m")}-{r("me9")}', fmt='0,00'),
        dict(id='hi9', label='90% interval: horní mez', f=lambda g, r: f'={r("m")}+{r("me9")}', fmt='0,00'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='m', label='PRŮMĚR (AVERAGE)', f=lambda g, r: '=PRŮMĚR($C$4:$C$14)', fmt='0,0000'),
        dict(check='s', label='SMODCH.VÝBĚR.S (STDEV.S)', f=lambda g, r: '=SMODCH.VÝBĚR.S($C$4:$C$14)', fmt='0,0000'),
        dict(check='p', label='T.DIST.RT (T.DIST.RT)(*t*; *v*)', f=lambda g, r: f'=T.DIST.RT({r("t")};{r("v")})', fmt='0,000000'),
        dict(check='me', label='CONFIDENCE.T (CONFIDENCE.T)(α; *s*; *n*)', f=lambda g, r: f'=CONFIDENCE.T($E$5;{r("s")};{r("n")})', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h='Odchylka *x*_{*i*} − *m*', rn=14, f=lambda row, A, S: f'=C{row}-{S["m"][0]}', fmt='0,000'),
        dict(h='Čtverec odchylky', rn=14, f=lambda row, A, S: f'={A[0]}{row}^2', fmt='0,000')])],
    interp=U1_INTERP,
))

U2_INTERP = (
    'a) μ je populační průměr počtu správných odpovědí studentů, kteří odpovídají bez přečtení textu. *H*_{1}: μ > 20 '
    '(lépe než tipováním), *H*_{0}: μ ≤ 20. *s*_{*m*} = 6,8 / √28 ≈ 1,285, *v* = 27, *t* = (46,6 − 20) / 1,285 ≈ 20,70. '
    '*p*-hodnota je mnohem menší než 0,001. Rozhodnutí testu: na hladině 0,05 zamítáme nulovou hypotézu, že studenti v průměru '
    'neodpovídají lépe než při náhodném tipování. b) *t*_{0,95 (*v* = 27)} ≈ 1,703; zamítli bychom už při průměru 22,19 a vyšším. '
    '95% interval: 46,6 ± 2,052 × 1,285, tedy (43,96; 49,24). Věcně: studenti bez textu odpověděli správně v průměru '
    'přibližně na 44 až 49 otázek ze 100, více než dvojnásobek očekávání při tipování. Hodnota 20 předpokládá pět stejně '
    'lákavých možností a čisté tipování. c) Ne. Výsledek ukazuje, že na část otázek lze odpovědět i bez textu, například '
    'z obecných znalostí, z logiky otázky nebo z vodítek v nabídnutých možnostech. To je důležité pro posouzení, co položky '
    'měří (porozumění textu, nebo i něco jiného). Zda test předpovídá úspěšnost ve studiu, tato data neříkají: k tomu je '
    'třeba porovnat výsledky testu s pozdějšími studijními výsledky. Statistická významnost zde jen říká, že výsledek není '
    'slučitelný s čistým tipováním. Omezení: 28 studentů nemusí reprezentovat všechny uchazeče.')

SHEETS.append(dict(
    name='U2_SAT_bez_textu', title='Úkol 2: Odpovídání bez přečtení textu',
    sub='28 studentů odpovídalo na otázky k porozumění textu, aniž by text četli; souhrny podle Howella.',
    in_head=['Vstup', 'Hodnota'], work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[['Počet studentů *n*', 28], ['Průměr správných odpovědí *m*', 46.6], ['Výběrová směrodatná odchylka *s*', 6.8],
            ['Očekávaný počet při tipování μ_{0}', 20], ['Hladina významnosti α', 0.05]],
    in_fmt=[('D5:D6', '0,0'), ('D8', '0,00')],
    text=['Studenti odpovídali na 100 otázek s výběrem z pěti možností k textům, které jim nebyly předloženy. Kdyby jen '
          'náhodně tipovali, odpověděli by v průměru správně na 20 otázek. Výsledek: *m* = 46,6, *s* = 6,8, *n* = 28.',
          'Úkol 2. a) Odpovídali studenti lépe než při tipování? Zapište hypotézy a proveďte jednostranný *t*-test. '
          'b) Spočítejte kritický průměr a 95% interval. c) Znamená statisticky významný výsledek, že test nemá smysl používat?'],
    postup=('Postup: odhad směrodatné chyby, *t* a meze počítejte po krocích ve žluté oblasti; kvantil vrací T.INV, plochu '
            'T.DIST. Plocha vpravo od *t* je stejná jako plocha vlevo od −*t*; výpočet 1 − T.DIST(*t*; …) by se zde '
            'zaokrouhlil na 0. T.DIST.RT a CONFIDENCE.T použijte jen jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 223, úloha 7.13. Česká adaptace.',
    eqs=[dict(EQ_SEM, legend='*s*_{*m*} = odhad směrodatné chyby průměru; *s* = výběrová směrodatná odchylka, *n* = počet studentů.'),
         dict(EQ_T, legend='μ_{0} = 20 je průměrný počet správných odpovědí při náhodném tipování; *v* = *n* − 1 stupňů volnosti.'),
         dict(EQ_CRIT, legend='Kritický průměr jednostranného testu „větší“ na hladině 0,05.'),
         dict(EQ_CI95, legend='95% interval pro populační průměr; *t*_{0,975 (*v*)} vrací T.INV(0,975; *v*).')],
    items=[
        ('h', 'a) Jednostranný *t*-test, *H*_{1}: μ > 20'),
        dict(id='se', label='Odhad směrodatné chyby *s*_{*m*} = *s* / odmocnina z *n*', f=lambda g, r: '=$D$6/ODMOCNINA($D$4)', fmt='0,0000'),
        dict(id='v', label='Stupně volnosti *v* = *n* − 1', f=lambda g, r: '=$D$4-1', fmt='0'),
        dict(id='dif', label='Rozdíl *m* − μ_{0} (počet správných odpovědí)', f=lambda g, r: '=$D$5-$D$7', fmt='0,0'),
        dict(id='t', label='*t* = (*m* − μ_{0}) / *s*_{*m*}', f=lambda g, r: f'={r("dif")}/{r("se")}', fmt='0,000'),
        dict(id='p', label='*p*-hodnota „větší“ = plocha vlevo od −*t* = T.DIST(−*t*; *v*; PRAVDA)',
             f=lambda g, r: f'=T.DIST(-{r("t")};{r("v")};PRAVDA)', fmt='0,0E+00'),
        dict(id='rej', label='Zamítáme *H*_{0}? (1 = ano, 0 = ne): *p*-hodnota ≤ α', f=lambda g, r: f'=KDYŽ({r("p")}<=$D$8;1;0)', fmt='0'),
        ('h', 'b) Kritický průměr a interval'),
        dict(id='crit', label='Kritická hodnota *t*_{0,95 (*v*)} = T.INV(1 − α; *v*)', f=lambda g, r: f'=T.INV(1-$D$8;{r("v")})', fmt='0,0000'),
        dict(id='cm', label='Kritický průměr μ_{0} + *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'=$D$7+{r("crit")}*{r("se")}', fmt='0,00'),
        dict(id='q', label='Kvantil *t*_{0,975 (*v*)} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label='Mezní chyba = kvantil × *s*_{*m*}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='95% interval: dolní mez *m* − mezní chyba', f=lambda g, r: f'=$D$5-{r("me")}', fmt='0,00'),
        dict(id='hi', label='95% interval: horní mez *m* + mezní chyba', f=lambda g, r: f'=$D$5+{r("me")}', fmt='0,00'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='p', label='T.DIST.RT (T.DIST.RT)(*t*; *v*)', f=lambda g, r: f'=T.DIST.RT({r("t")};{r("v")})', fmt='0,0E+00'),
        dict(check='me', label='CONFIDENCE.T (CONFIDENCE.T)(α; *s*; *n*)', f=lambda g, r: '=CONFIDENCE.T($D$8;$D$6;$D$4)', fmt='0,0000'),
    ],
    aux=[], interp=U2_INTERP,
))

U3_INTERP = (
    'a) μ je populační průměr škály lži u dětí ve stresu. Otázka zní, zda je u nich tendence zvýšená, proto *H*_{1}: μ > 3,87 '
    'a *H*_{0}: μ ≤ 3,87. Jednostranný test je obhajitelný, protože směr vyplývá z otázky stanovené před analýzou; snížená '
    'tendence by vědce nezajímala ve stejném smyslu. b) *s*_{*m*} = 2,61 / √36 = 0,435, *v* = 35, *t* = (4,39 − 3,87) / 0,435 '
    '≈ 1,195. *p*-hodnota pro alternativu „větší“ ≈ 0,120 (oboustranně 0,240). Kritická hodnota *t*_{0,95 (*v* = 35)} ≈ 1,690, '
    'tedy kritický průměr ≈ 4,605; průměr 4,39 je menší. Rozhodnutí testu: na hladině 0,05 nulovou hypotézu nezamítáme. '
    'c) 95% interval (3,51; 5,27), 90% interval (3,66; 5,12). Oba jsou v souladu s rozhodnutím: 95% interval obsahuje 3,87, '
    'a odpovídající oboustranný test by proto nezamítl; pro náš jednostranný test rozhoduje dolní mez 90% intervalu, 3,66, '
    'která leží pod 3,87. d) Věcná interpretace: průměr dětí ve stresu je o 0,52 bodu vyšší než populační průměr, ale odhad '
    'je nepřesný. S daty jsou slučitelné průměry mírně pod populační hodnotou i průměry o více než 1 bod vyšší. Data tedy '
    'zvýšenou tendenci neprokazují, ale ani ji nevylučují: výsledek je neprůkazný. Populační průměr 3,87 bereme jako pevné '
    'číslo. Skóre škály je počet položek, takže je diskrétní a může být zešikmené; při 36 dětech se o normální model průměru '
    'opíráme díky centrální limitní větě, tvar dat ale neznáme.')

SHEETS.append(dict(
    name='U3_lez_skala', title='Úkol 3: Odpovídají děti ve stresu společensky žádoucím způsobem?',
    sub='Škála lži (tendence odpovídat společensky žádoucím způsobem) u 36 dětí ve stresu; populační průměr škály 3,87.',
    in_head=['Vstup', 'Hodnota'], work_head=['Výsledek'], groups=['Výsledek'],
    inputs=[['Populační průměr škály lži μ_{0}', 3.87], ['Počet dětí *n*', 36], ['Průměr *m*', 4.39],
            ['Výběrová směrodatná odchylka *s*', 2.61], ['Hladina významnosti α', 0.05]],
    in_fmt=[('D4', '0,00'), ('D6:D8', '0,00')],
    text=['Děti ve stresu uváděly méně příznaků úzkosti, než se čekalo. Vědci se ptali, zda zároveň neodpovídají víc '
          'společensky žádoucím způsobem. Škála lži má v populaci průměr 3,87; 36 dětí ve stresu má *m* = 4,39 a *s* = 2,61.',
          'Úkol 3. a) Zapište hypotézy a zdůvodněte směr testu. b) Proveďte *t*-test (α = 0,05) a zapište rozhodnutí. '
          'c) Spočítejte 95% a 90% interval. Jsou v souladu s rozhodnutím? d) Zapište věcnou interpretaci.'],
    postup=('Postup: odhad směrodatné chyby, *t* a meze počítejte po krocích ve žluté oblasti; kvantil vrací T.INV, plochu '
            'T.DIST. T.DIST.RT, T.DIST.2T a CONFIDENCE.T použijte jen jako kontrolu.'),
    zdroj='Zdroj: Howell (2013), s. 223, úlohy 7.14 a 7.15. Česká adaptace.',
    eqs=[dict(EQ_SEM, legend='*s*_{*m*} = odhad směrodatné chyby průměru z výběrové směrodatné odchylky *s*.'),
         dict(EQ_T, legend='μ_{0} = 3,87 je populační průměr škály lži; za *H*_{0} má *t* *t*-rozdělení s *v* = *n* − 1 stupni volnosti.'),
         dict(EQ_CI95, legend='95% interval odpovídá oboustrannému testu na hladině 0,05.'),
         dict(EQ_CI90, legend='90% interval; jeho dolní mez odpovídá jednostrannému testu „větší“ na hladině 0,05.')],
    items=[
        ('h', 'b) Jednostranný *t*-test, *H*_{1}: μ > 3,87'),
        dict(id='se', label='Odhad směrodatné chyby *s*_{*m*} = *s* / odmocnina z *n*', f=lambda g, r: '=$D$7/ODMOCNINA($D$5)', fmt='0,0000'),
        dict(id='v', label='Stupně volnosti *v* = *n* − 1', f=lambda g, r: '=$D$5-1', fmt='0'),
        dict(id='t', label='*t* = (*m* − μ_{0}) / *s*_{*m*}', f=lambda g, r: f'=($D$6-$D$4)/{r("se")}', fmt='0,0000'),
        dict(id='p', label='*p*-hodnota pro alternativu „větší“ = 1 − T.DIST(*t*; *v*; PRAVDA)',
             f=lambda g, r: f'=1-T.DIST({r("t")};{r("v")};PRAVDA)', fmt='0,0000'),
        dict(id='p2', label='Pro srovnání: oboustranná *p*-hodnota = 2 × *p* pro „větší“ (*t* je kladné)', f=lambda g, r: f'=2*{r("p")}', fmt='0,0000'),
        dict(id='crit', label='Kritická hodnota *t*_{0,95 (*v*)} = T.INV(1 − α; *v*)', f=lambda g, r: f'=T.INV(1-$D$8;{r("v")})', fmt='0,0000'),
        dict(id='cm', label='Kritický průměr μ_{0} + *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'=$D$4+{r("crit")}*{r("se")}', fmt='0,000'),
        dict(id='rej', label='Zamítáme *H*_{0}? (1 = ano, 0 = ne): *p*-hodnota ≤ α', f=lambda g, r: f'=KDYŽ({r("p")}<=$D$8;1;0)', fmt='0'),
        ('h', 'c) Intervaly spolehlivosti'),
        dict(id='q', label='Kvantil *t*_{0,975 (*v*)} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label='Mezní chyba 95% intervalu = kvantil × *s*_{*m*}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='95% interval: dolní mez *m* − mezní chyba', f=lambda g, r: f'=$D$6-{r("me")}', fmt='0,000'),
        dict(id='hi', label='95% interval: horní mez *m* + mezní chyba', f=lambda g, r: f'=$D$6+{r("me")}', fmt='0,000'),
        dict(id='lo9', label='90% interval: dolní mez *m* − *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'=$D$6-{r("crit")}*{r("se")}', fmt='0,000'),
        dict(id='hi9', label='90% interval: horní mez *m* + *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'=$D$6+{r("crit")}*{r("se")}', fmt='0,000'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='p', label='T.DIST.RT (T.DIST.RT)(*t*; *v*)', f=lambda g, r: f'=T.DIST.RT({r("t")};{r("v")})', fmt='0,0000'),
        dict(check='p2', label='T.DIST.2T (T.DIST.2T)(|*t*|; *v*)', f=lambda g, r: f'=T.DIST.2T(ABS({r("t")});{r("v")})', fmt='0,0000'),
        dict(check='me', label='CONFIDENCE.T (CONFIDENCE.T)(α; *s*; *n*)', f=lambda g, r: '=CONFIDENCE.T($D$8;$D$7;$D$5)', fmt='0,0000'),
    ],
    aux=[], interp=U3_INTERP,
))

U4_INTERP = (
    'a) Všech 60 dětí: součet 6 071, *m* ≈ 101,18, *s* ≈ 12,99. Prvních 15 dětí: *m* ≈ 101,73, *s* ≈ 11,96. b) 60 dětí: '
    '*s*_{*m*} ≈ 1,677, *v* = 59, *t* ≈ 0,71, oboustranná *p*-hodnota ≈ 0,483; 95% interval (97,83; 104,54). Rozhodnutí '
    'testu: na hladině 0,05 nezamítáme nulovou hypotézu, že populační průměr tabletové verze je 100. c) *H*_{0}: μ ≤ 95 nebo '
    'μ ≥ 105; *H*_{1}: 95 < μ < 105. Test ekvivalence tvoří dva jednostranné testy na hladině 0,05; oba zamítají, právě když '
    '90% interval leží mezi hranicemi (dotyk hranice stačí). 90% interval (98,38; 103,99) leží celý mezi 95 a 105: '
    'ekvivalence je doložena. Věcně: populační průměr tabletové verze se od normy liší méně, než je předem stanovená '
    'hranice 5 bodů; s daty jsou slučitelné průměry asi od 98 do 104 bodů. d) 15 dětí: *s*_{*m*} ≈ 3,087, *v* = 14, '
    '*t* ≈ 0,56, *p*-hodnota ≈ 0,583; 95% interval (95,11; 108,35), test rozdílu nezamítá. 90% interval (96,30; 107,17) '
    'přesahuje horní hranici 105, ekvivalence doložena není. e) 60 dětí: rozdíl statisticky nevýznamný a ekvivalence '
    'doložena (rozdíl je menší než hranice). 15 dětí: rozdíl statisticky nevýznamný a ekvivalence nedoložena, výsledek je '
    'neprůkazný: s daty jsou slučitelné zanedbatelné rozdíly i průměr o více než 5 bodů nad normou. Nezamítnutí rozdílu '
    'u 15 dětí tedy neznamená, že se výsledky tabletové verze od norem neliší. Omezení: ekvivalence průměru vůči normě '
    'nedokládá, že tabletová a papírová verze měří totéž ani že dítě dosáhne v obou verzích stejného skóre; k tomu by bylo '
    'třeba testovat tytéž děti oběma verzemi. Normu 100 bereme jako pevnou hodnotu.')

DATA = ['$C$4:$C$63', '$C$4:$C$18']
SQ = ['$X$4:$X$63', '$Z$4:$Z$18']
SHEETS.append(dict(
    name='U4_tablet_ekvivalence', title='Úkol 4: Platí pro tabletovou verzi testu normy papírové verze?',
    sub='Modelová data: skóre 60 dětí v tabletové verzi testu čtenářského porozumění; norma papírové verze 100 bodů, '
        'hranice ekvivalence ±5 bodů.',
    in_head=['Skóre dítěte', 'Vstup', 'Hodnota'], c_width=14, aux_width=14, work_head=['60 dětí', '15 dětí'],
    groups=['60 dětí', '15 dětí'],
    inputs=[[x, ('μ_{0}' if i == 0 else 'Δ' if i == 1 else 'α' if i == 2 else None),
             (100 if i == 0 else 5 if i == 1 else 0.05 if i == 2 else None)] for i, x in enumerate(U4_DATA)],
    in_fmt=[('E6', '0,00')],
    text=['Poradna chce u tabletové verze testu používat normy papírové verze (průměr 100, *SD* 15; pod 85 bodů se '
          'doporučuje další vyšetření). Předem stanovila hranice ekvivalence ±5 bodů: větší posun by změnil podíl '
          'doporučených dětí víc, než unese. Sloupec C obsahuje skóre 60 dětí v tabletové verzi.',
          'Úkol 4. a) Spočítejte *m* a *s*. b) Otestujte rozdíl od 100 oboustranně (α = 0,05) a uveďte 95% interval. '
          'c) Zapište hypotézy testu ekvivalence a rozhodněte pomocí 90% intervalu. d) Totéž pro prvních 15 dětí. '
          'e) Zařaďte oba výsledky mezi čtyři kombinace.'],
    postup=('Postup: počítejte po krocích ve žluté oblasti; odchylky a čtverce pro každé dítě patří do žluté tabulky '
            'K4:N63. Kvantil vrací T.INV, plochu T.DIST. PRŮMĚR, SMODCH.VÝBĚR.S, T.DIST.2T a CONFIDENCE.T použijte až '
            'nakonec jako kontrolu.'),
    zdroj='Zdroj: modelová data vytvořená pro tuto výuku (simulace).',
    eqs=[dict(EQ_MEAN, legend='*m* = výběrový průměr, *x*_{*i*} = skóre jednotlivých dětí, *n* = jejich počet.'),
         dict(EQ_SD, legend='*s* = výběrová směrodatná odchylka.'),
         dict(EQ_SEM, legend='*s*_{*m*} = odhad směrodatné chyby průměru.'),
         dict(EQ_T, legend='Test rozdílu od normy μ_{0} = 100; *v* = *n* − 1 stupňů volnosti.'),
         dict(EQ_CI95, legend='95% interval: patří k oboustrannému testu rozdílu na hladině 0,05.'),
         dict(EQ_EQUIV, legend='Ekvivalence je doložena, leží-li celý 90% interval mezi hranicemi μ_{0} − Δ a μ_{0} + Δ '
                               '(dotyk hranice stačí); Δ = 5 bodů. Každá nerovnost je jeden jednostranný test na hladině 0,05.')],
    items=[
        ('h', 'a) Průměr a výběrová směrodatná odchylka (žlutá tabulka K4:N63)'),
        dict(id='n', label='Počet hodnot *n*', f=lambda g, r: f'=POČET({DATA[g]})', fmt='0'),
        dict(id='sum', label='Součet hodnot', f=lambda g, r: f'=SUMA({DATA[g]})', fmt='0'),
        dict(id='m', label='Průměr *m* = součet / *n*', f=lambda g, r: f'={r("sum")}/{r("n")}', fmt='0,0000'),
        dict(id='ss', label='Součet čtverců odchylek od průměru', f=lambda g, r: f'=SUMA({SQ[g]})', fmt='0,00'),
        dict(id='var', label='Výběrový rozptyl = součet čtverců / (*n* − 1)', f=lambda g, r: f'={r("ss")}/({r("n")}-1)', fmt='0,000'),
        dict(id='s', label='Výběrová směrodatná odchylka *s* = odmocnina z rozptylu', f=lambda g, r: f'=ODMOCNINA({r("var")})', fmt='0,0000'),
        dict(id='se', label='Odhad směrodatné chyby *s*_{*m*} = *s* / odmocnina z *n*', f=lambda g, r: f'={r("s")}/ODMOCNINA({r("n")})', fmt='0,0000'),
        dict(id='v', label='Stupně volnosti *v* = *n* − 1', f=lambda g, r: f'={r("n")}-1', fmt='0'),
        ('h', 'b) Test rozdílu od normy, *H*_{1}: μ ≠ 100'),
        dict(id='t', label='*t* = (*m* − μ_{0}) / *s*_{*m*}', f=lambda g, r: f'=({r("m")}-$E$4)/{r("se")}', fmt='0,0000'),
        dict(id='p2', label='*p*-hodnota oboustranně = 2 × (1 − T.DIST(|*t*|; *v*; PRAVDA))',
             f=lambda g, r: f'=2*(1-T.DIST(ABS({r("t")});{r("v")};PRAVDA))', fmt='0,0000'),
        dict(id='rej', label='Zamítáme *H*_{0}: μ = 100? (1 = ano, 0 = ne): *p*-hodnota ≤ α', f=lambda g, r: f'=KDYŽ({r("p2")}<=$E$6;1;0)', fmt='0'),
        dict(id='q', label='Kvantil *t*_{0,975 (*v*)} = T.INV(0,975; *v*)', f=lambda g, r: f'=T.INV(0,975;{r("v")})', fmt='0,0000'),
        dict(id='me', label='Mezní chyba 95% intervalu = kvantil × *s*_{*m*}', f=lambda g, r: f'={r("q")}*{r("se")}', fmt='0,0000'),
        dict(id='lo', label='95% interval: dolní mez *m* − mezní chyba', f=lambda g, r: f'={r("m")}-{r("me")}', fmt='0,00'),
        dict(id='hi', label='95% interval: horní mez *m* + mezní chyba', f=lambda g, r: f'={r("m")}+{r("me")}', fmt='0,00'),
        ('h', 'c) Test ekvivalence: dva jednostranné testy pomocí 90% intervalu'),
        dict(id='q9', label='Kvantil *t*_{0,95 (*v*)} = T.INV(0,95; *v*)', f=lambda g, r: f'=T.INV(0,95;{r("v")})', fmt='0,0000'),
        dict(id='lo9', label='90% interval: dolní mez *m* − *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'={r("m")}-{r("q9")}*{r("se")}', fmt='0,00'),
        dict(id='hi9', label='90% interval: horní mez *m* + *t*_{0,95 (*v*)} × *s*_{*m*}', f=lambda g, r: f'={r("m")}+{r("q9")}*{r("se")}', fmt='0,00'),
        dict(id='tl', label='Test vůči dolní hranici zamítá: dolní mez ≥ μ_{0} − Δ (1 = ano)', f=lambda g, r: f'=KDYŽ({r("lo9")}>=$E$4-$E$5;1;0)', fmt='0'),
        dict(id='tu', label='Test vůči horní hranici zamítá: horní mez ≤ μ_{0} + Δ (1 = ano)', f=lambda g, r: f'=KDYŽ({r("hi9")}<=$E$4+$E$5;1;0)', fmt='0'),
        dict(id='eq', label='Ekvivalence doložena, jen když zamítají oba testy (1 = ano)', f=lambda g, r: f'={r("tl")}*{r("tu")}', fmt='0'),
        ('hc', 'Kontrola funkcí Excelu'),
        dict(check='m', label='PRŮMĚR (AVERAGE)', f=lambda g, r: f'=PRŮMĚR({DATA[g]})', fmt='0,0000'),
        dict(check='s', label='SMODCH.VÝBĚR.S (STDEV.S)', f=lambda g, r: f'=SMODCH.VÝBĚR.S({DATA[g]})', fmt='0,0000'),
        dict(check='p2', label='T.DIST.2T (T.DIST.2T)(|*t*|; *v*)', f=lambda g, r: f'=T.DIST.2T(ABS({r("t")});{r("v")})', fmt='0,0000'),
        dict(check='me', label='CONFIDENCE.T (CONFIDENCE.T)(α; *s*; *n*)', f=lambda g, r: f'=CONFIDENCE.T($E$6;{r("s")};{r("n")})', fmt='0,0000'),
    ],
    aux=[dict(title_row=3, r1=4, cols=[
        dict(h='Odchylka (60 dětí)', rn=63, f=lambda row, A, S: f'=C{row}-{S["m"][0]}', fmt='0,00'),
        dict(h='Čtverec (60 dětí)', rn=63, f=lambda row, A, S: f'={A[0]}{row}^2', fmt='0,00'),
        dict(h='Odchylka (15 dětí)', rn=18, f=lambda row, A, S: f'=C{row}-{S["m"][1]}', fmt='0,00'),
        dict(h='Čtverec (15 dětí)', rn=18, f=lambda row, A, S: f'={A[2]}{row}^2', fmt='0,00')])],
    interp=U4_INTERP,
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
    textcell(sh, 'A1', 'Cvičení v Excelu k prezentaci: Interval spolehlivosti, jednovýběrový *t*-test a test ekvivalence (kapitola 7)',
             bold=True, color=INK, size=14, wrap=False)
    textcell(sh, 'A2', 'Sešit obsahuje zadání, vstupní údaje, potřebné vztahy, pracovní oblast a řešení po krocích. '
                       'Lze jej použít samostatně, bez prezentace.', color=GREY, wrap=False)
    for a, t in zip(('A4', 'B4', 'C4'), ('List', 'Vstupy', 'Úkol')):
        head(sh, a, t)
    rows = [
        ('U1_Kruger_Dunning', 'C4:C14: odhady vlastního percentilu 11 studentů s nejslabším výkonem; E4: hodnota μ_{0} = 50; '
         'E5: hladina významnosti',
         'Úkol 1: průměr a výběrová směrodatná odchylka, jednostranný *t*-test vůči 50, 95% a 90% interval spolehlivosti, '
         'rozhodnutí a věcná interpretace'),
        ('U2_SAT_bez_textu', 'D4:D8: počet studentů, průměr, výběrová směrodatná odchylka, očekávaný výsledek při tipování, '
         'hladina významnosti',
         'Úkol 2: jednostranný *t*-test ze souhrnů, kritický průměr, 95% interval; co výsledek říká o testu'),
        ('U3_lez_skala', 'D4:D8: populační průměr škály lži, počet dětí, průměr, výběrová směrodatná odchylka, hladina významnosti',
         'Úkol 3: hypotézy a jednostranný *t*-test, 95% a 90% interval a jejich soulad s rozhodnutím testu'),
        ('U4_tablet_ekvivalence', 'C4:C63: skóre 60 dětí v tabletové verzi testu; E4:E6: norma μ_{0} = 100, hranice '
         'ekvivalence Δ = 5, hladina významnosti',
         'Úkol 4: test rozdílu od normy s 95% intervalem a test ekvivalence pomocí 90% intervalu pro všech 60 dětí a pro '
         'prvních 15 dětí; zařazení do čtyř kombinací'),
    ]
    for i, row in enumerate(rows):
        r = 5 + i
        for c, t in zip('ABC', row):
            textcell(sh, f'{c}{r}', t)
        sh.Rows(r).RowHeight = row_height(row, (22, 44, 70))
    textcell(sh, 'A10', 'Jak s listy pracovat', bold=True, color=BLUE, wrap=False)
    legend = [
        ('Blok „Potřebné vztahy“', None, 'Pod zadáním jsou obecné rovnice potřebné k úkolu, zapsané ve značení učebnice a s '
         'vysvětlením symbolů. Řešení po krocích ukazuje, jak do nich dosadit.'),
        ('Žluté buňky (sloupce G až I)', YELLOW, 'Pracovní oblast pro vlastní výpočty, vyplňte ji dříve, než se podíváte na '
         'řešení. Výpočet je rozdělen na malé kroky: každý žlutý řádek je jeden mezivýsledek se stejným číslem, popiskem a '
         'řádkem jako v řešení po krocích, takže chybu snadno najdete.'),
        ('Žluté tabulky (sloupce K až N)', YELLOW, 'Pracovní tabulky pro výpočty po jednotlivých hodnotách: odchylky od průměru '
         'a jejich čtverce (U1 a U4). Mají stejný tvar jako hotové pomocné tabulky v řešení.'),
        ('Modrý blok „Řešení po krocích“', SOL, 'Výpočet rozepsaný základními operacemi: počty, součty, průměry, odchylky a '
         'jejich čtverce, podíly a odmocniny. Kvantil *t*-rozdělení a plochu pod jeho křivkou základními operacemi spočítat '
         'nelze; tyto kroky dělají funkce T.INV a T.DIST.'),
        ('Světle modré pomocné tabulky', HELP, 'Hotové pomocné tabulky stojí v bloku řešení vpravo, za sloupcem „Shoda s kroky“.'),
        ('Zelené řádky', CHECK, 'Kontrola přímou funkcí Excelu (s anglickým názvem), například PRŮMĚR, SMODCH.VÝBĚR.S, '
         'T.DIST.RT, T.DIST.2T nebo CONFIDENCE.T. Sloupec „Shoda s kroky“ ukazuje, zda funkce vrací totéž co výpočet po krocích.'),
        ('Konvence', None, 'České názvy funkcí, desetinná čárka, středník mezi argumenty. Značení učebnice: výběrový průměr *m*, '
         'výběrová směrodatná odchylka *s*, odhad směrodatné chyby průměru *s*_{*m*}, počet stupňů volnosti *v*, populační '
         'průměr μ, hodnota podle nulové hypotézy μ_{0}, hranice ekvivalence Δ, nulová a alternativní hypotéza *H*_{0} a '
         '*H*_{1}. Kvantil *t*-rozdělení zapisujeme *t* s úrovní kvantilu a počtem stupňů volnosti, například '
         '*t*_{0,975 (*v* = 10)}. Mezivýpočty nezaokrouhlujte; meze intervalů uvádějte na dvě desetinná místa, *p*-hodnoty '
         'na tři (velmi malé jako „< 0,001“). Funkce jsou dostupné v Excelu 2010 a novějším.'),
    ]
    for i, (a, color, b) in enumerate(legend):
        r = 11 + i
        sh.Range(f'B{r}:C{r}').Merge(); textcell(sh, f'A{r}', a); textcell(sh, f'B{r}', b)
        if color: fill(sh.Range(f'A{r}'), color)
        sh.Rows(r).RowHeight = row_height((a, b), (22, 114))
    textcell(sh, 'A19', 'Zdroj a původ údajů', bold=True, color=BLUE, wrap=False)
    origin = [
        f'Úlohy U1 až U3 jsou českou adaptací úloh z učebnice: {SRC}',
        'U1: úloha 7.6 (s. 222). Howell uvádí, že hodnoty mají „téměř stejný“ průměr a směrodatnou odchylku jako ve studii '
        'Krugera a Dunninga (1999); nejde tedy o původní data jednotlivých studentů. U2: úloha 7.13 (s. 223), souhrny podle '
        'Howella ze studie Katze et al. (1990). U3: úlohy 7.14–7.15 (s. 223), souhrny podle Howella ze studie Compase et al. (1994).',
        'U4: modelová data vytvořená pro tuto výuku simulací z normálního modelu (nejde o skutečná data ani o normy '
        'skutečného testu).',
        'Data k výkladu kapitoly 7 jsou ve studentském sešitu kapitoly (data/kapitola_07.xlsx); tento sešit k prezentaci jej nenahrazuje.',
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
    print(f'Chapter 7 exercise workbook: {rep["equations"]} equations, {rep["charts"]} chart(s), '
          f'{sum(len(i["checks"]) for i in rep["sheets"].values())} checks "ano", '
          f'{sum(i["yellow"] for i in rep["sheets"].values())} empty yellow cells -> {os.path.relpath(TARGET, ROOT)}')
