<a id="e12-bonett-2008"></a>

# E12 — Bonett (2008): interval pro *d* se směrodatnou odchylkou jedné skupiny

[Rozcestník zdrojů](../ZDROJE.md) · [Mapa kapitol](../OSNOVA.md) · [Společné nálezy a historie](HISTORIE.md#interval-d-2026-12-07)

Externí podklad; v `sources/` není. **Text článku nebyl čten**: je v placeném přístupu (APA PsycNet) a Scite poskytuje jen abstrakt. Vzorec je proto doložen jen nepřímo, autorovou implementací v R a jeho učebnicí (viz níže). Tištěná podoba vzorce, číslo rovnice a strana zůstávají neověřené; kapitola proto cituje článek bez lokátoru.

**Identita:** Bonett, D. G. (2008). Confidence intervals for standardized linear contrasts of means. *Psychological Methods, 13*(2), 99–109. DOI [10.1037/1082-989X.13.2.99](https://doi.org/10.1037/1082-989X.13.2.99), PMID 18557680. Ročník, číslo, strany a DOI ověřeny 2026-12-07 v záznamu Scite (Crossref) a v PubMedu; bibliografický záznam `bonett2008` v `references.bib`. Podle abstraktu článek odvozuje intervaly pro standardizované lineární kontrasty průměrů v uspořádání mezi subjekty, uvnitř subjektů i smíšeném; nevyžadují shodné populační rozptyly a při nestejných rozptylech fungují lépe než dosavadní postupy.

**Nepřímé doklady vzorce (2026-12-07):**

| Podklad | Lokátor | Obsah |
|---|---|---|
| Balík R statpsych 2.0.0 (D. G. Bonett, CRAN, zveřejněno 2026-07-11, GPL-3) | funkce `ci.stdmean2` v souboru `R/statpsych1.R` ([zrcadlo CRAN na GitHubu](https://raw.githubusercontent.com/cran/statpsych/master/R/statpsych1.R)); nápověda cituje Bonett (2008) a oddíl 2.4 učebnice | Pro standardizér skupiny 1: odhad $(m_1-m_2)/s_1$, směrodatná chyba `sqrt(est3^2/(2*df1) + 1/df1 + v2/(df2*v1))`, tedy $\sqrt{d^2/(2(n_1-1))+1/(n_1-1)+s_2^2/(s_1^2(n_2-1))}$, interval $d\pm z_{1-α/2}\,s_d$; korekce zkreslení $1-3/(4(n_1-1)-1)$ jen pro bodový odhad. Příklad v kódu `ci.stdmean2(.05, 20.9, 19.1, 3.85, 3.19, 50, 50)` uvádí pro skupinu 1 hodnoty 0,4675; SE 0,19144; 0,0923; 0,8427. Kód čten přes zrcadlo, balík nebyl instalován ani spuštěn. |
| Bonett, D. G. (2021). *Statistical methods for psychologists, Volume 1* (verze 2.0), [volné PDF na autorově webu](https://dgbonett.sites.ucsc.edu/statistical-methods-for-psychologists/) | oddíl 2.4, s. 57–59 (PDF 65–67; tištěná strana = PDF − 8; staženo 2026-12-07, 257 stran, otisk `a6d8b0ceef3fcfaa`, do `sources/` neuloženo) | Standardizér jedné skupiny lze použít v experimentálním i neexperimentálním uspořádání; v experimentu obvykle směrodatná odchylka kontrolní skupiny; interpretaci nestejné rozptyly neovlivňují (s. 58–59). Intervaly počítá `ci.stdmean2`; vzorec pro tento standardizér učebnice netiskne. Korekce zkreslení $1-3/(4n_j-5)$ se do výpočtu intervalu nepoužívá (s. 59). |

**Nezávislé ověření (2026-12-07):** vlastní přepočet v R reprodukuje příklad ze statpsych na všechna uvedená desetinná místa (kontrola v `quarto/_verification/check-chapter-08.R`). Simulace pro uspořádání varianty B kapitoly 8 (normální data, 20 000 opakování) dala pokrytí 94,5–95,0 %; při shodných rozptylech a 10 lidech ve skupině je interval mírně konzervativní (96,0–96,7 %). Postup a srovnání s Howellovým vzorcem a intervalem podle [D18](D18-algina-keselman-penfield.md#d18) uvádí [záznam historie](HISTORIE.md#interval-d-2026-12-07).

**Použití v kapitole 8 (2026-12-07):** vzorec pro $s_d$ v [nepovinném rozšíření o intervalu pro *d*](../../quarto/kapitola_08.qmd#rozsireni-interval-d), v buňce `Klasicky_test` B22 sešitu a v [přehledu značení](../../quarto/znaceni.qmd#znak-s-d). Rozhodnutí [R92](../rozhodnuti/kapitola-08.md#r92-interval-d-nestejne-rozptyly); karta kapitoly: [kapitola 8](../kapitoly/08-porovnani-dvou-prumeru.md#mapa-kapitola-08).

**Neověřeno a další krok:** tištěný vzorec, číslo rovnice a strana v článku, simulace v článku a doporučení autora pro malé skupiny. Pokud autor doplní PDF článku do `sources/`, zmapovat ho jako novou kartu D a v kapitole doplnit lokátor.

## Související karty kapitol

[Kapitola 8](../kapitoly/08-porovnani-dvou-prumeru.md#mapa-kapitola-08).
