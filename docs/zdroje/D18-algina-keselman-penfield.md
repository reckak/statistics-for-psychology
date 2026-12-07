<a id="d18"></a>

# D18 — Algina, Keselman a Penfield: interval pro *d* při nestejných rozptylech

[Rozcestník zdrojů](../ZDROJE.md) · [Mapa kapitol](../OSNOVA.md) · [Společné nálezy a historie](HISTORIE.md#interval-d-2026-12-07)

Odkazy na originál v `sources/` jsou místní a vyžadují neveřejné podklady. Stav prostudování a omezení určují záznamy níže.

**Soubor:** [algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf), 13 stran PDF: PDF 1 je titulní list repozitáře Wayne State University, s. 2–13 na PDF 2–13 (tištěná strana = strana PDF), SHA-256 `c572dca9de72ffbe`. Článek je volně dostupný (open access, [stránka časopisu](https://jmasm.com/index.php/jmasm/article/download/222/219)); stažen a uložen 2026-12-07 jako podklad k opravě intervalu pro *d* v kapitole 8. Kontrola týž den z textové vrstvy (`pdftotext -layout`); vzorce na s. 3–5 jsou v textové vrstvě rozdělené do řádků, jejich význam byl ověřen přepočtem v R.

**Identita:** Algina, J., Keselman, H. J., & Penfield, R. D. (2006). Confidence intervals for an effect size when variances are not equal. *Journal of Modern Applied Statistical Methods, 5*(1), 2–13. DOI [10.22237/jmasm/1146456060](https://doi.org/10.22237/jmasm/1146456060). Ročník, číslo a strany v záhlaví s. 2, DOI a autoři v záznamu Scite a na stránce repozitáře; bibliografický záznam `algina2006` v `references.bib`.

| Lokátor | Obsah a využití |
|---|---|
| [s. 2–3 (PDF 2–3)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=2) | Úvod: Glass standardizuje směrodatnou odchylkou kontrolní skupiny, při nestejných rozptylech lze použít směrodatnou odchylku kterékoli skupiny (Glass, McGaw a Smith, 1981); přesný interval z necentrálního *t* platí jen pro společnou směrodatnou odchylku a shodné rozptyly. |
| [s. 3–4 (PDF 3–4)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=3) | δ<sub>j</sub> s jmenovatelem σ<sub>j</sub>; přibližný interval z necentrálního *t* nepředpokládá shodné rozptyly, ale normalitu. Při zešikmeném rozdělení spolu rozdíl průměrů a *S*<sub>1</sub> souvisejí, odhad je zkreslený a interval nemusí platit (s. 4). **Citováno v kapitole 8 (s. 4).** |
| [s. 4–5 (PDF 4–5)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=5) | Odvození: statistika $(\bar Y_2-\bar Y_1)/\big(S_1\sqrt{1/n_1+S_2^2/(n_2S_1^2)}\big)$ má necentrální *t*-rozdělení s $n_1-1$ stupni volnosti; meze intervalu pro parametr necentrality se násobí $\sqrt{1/n_1+S_2^2/(n_2S_1^2)}$. Interval je přibližný, protože násobek je náhodná veličina. **Citováno v kapitole 8 (s. 5); výpočet `ch8_sk_akp` ve `scripts/kapitola_08.R`.** |
| [s. 6 (PDF 6)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=6) | Studie 1: $n_1=n_2=20$–100, δ 0–1,6, čtyři rozdělení g-and-h (normální, exponenciální tvar, souměrné s těžkými chvosty, zešikmené s těžkými chvosty), poměr populačních rozptylů skupiny 2 a skupiny 1 roven 4, 5 000 opakování. Nerovnoměrné velikosti skupin studie 1 nezahrnuje. |
| [s. 7, tab. 1 na s. 8 (PDF 7–8)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=7) | Při normálním rozdělení pokrytí necentrálního intervalu 0,945–0,959; u nenormálních rozdělení s rostoucím δ klesá (při δ = 1,6 až na 0,749), na velikosti výběru téměř nezávisí. **Citováno v kapitole 8.** |
| [s. 7–11 (PDF 7–11)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=9) | Studie 2 a 3: percentilový bootstrap pro δ<sub>1</sub> selhává; robustní velikost účinku s useknutými průměry a winsorizovaným rozptylem s bootstrapem má pokrytí 0,939–0,969. Kapitola tato rozšíření nepoužívá. |
| [s. 11–12 (PDF 11–12)](../../sources/ostatn%C3%AD%20zdroje/algina-keselman-penfield-2006-confidence-intervals-effect-size-unequal-variances.pdf#page=11) | Závěr: klasický přístup s intervalem z necentrálního *t* má při zešikmených datech špatné pokrytí; autoři doporučují robustní parametr. |

**Použití v kapitole 8 (2026-12-07):** [nepovinné rozšíření o intervalu pro *d*](../../quarto/kapitola_08.qmd#rozsireni-interval-d) cituje s. 5 (necentrální interval bez předpokladu shodných rozptylů, pro variantu B (−0,09; 2,08)), s. 4 (zkreslení *d* při zešikmeném rozdělení) a s. 7 s tab. 1 na s. 8 (pokrytí při normalitě a nenormalitě). Rozhodnutí [R92](../rozhodnuti/kapitola-08.md#r92-interval-d-nestejne-rozptyly); karta kapitoly: [kapitola 8](../kapitoly/08-porovnani-dvou-prumeru.md#mapa-kapitola-08). Interval pro variantu B je spočítán v R funkcí `pt()` s parametrem necentrality a ověřen v `quarto/_verification/check-chapter-08.R`.

**Vlastní simulace (2026-12-07, mimo článek):** pro uspořádání varianty B ($n_1=30$, $n_2=12$, $\mathrm{σ}_2/\mathrm{σ}_1=1{,}76$, normální data, 20 000 opakování) zachycoval tento interval populační hodnotu v 93,8–94,3 % případů, Bonettův přibližný interval ([E12](E12-bonett-2008.md#e12-bonett-2008)) v 94,5–95,0 % a Howellův vzorec ([U01](U01-howell.md#revize-08-20261207)) jen v 79–84 %. Postup a výsledky uvádí [záznam historie](HISTORIE.md#interval-d-2026-12-07).

**Neověřeno:** Algina, Keselman a Penfield (2005a, 2005b), Glass, McGaw a Smith (1981) a další citovaná literatura nebyly čteny. Simulace autorů nebyly opakovány; vlastní simulace pokrývá jen normální data a uvedené uspořádání.

## Související karty kapitol

[Kapitola 8](../kapitoly/08-porovnani-dvou-prumeru.md#mapa-kapitola-08).
