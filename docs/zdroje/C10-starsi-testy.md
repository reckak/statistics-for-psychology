<a id="c10"></a>

# C10 — Starší testové otázky

[Rozcestník zdrojů](../ZDROJE.md) · [Mapa kapitol](../OSNOVA.md) · [Společné nálezy a historie](HISTORIE.md)

Odkazy na originály v `sources/` jsou místní a vyžadují neveřejné podklady. Stav prostudování a omezení určují záznamy níže.

**Soubor:** [starsi_testy.txt](../../sources/p%C5%99%C3%ADklady%20k%20procvi%C4%8Dov%C3%A1n%C3%AD/starsi_testy.txt), prostý text UTF-8, 373 řádků, SHA-256 `73387644db2d7e3f`, změna souboru 2026-12-15. Obsahuje 61 uzavřených otázek ze starších zápočtových testů: zadání, čtyři až šest možností a řádek `ANSWER:` s klíčem (A 13, B 19, C 14, D 15). Autorství a rok jednotlivých otázek soubor neuvádí. Lokátorem je číslo řádku se zadáním.

**Omezení použití:** jde o skutečné testové otázky. Podle [R94](../rozhodnuti/kapitola-12.md#r94-procvicovani) se nepřebírají do repozitáře ani na web, ani v upravené podobě; slouží jen jako námět, co a jakým typem otázky se zkoušelo. Tato karta proto uvádí jen témata a lokátory, ne znění otázek.

| Řádky | Téma | Kapitola knihy |
|---|---|---|
| 47, 194 | Části a vymezení statistiky | 1 |
| 278, 284, 290 | Úrovně měření; kategorie sloučená z obou okrajů | 1 |
| 121, 314, 350 | Druhy reliability (rozpůlení, paralelní formy) | 1, jen nepovinné rozšíření |
| 78, 296 | Vlastnosti histogramu a sloupcového grafu | 2 |
| 15, 21, 200 | Pořadí průměru, mediánu a modu při zešikmení | 3 |
| 72, 127, 212, 344 | Volba a odolnost ukazatelů polohy | 3 |
| 90, 133, 139, 176, 266, 272, 302, 338 | Ukazatele variability; rozptyl a směrodatná odchylka | 3 |
| 225, 230, 235, 240 | Porovnání mediánů a mezikvartilových rozpětí dvou malých souborů | 3 |
| 245 | Percentil | 3 |
| 332 | Exces a špičatost | 3 |
| 60, 169, 326 | Vlastnosti normálního rozdělení | 4 |
| 362, 368 | Srovnání výsledků na různých škálách pomocí *z* | 4 |
| 8, 66 | Chyby I. a II. druhu podle skutečného stavu | 6 |
| 218, 320 | Síla testu; kroky testování | 6 |
| 40, 84, 251 | Interval spolehlivosti, jeho šířka a vztah k testu | 7 |
| 151, 157, 163, 182, 188 | Parametrické a neparametrické testy; párový *t*-test | 8 |
| 34, 53, 96, 206 | Test chí-kvadrát a kontingenční tabulka | 9 |
| 1 | Sdílený rozptyl *r*² | 10, v knize není |
| 27, 102, 109, 115, 308 | Odlehlé hodnoty, interval pro *r*, síla vztahu, Spearmanův koeficient | 10 |
| 258 | Analýzy proveditelné jen s pořadím hodnot | 9–10 |
| 145, 356 | Psychodiagnostika | mimo kurz |

**Nálezy** (kontrola 2026-12-15 proti knize; originál beze změny):

- ř. 53: stupně volnosti tabulky R × S mají v klíči hodnotu min(R, S) − 1. Správně je (R − 1)(S − 1) a žádná z možností neplatí.
- ř. 169: podle knihy má normální rozdělení špičatost 3 (exces 0), takže kromě klíčové možnosti platí i tvrzení o špičatosti větší než 0.
- ř. 332: exces se zde vykládá jako „špičatost“ vrcholu. Kniha ho vykládá jako četnost vzdálených hodnot ([kap. 3](../../quarto/kapitola_03.qmd#sec-spicatost)).
- ř. 15, 21 a 200: pořadí průměru, mediánu a modu se podává jako pravidlo; kniha ukazuje i výjimku ([kap. 3](../../quarto/kapitola_03.qmd#sec-stred-tvar)).
- ř. 78 a 296: „stejná šířka sloupců“ jako nutná vlastnost histogramu neplatí pro nestejně široké intervaly, které kniha uvádí v rozšíření kapitoly 2.
- ř. 157–187: podmínky parametrických a neparametrických testů jsou zjednodušené, například „malé soubory → neparametrický test“. Kniha posuzuje předpoklady jinak (normalita rozdílů, výběrové rozdělení).
- ř. 27: otázka se odvolává na obrázek, který v souboru chybí. ř. 34 a 206: „experimentální“ četnosti místo pozorovaných.
- Starší terminologie „chyba I. typu“ (kniha: druhu) a „rozložení“. Řádky 34/206, 60/326 a 90/176 obsahují tutéž otázku.
- Mann-Whitneyho, Wilcoxonův a Kruskalův-Wallisův test (ř. 151, 258) ani sdílený rozptyl *r*² (ř. 1) kniha nevykládá.

**Rozsah čtení:** celý soubor přečten 2026-12-15. Klíč ověřen úvahou proti výkladu knihy; výpočty u ř. 225–244 přepočteny postupem kvartilů z kapitoly 3. Úplné nezávislé přepočítání všech otázek a dohledání původu otázek nebyly provedeny.

**Použití:** námět pro čtyři z pěti dvojic otázek doplněných 2026-12-15 do [kapitoly 12](../kapitoly/12-procvicovani.md#mapa-kapitola-12) s vlastními kontexty a zněním; přehled dvojic a doplněné vztahy uvádí karta kapitoly.

## Související karty kapitol

[Kapitola 12](../kapitoly/12-procvicovani.md#mapa-kapitola-12). Tematické vazby na kapitoly 1–10 uvádí tabulka výše.
