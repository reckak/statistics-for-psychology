# Doprovodné zvukové nahrávky k prezentacím

Tento dokument načti před tvorbou nebo úpravou scénáře pro syntézu řeči
a před generováním doprovodného audia. Platí společně s
[AGENTS.md](../AGENTS.md); podobu prezentací a poznámek určuje
[PREZENTACE.md](PREZENTACE.md). Doklad schválení postupu je v
[R53](rozhodnuti/postupy-a-dokumentace.md#r53-doprovodne-audio); značky snímků
a čtení čísel upravuje [R97](rozhodnuti/postupy-a-dokumentace.md#r97-scenare-bez-oznameni).

## Kdy audio připravovat

- Scénář i audio připravuj a aktualizuj pouze na výslovnou žádost uživatele.
  Běžná tvorba nebo revize kapitoly, prezentace či poznámek tuto práci
  automaticky nespouští. Ani změna podkladů sama neopravňuje k nové syntéze.
- Rozlišuj žádost o plán, scénář, krátkou ukázku a úplnou nahrávku.
  Požadavek na text neopravňuje k placenému převodu. Výslovný pokyn
  vytvořit nahrávku naopak není důvodem k dalšímu rutinnímu schvalování
  již zadaného rozsahu a vybraného hlasu.

## Podklady, rozsah a účel výkladu

- Použij aktuální prezentaci a její poznámky, případně příslušnou kapitolu.
  Prezentace určuje pořadí a vazbu na obrázky; vysvětlení dodávají
  podrobné poznámky v DOCX (u starších prezentací bez nich poznámky v PPTX),
  viz [dvě podoby poznámek](PREZENTACE.md#dve-podoby-poznamek).
  Přečti skutečné podklady, včetně relevantních grafů, tabulek a vzorců.
  Při věcném rozporu jej pojmenuj a vyřeš před syntézou dotčeného úseku;
  kvůli přípravě audia svévolně neměň kapitolu ani prezentaci.
- Respektuj zadaný rozsah snímků. Není-li určeno jinak, připrav pouze
  výkladovou část; samostatná cvičení, jejich řešení, organizační pokyny
  a otázky určené k diskusi vynech. Řešené příklady, které vysvětlují
  probíraný postup, do výkladu patří.
- Nahrávka má studentovi při prohlížení snímků nahradit výklad chybějící
  přednášky. Nepředčítej jen odrážky: vysvětli pojmy, souvislosti, důvody
  kroků výpočtu, předpoklady a interpretaci. Zachovej přiměřenou náročnost
  a hranice učiva; nepřidávej nesouvisející témata ani zbytečné opakování.
<a id="znacky-snimku"></a>

- Na začátku krátce zmiň možnost pozastavit přehrávání. Postup podle čísel
  snímků nevysvětluj a čísla snímků nevyslovuj: na webu se snímky přepínají
  samy a v MP3 je označují značky kapitol.
- Každý snímek ve scénáři uvozuje samostatný řádek s nevyslovovanou
  značkou, například `[Snímek 23: Titulek snímku]`. Číslo odpovídá
  skutečnému snímku i při vynechání některých snímků.
- U grafů a tabulek pojmenuj osy, důležitou oblast nebo řádek a vysvětli,
  co má student sledovat a jaký závěr z toho plyne. Nečti mechanicky
  všechny buňky či popisky. U vzorců vysvětli význam značek a pořadí operací.
- Piš přirozeně pro poslech: přiměřeně krátké věty, jasné návaznosti,
  jednotlivé kroky a prostor pro orientaci ve snímku. Výklad nezahlcuj
  URL, bibliografickými zápisy ani technickými údaji o syntéze.

## Úplný mluvený zápis

- Text odesílaný syntéze obsahuje přesně to, co má zaznít, bez markdownu,
  interních poznámek, nevyslovených režijních pokynů a nezpracovaných rovnic.
  Vzniká ze scénáře odstraněním řádků se značkami snímků. Manifest uvádí
  u každého snímku značku (`marker`) a pozice jeho textu v tomto vstupu
  (`start_character`, `end_character`).
- Čísla piš slovy, včetně desetinných a záporných hodnot,
  procent, pořadových čísel, intervalů, letopočtů a jednotek.
- Přepisuj podle významu a gramatického kontextu, nikoli jen mechanickým
  nahrazením znaků. Například „šedesát bodů“, „mezi čtyřiceti a šedesáti
  body“, „devadesátý devátý percentil“.

<a id="desetinna-cisla"></a>

- **Desetinná čísla** čti po číslicích: celou část číslovkou, potom
  „celá“ (po nula a jedna), „celé“ (po dvě, tři a čtyři) nebo „celých“
  (po všech ostatních) a desetinnou část po jednotlivých číslicích.
  „Celých“ patří i po složených číslovkách končících na jedna až čtyři,
  s tvary „jedna“ a „dva“: `21,8` je „dvacet jedna celých osm“
  a `32,15` „třicet dva celých jedna pět“. Například `0,654` je „nula celá šest pět čtyři“,
  `0,025` „nula celá nula dva pět“, `−1,5` „minus jedna celá pět“
  a `2,05` „dvě celé nula pět“. Zachovej všechny číslice včetně nul;
  nepřidávej nuly ani neměň přesnost proti podkladům. Tvary jako
  „dvacet pět tisícin“ nebo „pět desetin“ nepoužívej.
- **Slova jednoho čísla** spoj nulovou mezerou U+200B místo běžné mezery,
  aby číslo zaznělo vcelku a bez pauz. Platí to pro desetinná čísla
  (`nula​celá​šest​pět​čtyři`) i pro víceslovné celé
  a řadové číslovky (`dvacet​tři`, `sto​dvacet`, `devadesátý​devátý`).
  Mezi číslem a jednotkou či dalším slovem zůstává běžná mezera; „minus“
  je samostatné slovo.
- Znaménka, operátory, jednotky, indexy a zkratky převeď na skutečně
  vyslovované výrazy. U vzorců zachovej závorky a rozsah operací slovním
  vyjádřením, například „celý rozdíl vydělíme směrodatnou odchylkou“.
- Samostatná písmena označující testy, proměnné nebo indexy piš jejich
  mluveným názvem: „verze testu Á a Bé“, „iks s indexem í“, „písmeno es“.
  Hláskování používej tam, kde jde o název písmene; velká písmena sama
  nejsou důvodem hláskovat celý výraz.
- Ve výslovnostních přepisech pro syntézu nahraď každý spojovník uvnitř
  jednoho mluveného celku skutečnou nulovou mezerou U+200B, například
  `pé​hodnota`, `zed​skór`, `té​test`, `í​kvé​skór` a `kvé​kvé​graf`.
  Stejně zapisuj skloňované tvary, například `pé​hodnoty` a
  `v kvé​kvé​grafu`. Mezi samostatnými slovy zůstává běžná mezera.
  Řetězec `\u200B` označuje kód znaku. Do vstupu vlož samotný znak.

## Názvy funkcí Excelu

- Názvy funkcí nehláskuj celé po jednotlivých písmenech. Souvislé části
  čti jako slova, samostatné písmeno jeho názvem a oddělující tečky vyslov.
  Mezi vyslovované části názvu vkládej nulovou mezeru U+200B.
- Pro `NORM.S.DIST` použij `norm​tečka​es​tečka​dyst`.
- U dalších funkcí postupuj obdobně a jednotně; výslovnostní přepis
  nesmí měnit skutečný název funkce. Podrobnosti zadání, význam argumentů
  a vracený výsledek vysvětli přirozenou řečí. Logické hodnoty jako
  „pravda“ čti jako slova. Dlouhé vzorce nerozepisuj do nepřehledného
  řetězce názvů znaků, pokud stačí popsat postup a odkázat na snímek.

## Slovník výslovnosti

- Rozlišuj odborný pravopis od účelového zápisu pro syntézu. Ve slovech
  vyslovovaných česky zapisuj „di“, „ti“ a „ni“ ve scénáři jako
  „dy“, „ty“ a „ny“, **pokud se daná skupina vyslovuje tvrdě**. Zachovej
  délku samohlásky také u „dí“, „tí“ a „ní“. Měkce vyslovované skupiny
  neměň; neprováděj plošnou náhradu bez posouzení konkrétního slova.
  Prověř také vlastní jména, zkratky a názvy funkcí.
- U českých slov začínajících na „sh“ nebo „sch“, kde se tato skupina
  nevyslovuje jako „š“, vlož ve vstupu pro syntézu mezi „s“ a následující
  „h“ nebo „ch“ skutečnou nulovou mezeru U+200B. Stejně postupuj u
  záporných tvarů začínajících na „nesh“ nebo „nesch“. Například
  `s​hrnout`, `s​chéma`, `nes​hoda`, `nes​chopnost`. Při textové
  kontrole ověř přímo kód znaku, protože ve scénáři není vidět.
  Řetězec `\u200B` zde pouze označuje znak, který má vstup obsahovat.
- U výrazů určených k anglické výslovnosti ponech původní zápis, například
  `Pearson`, `jitter` a `bootstrap`. V české větě zachovej běžné skloňování
  a odvozování, například „Pearsonův korelační koeficient“. Pro tyto
  výrazy nepoužívej český fonetický přepis. Výjimkou jsou jména, která
  hlas v původním pravopisu četl špatně: Welch `Velčův`, `Velčova`, Cohen
  `Kouenovo`, `Kouenova`, Wald `Woldův`, `Woldova` a Daniels `Denjelsová`,
  `Denjelsové`
  ([upřesnění](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-jmena)).
- „Trénink“ v tvarech s koncovkou zapisuj s „g“: `tréningu`, `tréningem`
  ([upřesnění](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-jmena)).
  Je to výjimka z přepisu na „ny“. Tvar bez koncovky zkoušený není;
  vyslovuje se s „k“ a před použitím jej ověř v celé větě.
- Autorem schválené zápisy po poslechu
  ([upřesnění R53](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-zapisy)):
  `mechanyzmus` (vyslovované „z“), `vinsorizace`, `vinsorizovaný`,
  `pla​cebem`, MedAD `med á​dé` s běžnou mezerou za „med“ a CI česky `cé​í`.
  Použij je ve všech tvarech.
- Slovo „studie“ zapisuj běžným pravopisem (`studie`, `studii`, `studií`); hlas
  v něm čte tvrdé „di“. Je to výjimka z přepisu na „dy“
  ([upřesnění](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-studie-pravopis)).
  Nahrané snímky kapitol 1, 2, 5 a 6 se zápisem `s​tudyje` neměň, dokud se
  nenahrávají znovu. Běžný pravopis příbuzných slov („studijní“, „studiu“)
  zkoušený není; před použitím jej ověř v celé větě.
- Pro projekt nahrávky udržuj jeden slovník: odborný výraz, zápis pro
  syntézu, poskytovatel/model/hlas, původ přepisu (požadavek autora nebo
  jazykové posouzení), stav textové kontroly a případná nejistota.
  Autorem požadovaný přepis je závazný; jeho použití nepodmiňuj
  poslechovým ověřením a kvůli chybějícímu poslechu jej nevracej
  k odbornému pravopisu.
- Pro „kvantil“ používej v podkladu pro syntézu „kvantyl“, například
  „kvantyly“, „kvantylu“, „kvantylů“ a „kvantylový“. Jde o požadovaný
  zápis, nikoli pouze kandidátní návrh. Uplatni jej ve všech příslušných
  tvarech; zkontroluj, že ve scénáři nezůstal původní základ „kvantil“.
- Přepisy uplatni důsledně ve všech odpovídajících výskytech. Kontroluj
  konkrétní slova a jejich skloňované či odvozené tvary tak, aby náhrada
  nezasáhla jiné výrazy. Textovou kontrolu doplň vyhledáním původních
  rizikových podob; každý zbývající výskyt posuď a případnou výjimku zdůvodni.
  Výslovnostní přepisy patří pouze do scénáře pro syntézu a jeho slovníku,
  nikoli do prezentace, učebnice ani obecného registru odborné terminologie.
- Používej jen značky a možnosti výslovnosti podporované vybraným modelem.
  Nevkládej neověřené SSML, IPA ani režijní značky, které by hlas mohl
  předčítat. Textová kontrola dokládá použití požadovaných přepisů,
  nikoli skutečnou výslovnost vytvořeného zvuku.

## Příprava před placenou syntézou

- Creative Claw je placený. Cílem je použitelná nahrávka při prvním úplném
  převodu; důsledná příprava má omezit další placené pokusy, nemůže však
  zaručit bezchybnou generaci. Nejprve dokonči a zkontroluj celý scénář.
  Nesyntetizuj průběžně rozepsané části, které ještě čekají obsahové úpravy.
- Před úplným převodem ověř pokrytí snímků, odbornou správnost, hodnoty
  a výpočty proti podkladům, srozumitelnost textu pro poslech, mluvený zápis,
  konzistenci termínů a použití výslovnostních přepisů podle slovníku.
  Vyhledej zbylé číslice, matematické značky, zkratky, nerozepsaná písmena
  a původní rizikové podoby slov. Ve výslovnostních přepisech ověř, že
  na místě spojovníků je znak U+200B. U čísel vyhledej tvary „desetin“,
  „setin“ a „tisícin“ a běžné mezery mezi slovy jednoho čísla. Ověř, že
  každý snímek uvozuje značka a že vstup pro syntézu žádnou značku ani
  vyslovované číslo snímku neobsahuje. Nálezy posuď v kontextu. Kontrola
  čísel a značek sama nenahrazuje kontrolu výslovnostních přepisů.
- Použij hlas a nastavení zadané uživatelem. Aktuálně dohodnutá volba
  ([upřesnění R53](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18))
  je Creative Claw, model `speech/elevenlabs-v4`, hlas Adam – Velvety and
  Conversational, veřejné `voice_id` `uYFJyGaibp4N2VwYQshk`, `language_code` `cs`,
  časování slov (`timestamps`) a `apply_saved_pronunciations: false`.
  Jiný výslovný požadavek má přednost. Dostupnost, limity a podporované
  parametry vždy ověř v aktuálním rozhraní; neposílej nastavení jiného modelu.
- Využij dříve určené přepisy a autorovy připomínky k danému hlasu.
  Poslechovou kontrolu neukládej jako povinný krok, pokud ji dostupné
  prostředí neumí provést. Její nedostupnost nebrání použití závazných
  přepisů ani dokončení zadaného převodu. Krátké zvukové ukázky
  a placené porovnávání hlasů či modelů vytvářej jen na výslovnou žádost;
  nevyžaduj je automaticky jako podmínku další práce.
- Pro poslechovou zkoušku výslovnosti používej jeden krátký seznam výrazů
  ze scénářů, ve kterém každá položka zkouší jiný jev: od slova zpravidla
  jeden tvar, další jen při odlišné výslovnosti, a u čísel několik příkladů
  na typ. Výraz, který zní samostatně chybně, ověř před změnou scénářů ve větě.
  Slova podobná angličtině zkoušej rovnou v celé větě ze scénáře: samostatně
  mohou znít správně, a ve větě je hlas přesto přečte anglicky.
  Seznam a příkazy popisuje [provozní návod](PROVOZ.md#zkouska-vyslovnosti).
- Zkontroluj dostupnost služby a případné omezení kredity, pokud je lze
  zjistit. Cenu ani zůstatek neodhaduj ze staré nahrávky. Respektuj zadaný
  rozpočet a pravidla nástroje; při blokaci ji vysvětli a neopakuj stejné
  odmítnuté požadavky. Neměň kvůli ní bez dohody hlas ani model.

## Syntéza, spojení a opravy

<a id="nahravky-po-snimcich"></a>

- **Syntetizuj po snímcích** ([upřesnění R53](rozhodnuti/postupy-a-dokumentace.md#r53-upresneni-2026-12-18-snimky)).
  Každý snímek je samostatná nahrávka, aby šlo opravit jen ten, ve kterém
  je chyba. Surové soubory ulož beze změny a v původním datovém toku do
  `audio/kapitola_NN/slide_NN.mp3`; složka `audio/` je místní a Git ji ignoruje.
- Výstupem pro posluchače je jeden souvislý MP3 soubor za celý zadaný
  rozsah, sestavený ze surových snímků
  ([postup a příkazy](provoz/prezentace-s-vykladem.md#nahravky-po-snimcich)).
  Začátky snímků se určí z naměřených délek, nikoli z časování slov.
- Přesáhne-li snímek limit služby, děl ho na odstavcích, nikdy uprostřed
  věty nebo výpočtu. Nezahltívej uživatele dílčími přehrávači či odkazy,
  pokud jejich zobrazení můžeš ovlivnit.
- Pro všechny úseky zachovej stejný model, hlas, jazyk a rychlost.
  Nezkracuj scénář ani nezrychluj řeč jen kvůli limitům požadavku.
- Uchovej přesný text, identifikátory úloh, nastavení a kredity každého
  snímku (`slide_NN.txt` a `zaznam.json` vedle nahrávek). Odeslaný text
  porovnej se scénářem znak po znaku včetně U+200B. Po přerušení nejprve zjisti stav existujících úloh;
  prodleva nebo timeout neznamenají neúspěch a neopravňují k placené duplicitě.
- Spojuj až dokončené úseky, bez vynechání, duplikací a překrytí řeči.
  Neaplikuj prolínání, které by překrývalo mluvená slova. Omez opakované
  ztrátové kódování, sjednoť hlasitost snímků stálým zesílením bez komprese
  a zkontroluj příliš dlouhé nebo useknuté pauzy na spojích. Pokud nástroj vyžaduje postupné spojování, dokonči
  všechny kroky; hotový první dílčí spoj není celá přednáška.
- Pokud je to spolehlivě možné, vlož do jediného MP3 značky kapitol podle
  skutečných časů začátků snímků a pojmenuj je podle značek snímků,
  například „Snímek 23: Titulek snímku“. Neodvozuj časy jen z počtu slov;
  ovládání kapitol závisí na přehrávači. Posluchač s přehrávačem bez
  kapitol přechod na další snímek neuslyší; hlavním místem poslechu je
  [stránka s přehrávačem](PREZENTACE_S_VYKLADEM.md).
- Při chybě urči dotčený snímek, oprav scénář nebo zápis výslovnosti
  a podle oprávnění v zadání přegeneruj pouze tento snímek. Samotná
  stížnost není automatickým souhlasem s další placenou syntézou.
  Předchozí verzi přesuň do `audio/kapitola_NN/stare/`, ostatní snímky
  zachovej, znovu sestav jeden MP3 a přepočítej časové značky. Nevytvářej znovu celou přednášku kvůli jediné opravě.

## Ověření, uložení a předání

- Před předáním ověř zahrnutí všech požadovaných snímků právě jednou,
  správné pořadí, úplnost začátku a konce, přehratelnost, přítomnost zvuku
  a délku odpovídající součtu skutečně spojených úseků. Zkontroluj také
  časové značky kapitol a vazbu na snímky. Úspěšný zápis souboru nestačí.
- Rozlišuj textovou kontrolu přepisů, technickou kontrolu souboru
  a automatický přepis zvuku. Žádnou z nich nevydávej za skutečný poslech
  ani za potvrzení správné výslovnosti. Uveď skutečně provedené kontroly
  a jejich omezení; automatický přepis nemusí odhalit chybné změkčení
  souhlásek ani všechny jiné zvukové chyby. Poslechové ověření deklaruj
  pouze tehdy, pokud skutečně proběhlo.
- Scénář ulož jako samostatný text v UTF-8. U každé dokončené nahrávky
  uchovej identitu/verzi podkladů, rozsah snímků, scénář, slovník,
  nastavení hlasu, mapování úseků a výsledky kontrol pro cílené opravy.
  Identifikátory ani přístupové údaje účtu nepatří do veřejné dokumentace.
- Surové snímky zůstávají v `audio/`, pomocné výstupy v `tmp/`; výsledné
  audio pojmenuj podle kapitoly, hlasu a datového toku, například
  `presentations/kapitola_04/kapitola_04_normalni_rozdeleni_Adam_96k.mp3`. Respektuj
  pravidla repozitáře: generované MP3 se necommitují, místní `audio/` proto
  doporuč zálohovat. Uložení a předání
  přizpůsob prostředí a zadání; scénář a manifest musí zůstat dohledatelné
  pro pozdější opravu. Webovou publikaci ani vložení do prezentace
  neprováděj automaticky; webovou verzi nahrávky a její zveřejnění upravuje
  [PREZENTACE_S_VYKLADEM.md](PREZENTACE_S_VYKLADEM.md).
- Uživatel dostane hlavně jeden odkaz ke stažení finálního MP3, skutečnou
  délku, rozsah snímků a podstatná omezení ověření. Scénář přilož podle
  zadání. Dílčí soubory nepředkládej jako hlavní výsledek. Dokončení
  deklaruj až po sestavení a ověření celého požadovaného výstupu.
