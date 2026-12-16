# Základy statistiky pro psychology

Česká učebnice pro jednosemestrální kurz statistiky ve druhém ročníku
bakalářského studia psychologie. Předpokládá matematiku na úrovni základní
školy a nevyžaduje znalost R ani programování. Výklad propojuje statistické
uvažování s psychologickými příklady a cvičeními se sbaleným řešením.

**[Otevřít webovou učebnici](https://reckak.github.io/statistics-for-psychology/)**

Kniha obsahuje deset výkladových kapitol, kapitolu o práci v JASP, kapitolu
s otázkami k procvičení před testem, společnou literaturu a tři
průběžně doplňované přehledy: slovníček, značení a vzorce a funkce Excelu.
Každá výkladová kapitola má jeden excelový sešit se vstupy k příkladům
a cvičením. Podrobný obsah a návaznosti zachycuje [mapa knihy](docs/OSNOVA.md),
pokrytí daty [přehled sešitů](docs/DATA.md).

## Práce s projektem

Projekt používá [Quarto Book](https://quarto.org/docs/books/). Pro sestavení
webu potřebujete Quarto a R dostupné jako `Rscript`; ověřené verze jsou
Quarto 1.9.38 a R 4.5.1. Další balíčky R nejsou potřeba. R vytváří grafy
a slouží k interním kontrolám; jeho kód se studentům nezobrazuje.

Otevřete kořenovou složku projektu (například v RStudiu). Pro náhled
s průběžným obnovováním spusťte:

```sh
quarto preview
```

Celou knihu sestavíte příkazem:

```sh
quarto render
```

Výstup je v `_book/`, vstupní stránka v `_book/index.html`. Při přenosu
zachovejte celou složku včetně podpůrných souborů. Generované HTML neupravujte
ručně. Podrobné postupy a další závislosti jsou v [provozním návodu](docs/PROVOZ.md).

## Uspořádání

| Umístění | Účel |
|---|---|
| `index.qmd`, `quarto/` | Úvod, výkladové kapitoly, literatura a studentské přehledy. |
| `data/` | Studentské sešity `kapitola_NN.xlsx`; data kapitoly 11 v `data/kapitola_11/` (`jasp/` s řešením v `jasp/reseni/`, kopie dat ve `spss/` a `csv/`, vše ke stažení z kapitoly 11); ostatní CSV slouží pouze interně a do webu se nekopírují. |
| `scripts/`, `quarto/_verification/` | Generátory a kontrolní skripty. |
| `plugins/` | Zdroj instrukcí, metadat a loga AI tutora; kapitoly se do instalačního archivu exportují ze zdrojů knihy. |
| `_quarto.yml`, `assets/`, `references.bib` | Konfigurace knihy, vzhled a bibliografické údaje. |
| `docs/`, `AGENTS.md` | Autorská dokumentace a pravidla práce. |
| `.github/workflows/book.yml` | Automatické sestavení, kontroly a publikování. |

Neveřejné podklady v `sources/` nejsou součástí repozitáře ani webu
a nejsou potřeba pro čtení, cvičení nebo sestavení knihy. Generované
výstupy a dočasné soubory se do Gitu neukládají.

## Dokumentace pro autory

| Dokument | Kdy jej použít |
|---|---|
| [AGENTS.md](AGENTS.md) | Pravidla tvorby, revizí, ověřování a práce s Gitem. |
| [PROVOZ.md](docs/PROVOZ.md) | Příkazy, závislosti, sestavení, kontroly a publikování. |
| [OSNOVA.md](docs/OSNOVA.md) | Obsah a návaznosti; karty kapitol a oddělený plán pokračování. |
| [DATA.md](docs/DATA.md) | Pokrytí příkladů a cvičení datovými sešity. |
| [SLOVNIK.md](docs/SLOVNIK.md) | Platné termíny, alternativy a významové hranice. |
| [ZDROJE.md](docs/ZDROJE.md) | Podklady, přesné lokátory a rozsah jejich ověření; odkazy do `sources/` jsou místní. |
| [ROZHODNUTI.md](docs/ROZHODNUTI.md) | Schválené volby, platnost a odkazy na doklady. |
| [PREZENTACE.md](docs/PREZENTACE.md) | Pravidla prezentací, poznámek a doprovodných cvičení. |
| [TEXT2SPEECH.md](docs/TEXT2SPEECH.md) | Scénáře a doprovodné audio k prezentacím, pouze na výslovné vyžádání. |
| [PREZENTACE_S_VYKLADEM.md](docs/PREZENTACE_S_VYKLADEM.md) | Webové stránky se snímky, poznámkami a synchronizovaným zvukovým výkladem, pouze na výslovné vyžádání. |
| [AITUTORS.md](docs/AITUTORS.md) | Pravidla tvorby, vydání a ověřování AI tutorů pro ChatGPT, Claude a Gemini. |
| [Autorská historie](quarto/README.md) | Provedené změny, výsledky kontrol a jejich omezení. |

## Provozní návody

- [Export AI tutora](docs/PROVOZ.md#export-ai-tutora) — plugin s kapitolami 1–6 a celými aktuálními přehledy, bez nahrávání materiálů studenty.
- <a id="ruční-pdf-vybrané-kapitoly"></a>[Pracovní PDF kapitoly](docs/PROVOZ.md#ruční-pdf-vybrané-kapitoly) — pouze na vyžádání; ověřen export kapitol 3–10.
- [PDF celé učebnice](docs/PROVOZ.md#pdf-cele-ucebnice) — sestavení na vyžádání a zveřejnění ve vydání `ucebnice-pdf`, na které odkazuje úvod knihy.
- <a id="kontroly-a-github"></a>[Kontroly dokumentace, webu a výpočtů](docs/PROVOZ.md#kontroly-a-github).
- <a id="obnova-sešitů-a-podkladů-kapitol-16"></a>[Obnova sešitů](docs/PROVOZ.md#obnova-sešitů-a-podkladů-kapitol-17) — vyžaduje místní český desktopový Excel pro Windows.
- <a id="zdroje-a-průběh-sestavení"></a>[Generátory a průběh sestavení](docs/provoz/sesity.md#zdroje-a-průběh-sestavení).
- <a id="ověření-obsahu-a-vzhledu"></a>[Kontrola dat a náhledy sešitů](docs/provoz/sesity.md#ověření-obsahu-a-vzhledu).
- <a id="publikování-na-github-pages"></a>[Publikování na GitHub Pages](docs/PROVOZ.md#publikování-na-github-pages).

Změny se předkládají prostřednictvím PR z tematické větve `codex/`.
Sloučení do `main` provádí autor projektu.

## Licence

Text učebnice včetně vlastních obrázků, cvičení, datových sešitů, prezentací
a autorské dokumentace je k dispozici pod licencí [CC BY 4.0](LICENSE-TEXT.md).
Zdrojový kód, tedy skripty, kontroly, filtry, konfigurace a styly a skripty
webu, je pod [licencí MIT](LICENSE). Žádná z obou licencí se nevztahuje
na materiály třetích stran; jejich seznam uvádí [LICENSE-TEXT.md](LICENSE-TEXT.md#materiály-třetích-stran).
