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

<a id="r90-upresneni-2026-12-09"></a>

### Upřesnění 2026-12-09: formáty SPSS a CSV a složka kapitoly

**Stav:** schváleno 2026-12-09. **Rozsah:** data kapitoly 11 jsou ve složce `data/kapitola_11/` s podsložkami podle formátu: `jasp/` (data a v `jasp/reseni/` verze s řešením), `spss/` a `csv/`. Ve formátech SPSS (`.sav`) a CSV jsou jen data bez řešení, se stejnými názvy souborů, proměnnými a kódy jako soubory `.jasp`. Výjimka z jediného sešitu na kapitolu a ze zákazu souběžných CSV pro studenty se tím rozšiřuje na tyto kopie; pro ostatní kapitoly platí dál.

**Důvod:** záloha pro případ, že by soubor `.jasp` nešel otevřít (například v jiné verzi JASP), a možnost práce v jiném programu.

**Realizační volby (nejsou samostatně schválené):** CSV s čárkou jako oddělovačem, desetinnou tečkou, kódováním UTF-8, číselnými kódy kategorií a prázdnou buňkou pro chybějící údaj; soubor SPSS navíc s titulky proměnných, popisky kategorií, úrovněmi měření a popisem souboru i proměnných v dokumentu souboru. Kopie se v kapitole nabízejí v tabulce 11.1 sloupcem „Další formáty“ a krátkou poznámkou v odstavci „Data k práci“ nad ní.

