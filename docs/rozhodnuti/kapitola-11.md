# Dohody k programu JASP

[Registr rozhodnutí a aktuální platnost](../ROZHODNUTI.md) · [Pravidla evidence](../../AGENTS.md#evidence-rozhodnuti)

Níže jsou zachovány původní záznamy schválených voleb, jejich důvody a doklady. Aktuální platnost a hlavní místo údržby určuje řádek v registru; nová schválená změna dostane vlastní datovaný doklad.

<a id="r90-datasety-jasp"></a>

## R90 — Datasety JASP pro kapitolu 11

*[Aktuální platnost a hlavní místo pravidla](../ROZHODNUTI.md#r90-datasety-jasp). Původní záznam dohody:*

**Stav:** schváleno 2026-12-04. **Rozsah:** datové soubory pro kapitolu, která ukáže základní analýzy a testy z kapitol 6–10 v programu JASP. Směr kapitoly určil autor; její text, rozsah, termíny, cvičení a zveřejnění souborů na webu schváleny nejsou.

**Schválené vymezení**

- **Pokryté postupy:** test jednoho podílu; rozdíl dvou nezávislých a dvou závislých podílů; dobrá shoda pro více než dvě kategorie; nezávislost a homogenita; Fisherův test; McNemarův a znaménkový test; jednovýběrový, párový a nezávislý *t*-test včetně porovnání skupin v rozdílu dvou měření; Pearsonův, Spearmanův a Kendallův koeficient (τ<sub>b</sub>).
- **Uspořádání:** osm tematických studií, jeden řádek je jeden člověk: `ochutnavka_caje`, `dotaznik_studentu`, `pilotni_studie`, `nazor_na_statistiku`, `spanek_tiz_studenti`, `spanek_dve_skupiny`, `trenink_pozornosti`, `uzkost_a_vykon`.
- **Původ čísel:** autorská data sešitů kapitol 7–10, výsledky shodné s knihou, kde to jde. Tabulky četností se rozepisují na jednotlivé lidi; z průměrů a směrodatných odchylek se individuální hodnoty nesestavují. Nově vytvořené je jen spojení částí, které v knize patřily jiným lidem, a ochutnávka se čtyřmi šálky k výsledku 30 z 80.
- **Dvě verze:** data bez úprav v `data/jasp/` a verze s vypočítanými sloupci a hotovými analýzami v `data/jasp/reseni/`.
- **Výjimka z jediného sešitu na kapitolu:** data pro práci v JASP se předávají jako soubory `.jasp`. Pro ostatní kapitoly pravidlo jediného sešitu platí dál.
- **Postupy, které nabídka JASP neobsahuje:** McNemarův a znaménkový test přesně binomickým testem s π₀ = 0,5 na vypočítaném sloupci, v němž mají dvojice beze změny prázdnou hodnotu.

**Důvody:** známá data a výsledky umožní studentům ověřit si výstup programu proti ručnímu výpočtu a Excelu. Autorská data nevyžadují řešení licencí ani citací převzatých souborů. Generátor čte čísla z vydaných sešitů, aby neměla druhou kopii.

**Podoba:** datové soubory se zapisují ve formátu JASP 0.95.4 (archiv 5), v němž je i autorův vzor, aby je otevřela i starší verze. Řešení ukládá přímo JASP, který je spočítal (0.99.10, archiv 6).

**Doklad:** autor 2026-12-04 zadal výčet postupů a vzorový soubor a doplnil: „můžeš se inspirovat daty v učebnici“. Na otázky zvolil „Několik studií (doporučeno)“, „Shodné, kde to jde (doporučeno)“ a „Data + verze s řešením“ a k verzi s řešením dodal: „Pokud by nešla, vytvořím ji klidně já sám“. Plán s tabulkou osmi souborů, výjimkou ze sešitů a náhradou McNemarova a znaménkového testu schválil téhož dne. Provedení a výsledky kontrol eviduje [autorská historie](../../quarto/README.md#datasety-jasp); soubory, původ a cílové výsledky [přehled dat](../DATA.md#datasety-jasp).

**Nahrazuje:** stav „po kapitole 10 není schválen žádný plán“ v [plánu pokračování](../kapitoly/plan-pokracovani.md#plan-dalsi-kapitoly) jen v bodě směru kapitoly 11.

<a id="r90-upresneni-2026-12-04"></a>

### Upřesnění 2026-12-04: verze JASP

**Stav:** schváleno 2026-12-04. Kapitola 11 vychází z JASP 0.99.10; řešení pro 0.95.4 se nepřipravují. **Důvod:** řešení jsou v 0.99.10 hotová a analýza Two Proportions, která v 0.95.4 chybí, dává přímo interval pro rozdíl podílů. **Doklad:** na otázku „Zůstaneme u 0.99.10?“ autor odpověděl „Ano, zůstat u 0.99.10“.
