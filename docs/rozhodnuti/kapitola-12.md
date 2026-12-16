# Dohody ke kapitole 12

[Registr rozhodnutí a aktuální platnost](../ROZHODNUTI.md) · [Pravidla evidence](../../AGENTS.md#evidence-rozhodnuti)

Níže jsou zachovány původní záznamy schválených voleb, jejich důvody a doklady. Aktuální platnost a hlavní místo údržby určuje řádek v registru; nová schválená změna dostane vlastní datovaný doklad.

<a id="r94-procvicovani"></a>

## R94 — Kapitola 12: procvičování před zápočtovým testem

*[Aktuální platnost a hlavní místo pravidla](../ROZHODNUTI.md#r94-procvicovani). Původní záznam dohody:*

**Stav:** schváleno 2026-12-15. **Rozsah:** kapitola 12 s otázkami ke kapitolám 1–10, její interaktivita a zvláštní pravidla tvorby otázek.

**Schválené vymezení**

- **Účel a rozsah:** otázky stejných typů jako na zápočtovém testu (bez Excelu a kalkulačky), uspořádané jen po kapitolách, bez smíšeného testu. Počet podle rozsahu kapitoly, v každé kapitole polovina uzavřených a polovina otevřených; celkem 57 a 57. Skutečné testové otázky do veřejné knihy nepatří.
- **Uzavřené otázky:** pět možností A–E, jedna správná; podobná délka a stavba, distraktory z konkrétních omylů. Pozice správné odpovědi byla vylosována před psaním (A 11, B 11, C 11, D 12, E 12).
- **Otevřené otázky:** odpověď jednou až třemi větami, i výpočetní. Výpočet zpaměti s „pěknými“ čísly; obtížná má být volba vztahu, ne počítání.
- **Kvantily:** jen celé násobky směrodatné odchylky. Řešení počítá s pravidlem 68–95–99,7 (chvosty 16 %; 2,5 %; 0,15 %) a uznává i 15,9 %; 2,3 %; 0,1 % z kapitoly 4. U 95% intervalu se násobí dvěma místo 1,96. Kvantily *t* a chí-kvadrát uvádí zadání.
- **Zaměření:** většina otázek ověřuje porozumění, ne znalost definic.
- **Nové příklady:** studie ani proměnné z kapitol 1–11 se neopakují. Výjimkou jsou standardní škály, které jsou samy učivem.
- **Interaktivita:** uzavřená otázka dá po kliknutí okamžitou vazbu (správná zeleně, chybná červeně s vysvětlením omylu, které neprozradí správnou odpověď). U otevřené jsou „Ukázat nápovědu“ a „Ukázat řešení“ ve výchozím stavu sbalené. Vlastní skript bez knihoven; odpovědi se neukládají ani neodesílají.

**Výjimky z běžné podoby kapitoly:** kapitola nezavádí učivo, proto nemá Shrnutí ani datový sešit a otázky stojí v oddílech podle kapitol, ne na konci. Vazba zbarvením doplňuje společné pravidlo o sbaleném řešení, nenahrazuje je: každá otázka má i blok „Ukázat řešení“. V PDF celé knihy stojí nápověda na začátku řešení.

**Důvody:** dosavadní cvičení jsou delší a často vyžadují kalkulačku nebo Excel, takže na formát testu nepřipravují. Nové příklady brání tomu, aby student odpovídal podle paměti na výklad. Okamžité vysvětlení chyby bez prozrazení odpovědi vede k dalšímu pokusu.

**Doklad:** autor zadal kapitolu 2026-12-15 včetně formátu, obtížnosti a rozdělení práce podle kapitol. Na otázky zvolil „Podle rozsahu kapitoly“, „Uznat obojí“, „Jen po kapitolách“ a povolil výpočty s kombinačním číslem, pravděpodobností, testy a intervaly, tabulkami četností, variabilitou a korelací. První plán vrátil s požadavkem na nové příklady a interaktivitu, upravený plán schválil téhož dne a doplnil: „druhy otázek (otevřená / uzavřená) by měly vycházet přibližně půl na půl“. Skutečný obsah eviduje [karta kapitoly 12](../kapitoly/12-procvicovani.md#mapa-kapitola-12), provedení a kontroly [autorská historie](../../quarto/README.md#kapitola-12-2026-12-15).

<a id="r94-doplneni-2026-12-15"></a>

### Doplnění R94 — 2026-12-15

**Upřesnění:** kapitola má nově 63 uzavřených a 63 otevřených otázek; šest nových dvojic zachovává poměr napůl v každé kapitole. Pozice správných odpovědí nových uzavřených otázek byly opět vylosovány. Platí dále:

- **Starší testové otázky** ([C10](../zdroje/C10-starsi-testy.md#c10)) smějí sloužit jen jako námět, co ověřovat. Kontext, znění i možnosti jsou vlastní; skutečné testové otázky se do repozitáře nepřebírají.
- **Obrázkové otázky ke korelaci:** popis vztahu v bodovém grafu (směr, těsnost, lineární, monotónní, nebo nemonotónní tvar) a odhad Pearsonova *r* z grafu s tolerancí ±0,15. Grafy kreslí skript z modelových dat; textová alternativa popisuje osy, ne tvar vztahu, aby neprozradila odpověď.
- **Tabulka vztahů** obsahuje i podmínku nezávislosti jevů, $P(A\mid B)=P(A)$, ekvivalentně $P(A\cap B)=P(A)\times P(B)$; navazuje na ni dvojice otázek v kapitole 5.
- **Zadání uzavřené otázky neprozrazuje postup, jehož volbu otázka ověřuje**, například že se interval počítá ze směrodatné chyby.

**Doklad:** autor 2026-12-15 upozornil, že otázka 69 (nyní 77) má „až moc velkou nápovědu“, a požádal o zařazení souboru `starsi_testy.txt` do mapy zdrojů a o posouzení, zda se jeho otázkami „nechat inspirovat pro přidání dalších otázek“; plán se čtyřmi dvojicemi schválil. Během práce doplnil: „zvaž také, jestli do vzorců nepřidat rovnici na ověření závislosti/nezávislosti a jeden navazující příklad“ (na otázku zvolil „Dvojice otázek“) a „U korelací bych také zvážil obrázkové otázky, např popsat vztah na obrázku z hlediska těsnosti, linearity/monotónnosti a směru. nebo odhadnout korelaci z obrázku s nějakou tolerancí.“ Toleranci ±0,15 zvolila tato práce; autor ji výslovně neschvaloval.

<a id="r94-doplneni-2026-12-16"></a>

### Doplnění R94 — 2026-12-16

**Rozsah a důvod.** Zachovat všech 126 dosavadních otázek a doplnit dvě dvojice, celkem tedy 65 uzavřených a 65 otevřených otázek. V kapitole 6 vedle významu síly ověřit, jak se mění s velikostí skutečného rozdílu, velikostí výběru, variabilitou a hladinou významnosti. V kapitole 10 vedle chyby přepisu procvičit rozpoznání vlivu jednoho bodu na Pearsonovo *r* ve třech grafech a odůvodněný postup při práci s odlehlým pozorováním včetně zprávy o výsledcích. Rozhodující je úsudek bez náročného počítání.

**Doklad.** Autor navrhl obě dvojice a na otázku, zda je zapracovat přímo do kapitoly, odpověděl „Ano, přidat obě dvojice a zachovat všech 126 dosavadních otázek.“ [Aktuální obsah](../kapitoly/12-procvicovani.md#mapa-kapitola-12) a [kontroly](../historie/2026-12-16-kapitola-12.md#revize-kapitola-12-2026-12-16).

<a id="r94-pokryti-2026-12-16"></a>

### Doplnění R94 o procvičování kapitol 2, 5 a 9 — 2026-12-16

**Rozsah a důvod.** K dosavadním 130 otázkám přidat jednu dvojici ke kapitole 2 a po dvou ke kapitolám 5 a 9. Tyto kapitoly měly vzhledem k rozsahu učiva méně příležitostí k procvičení. Každá dvojice obsahuje jednu uzavřenou a jednu otevřenou otázku. [Karta kapitoly](../kapitoly/12-procvicovani.md#mapa-kapitola-12) uvádí konkrétní dovednosti.

**Doklad.** Na návrh deseti otázek k těmto třem kapitolám autor odpověděl „ok, přidej je“.