**Doklad:** autor 2026-12-09: „Můžeš mi datasety ve složce data/jasp pro jistotu převést i do formátu SPSS (.sav) a csv? Stačí ty převést ty datasety bez řešení. V samotné složce data bych pro přehlednost vytvořil podsložku kapitola 11, a v ní vytvořil podložky podle formátu dat (jasp, spss, csv), přičemž pouze v podložce jasp by byla i podsložka "řešení".“ Název podsložky s řešením zůstal `reseni` (bez diakritiky jako ostatní cesty v repozitáři). Provedení a kontroly eviduje [autorská historie](../../quarto/README.md#formaty-dat-11).

<a id="r91-kapitola-11"></a>

## R91 — Kapitola 11 „Základy práce s JASP“

*[Aktuální platnost a hlavní místo pravidla](../ROZHODNUTI.md#r91-kapitola-11). Původní záznam dohody:*

**Stav:** schváleno 2026-12-07. **Rozsah:** text, snímky, soubory ke stažení a cvičení kapitoly 11; navazuje na datasety [R90](#r90-datasety-jasp).

**Schválené vymezení**

- **Název a cíl:** „Základy práce s JASP“. Student má podle kapitoly samostatně provést základní analýzy z kapitol 6–10 v JASP.
- **Pořadí:** co je JASP a jeho okno → otevření, uložení a přenos výsledků → nastavení (Preferences) → proměnné, chybějící údaje a vypočítaný sloupec → popisné statistiky a grafy → analýzy v pořadí kapitol knihy, přičemž analýzy téhož datasetu zůstávají u sebe (Fisherův test hned po jednovýběrovém *t*-testu, znaménkový test s párovým *t*-testem).
- **Struktura analýzy:** otázka a dataset, kde analýzu v JASP najít, význam voleb a zaškrtávacích políček, vysvětlení každého výstupu, interpretace a odlišnosti od knihy.
- **Převzetí z podkladu [D17](../zdroje/D17-jasp-docx.md#d17):** úvod, části okna, otevření dat, vybraná nastavení, úroveň měření a metadata proměnných, Descriptives. Vynechává se rekódování položek, celkové skóry, filtry a logické operátory a Likert grafy.
- **Chybějící údaje:** kapitola ukáže, že vyřazení případů kvůli chybění může zkreslit soubor. Při větším počtu chybějících údajů se pomocí `is.na()` vytvoří proměnná chybění a porovnají se lidé s chybějícími údaji a ostatní; při několika případech se jejich ostatní údaje prohlédnou přímo v datové matici. Formální typologie chybění se nezavádí.
- **Leveneův a Shapirův–Wilkův test:** vysvětlí se jako **doplňková informace** k Q–Q grafům, histogramům, šikmosti a excesu. O variantě *t*-testu nerozhoduje předběžný test (výchozí je Welchův test podle kapitoly 8), normalitu posuzujeme hlavně z Q–Q grafu.
- **Snímky obrazovky:** pořizuje je Claude v nainstalovaném JASP (anglické rozhraní, česká lokalizace neexistuje); důležité volby označuje červený rámeček, žlutá šipka s tmavým obrysem a číslo kroku. Snímky nesmějí ukazovat osobní údaje uživatele počítače.
- **Názvy v rozhraní:** anglicky přesně podle JASP a tučně, při prvním výskytu s českým významem; desetinnou tečku výstupu kapitola vysvětlí jednou.
- **Verze JASP:** kapitola vychází z instalovaného JASP 0.99.0 (sestavení 20. 10. 2026, okno About). Upřesnění R90 jmenovalo 0.99.10 podle tehdy nainstalovaného balíčku z Microsoft Store; autor řešení 2026-12-07 znovu uložil v 0.99.0 a kontroly výsledků prošly beze změny.
- **Soubory ke stažení:** datové soubory a soubory s řešením `.jasp` se zveřejní s kapitolou; výstupy `.html` zůstávají jen v repozitáři.
- **Názvy datasetů:** dvoumístná předpona podle pořadí použití v kapitole: `01_pilotni_studie`, `02_spanek_tiz_studenti`, `03_spanek_dve_skupiny`, `04_trenink_pozornosti`, `05_ochutnavka_caje`, `06_dotaznik_studentu`, `07_nazor_na_statistiku`, `08_uzkost_a_vykon` (dříve bez předpony).
- **Cvičení:** 6–8 úloh na stejných datech s jinou volbou či proměnnou než v příkladech; řešení se sbaleným blokem, postupem v JASP a čísly ověřenými v R.

**Důvody:** autor chce, aby student zvládl analýzy jen podle učebnice; snímky se značkami ukazují, co a kde zakliknout. Pořadí podle knihy navazuje na výklad, analýzy jednoho datasetu u sebe šetří přepínání souborů. Předpona v názvu souboru řadí soubory podle kapitoly.

**Doklad:** autor 2026-12-07 zadal název, pořadí, strukturu analýzy, používání snímků se značkami a vynechání rekódování. Na otázky zvolil „Pořídím je já (doporučeno)“, „Data i řešení (doporučeno)“, „Ano, 6–8 cvičení (doporučeno)“, „Vysvětlit a zasadit (doporučeno)“ a „Podle kapitol knihy (doporučeno)“. K plánu doplnil přejmenování datasetů podle pořadí použití, zařazení Fisherova testu hned po jednovýběrovém *t*-testu, pojetí Leveneova a Shapirova–Wilkova testu jako doplňkové informace a kontrolu chybějících údajů s funkcí `is.na()`; upravený plán schválil týž den.

**Nahrazuje:** v R90 bod „text kapitoly a zveřejnění na webu schváleny nejsou“ a v upřesnění R90 číslo verze 0.99.10; ostatní body R90 platí.

<a id="r91-upresneni-2026-12-07"></a>

### Upřesnění 2026-12-07: poznámky ve snímcích a přesné *p*-hodnoty

**Stav:** schváleno 2026-12-07, po zápisu R91.

- **Textové poznámky ve snímcích:** kromě rámečků, šipek a čísel kroků mohou snímky nést krátké textové poznámky se šipkou k prvku, k němuž se vztahují. Poznámka jen upozorní, čeho si všimnout; hodnoty a jejich výklad nese text kapitoly a textový popis obrázku.
- **Přesné *p*-hodnoty:** kapitola nedoporučuje zapnout v Preferences volbu **Display exact p-values** a snímky ji mají vypnutou. JASP 0.99.0 s ní píše všechny *p*-hodnoty ve vědeckém zápisu (např. 8.155×10⁻¹ místo .816); bez ní je píše na tři desetinná místa a malé hodnoty jako < .001, tedy jako APA. Podklad [D17](../zdroje/D17-jasp-docx.md#d17) volbu doporučuje; kapitola uvádí, proč ji nechat vypnutou.

**Doklad:** autor během pořizování snímků napsal: „ještě mě napadlo, že do screenshotů můžeš klidně psát i poznámky v textboxech se šipkami“. Na otázku, jaké nastavení přesných *p*-hodnot má kapitola doporučit, zvolil „Nechat vypnuté (doporučeno)“.

<a id="r91-upresneni-2026-12-08"></a>

### Upřesnění 2026-12-08: Glassovo delta a interval pro *d* u dvou nezávislých výběrů

**Stav:** schváleno 2026-12-08 při věcné a jazykové revizi kapitoly.

- **Interval ve zprávě:** zpráva o dvou nezávislých výběrech uvádí *d* = 1,00 vztažené ke skupině po běžném spánku s Bonettovým intervalem [−0,13; 2,13] převzatým z kapitoly 8 ([R92](kapitola-08.md#r92-interval-d-nestejne-rozptyly)), nikoli interval z JASP.
- **Glass' delta:** kapitola volbu jen zmíní a postup neukazuje. JASP standardizuje směrodatnou odchylkou skupiny, která je v pořadí druhá; referenční skupinu by bylo nutné přesunout na druhé místo v **Label editor**. Interval, který JASP k hodnotě uvádí, (0,28; 1,71), platí jen při shodných rozptylech.

**Důvody:** autor zjistil, že JASP tuto variantu spočítat umí, ale jen po neintuitivním prohození pořadí kategorií. Interval JASP odpovídá výpočtu z necentrálního *t*-rozdělení s $n-1$ stupni volnosti referenční skupiny a činitelem $\sqrt{1/n_1+1/n_2}$ (ověřeno v `check-chapter-11.R`), tedy předpokladu shodných rozptylů, který R92 v kapitole 8 opustil; nulu vylučuje, ačkoli Welchův interval pro rozdíl průměrů ji zahrnuje.

**Doklad:** autor k plánu revize napsal: „zjistil jsem, že to dokáže JASP vypočíst. Místo Cohenova d se musí vybrat Glassovo delta“ a doložil to snímky voleb, výstupu a tabulky popisků. Na otázku, který interval má být ve zprávě, zvolil „Bonettův z kapitoly 8 (doporučeno)“. K rozsahu úpravy napsal: „Pouze bych zmínil, že JASP taky umožňuje výpočet pomocí standardizace na základě směrodatné odchylky jen jedné ze skupin (Glassovo delta), ale že tento výpočet je správný pouze v případě shodného rozptylu a že je nutné referenční skupinu neintuitivně v editoru nastavit jako druhou v pořadí, proto to nebudeme dělat.“ Kapitola předpoklad shodných rozptylů vztahuje k intervalu; bodový odhad 8,00/7,97 na něm nezávisí.

<a id="r91-upresneni-2026-12-08-cisla"></a>

### Upřesnění 2026-12-08: vysvětlení čísel ve snímcích

**Stav:** schváleno 2026-12-08 po kontrole vykreslených snímků.

- **Číslované značky:** má-li snímek červená čísla kroků, musí být každé číslo vysvětleno. Vysvětlení je ve žlutém rámečku poznámky uvnitř snímku, pokud se do něj vejde a nepřekrývá důležité prvky. Jinak je v poznámce pod obrázkem.
- **Tabulka pod obrázkem:** tabulka voleb nebo položek výstupu s očíslovanými řádky, která následuje přímo za obrázkem, platí jako vysvětlení pod obrázkem; žlutý rámeček se pak do snímku nepřidává.

**Důvod:** u části snímků čísla vysvětlovala jen tabulka nebo odstavec mimo obrázek, nebo je nevysvětlovalo nic, takže student musel význam čísla dohledávat.

**Doklad:** autor po prohlédnutí kapitoly napsal: „když jsou jednotlivé prvky grafu očíslovány červenými čísly, měla by tato čísla být vysvětlena buď ve žlutém boxu v rámci grafu (pokud se do něj vejde a nepřekrývá důležité prvky nebo v poznámce pod grafem (pokud se žlutý box do grafu nevejde, protože by překrýval důležité prvky). U některých grafů to tak je, ale u jiných nikoli.“ Na otázku, zda u 13 snímků voleb a výstupů stačí tabulka s očíslovanými řádky přímo pod obrázkem, nebo se má doplnit žlutý rámeček, odpověděl: „Tabulka stačí“. Jak bylo pravidlo uplatněno, uvádí [historie](../../quarto/README.md#legendy-snimku-11).

<a id="r91-upresneni-2026-12-14"></a>

### Upřesnění 2026-12-14: popisky znaménka, sloupcový graf a Plot Builder

**Stav:** schváleno 2026-12-14 (odpovědi autora a schválený plán úprav).

- **Popisky znaménka:** vypočítaný sloupec `znamenko` souboru `02_spanek_tiz_studenti` má kategorie „běžný > krátký“ a „běžný < krátký“ místo „kladné“ a „záporné“. JASP řadí kategorie abecedně, výklad proto čte druhý řádek výstupu binomického testu.
- **Sloupcový graf:** povinný pododdíl [Sloupcový graf řádkových podílů](../../quarto/kapitola_11.qmd#sec-jasp-sloupcovy-graf) ukazuje graf **Frequency plots** analýzy **Descriptive Statistics** s volbou **Conditional proportions** a české popisky os v okně **Edit Image**. Cvičení 5 má navíc podúlohu f) s grafem pro pohlaví.
- **Plot Builder:** povinný pododdíl [Bodový graf s jitterem a přímkou v Plot Builderu](../../quarto/kapitola_11.qmd#sec-jasp-plot-builder) s výchozím jitterem a průhledností, přímkou **Linear** a pásem **SE**. Pás se vykládá jako nejistota polohy přímky, nikoli rozptyl bodů, a jeho výpočet se nevykládá. Při lineárním vztahu se přímka čte jako odhad podmíněného průměru proměnné na ose *y* podle hodnoty proměnné na ose *x*. Termín „regresní přímka“ kapitola nezavádí; zůstává jen ve vizualizaci podle [upřesnění R65](vizualizace-a-aplikace.md#r65-upresneni-2026-11-23-korelace).
- **Nové heslo:** [podmíněný průměr](../SLOVNIK.md#pojem-podmineny-prumer) (*conditional mean*) s prvním výkladem v kapitole 11.
- **Cvičení:** nové cvičení 7 „Bodový graf s jitterem: stres a kvalita spánku“; dosavadní cvičení 7 je nyní cvičení 8. Kapitola má 8 cvičení, tedy v rozsahu 6–8 podle R91.
- **Postup živé ukázky:** `presentations/kapitola_11/kapitola_11_ukazka_v_jasp.docx` se neupravuje a ponechává dřívější popisky znaménka.

**Důvody:** popisky kategorií přímo říkají, po kterém spánku byl skór vyšší, a student si nemusí pamatovat směr odečítání. Sloupcový graf podmíněných podílů porovná rozdělení kategorií mezi skupinami stejně jako řádková procenta z kapitoly 9. Bodový graf analýzy **Correlation** kreslí shodné body přes sebe, zatímco Plot Builder umí jitter a průhlednost z kapitoly 10 ([R86](kapitola-10.md#r86-prekryvani-bodu)). Pás kolem přímky JASP kreslí ve výchozím stavu, a student proto potřebuje vědět, co ukazuje.

**Doklad:** autor 2026-12-14 napsal: „V kapitole 11 By myslím bylo výmluvnější místo ifelse(bezny > kratky, "kladné", ifelse(bezny < kratky, "záporné", NA)) použít: ifelse(bezny > kratky, "běžný > krátký", ifelse(bezny < kratky, "běžný < krátký", NA)) Taky bych ukázal, jak vytvořit sloupcový graf pro srovnání skupin. A u korelací, jak vytvořit ty bodové grafy s jitterem a lineárním trendem“ a připojil snímky nastavení a výsledných grafů. Na otázku, zda Plot Builder zařadit povinně, zvolil „Povinný pododdíl (doporučeno)“. K pásu kolem přímky napsal: „Napsal bych, že pás ukazuje nejistotu polohy přímky, ne rozptyl bodů, a jeho výpočet kniha Zatím nevykládá. A že pokud je vztah lineární, lze to považovat za odhad podmíněného průměru proměnné na ose y v závislosti na hodnotě proměnné na ose x“. U postupu živé ukázky zvolil „Neupravovat“. Plán úprav s novým cvičením 7 a heslem podmíněný průměr schválil týž den.
