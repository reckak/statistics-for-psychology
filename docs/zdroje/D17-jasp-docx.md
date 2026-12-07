<a id="d17"></a>

# D17 — Základy práce v JASPu, DOCX

[Rozcestník zdrojů](../ZDROJE.md) · [Mapa kapitol](../OSNOVA.md) · [Společné nálezy a historie](HISTORIE.md#jasp-docx-2026-12-07)

Odkazy na originál v `sources/` jsou místní a vyžadují neveřejný podklad. Stav prostudování a omezení určují záznamy níže.

**Soubor:** [2. Základy práce v JASPu.docx](../../sources/ostatn%C3%AD%20zdroje/2.%20Z%C3%A1klady%20pr%C3%A1ce%20v%20JASPu.docx), 1 023 367 B, 22 vložených obrázků PNG, SHA-256 `e1f3445a050c3ac5`. Metadata uvádějí autora „Rečka Karel“, vytvoření 19. 3. 2025 a poslední změnu 18. 2. 2026; jde o metadata souboru. Autor soubor doplnil 2026-12-07 jako podklad ke kapitole 11.

**Identita:** autorský výukový text bez stránkování; lokátory jsou nadpisy oddílů. Příklady pracují s dotazníkovými daty o ochotě vyhledat odbornou pomoc (proměnné `help_01`–`help_10`, `emo_…`, `gender`, `age`), která do učebnice nepatří.

| Oddíl (nadpis) | Obsah | Využití v kapitole 11 |
|---|---|---|
| Co je to JASP?; K čemu JASP slouží?; Struktura prostředí | Bezplatný program nad R, klasické i bayesovské postupy; datový editor, panel analýz, výstup; automatický přepočet | Inspirace pro úvodní oddíl, vlastní text |
| Import dat | ☰ → Open → zdroj; podporované formáty | Inspirace; postup ověřen v JASP 0.99 |
| Nastavení JASP (Preferences) | Data (zálohy, práh pro Scale, seznam chybějících hodnot), Results (přesné *p*, desetinná místa, PPI), Interface, Advanced; shrnutí klíčových nastavení | Výběr nastavení pro studenty; každé ověřeno v JASP 0.99 |
| Základní operace: dataset po importu, nastavení metadat | Automatické určení úrovně měření, změna typu, Name/Long name/Description, popisky hodnot | Převzato jako osnova pododdílu o proměnných, vlastní text a snímky |
| Rekódování položek; výpočet celkového skóru; kontrola chybějících odpovědí a selekce případů; početní a logické operace pro filtry | Compute column s R kódem, `rowMeans`, `rowSums(is.na(...))`, filtr v Label editoru, relační a logické operátory | Podle pokynu autora vynecháno; z oddílu o chybění převzata jen myšlenka `is.na()` pro kontrolu chybějících údajů (s jiným příkladem) |
| Základní deskriptivní statistika | Descriptive Statistics podle úrovně měření, Frequency tables, Distribution plots, Q–Q grafy, přehled statistik, Likert plots, Split a boxploty | Osnova oddílu o popisných statistikách; Likert ploty vynechány |

**Prostudováno (2026-12-07):** celý text všech oddílů z XML dokumentu; obrázky jen výběrově (obrázek 1: okno proměnné; obrázek 10: dialog Descriptive Statistics). Obrázky jsou ořezané výřezy okna JASP bez značek.

**Použití:** [kapitola 11](../kapitoly/11-zaklady-jasp.md#mapa-kapitola-11) — úvod, nastavení, proměnné a popisné statistiky; rozsah převzetí podle [R91](../rozhodnuti/kapitola-11.md#r91-kapitola-11). Text kapitoly je vlastní a snímky jsou nové, pořízené v JASP 0.99 na datech učebnice. **Odchylka:** podklad doporučuje zapnout v Preferences volbu Display exact p-values; kapitola ji nechává vypnutou, protože JASP 0.99.0 s ní píše *p*-hodnoty ve vědeckém zápisu ([upřesnění R91](../rozhodnuti/kapitola-11.md#r91-upresneni-2026-12-07)).

**Neověřeno:** zbylých 20 obrázků nebylo prohlédnuto jednotlivě; tvrzení o oddílech, které kapitola nepoužívá (rekódování, filtry, Likert ploty), nebyla ověřována v programu.

## Související karty kapitol

[Kapitola 11](../kapitoly/11-zaklady-jasp.md#mapa-kapitola-11).
