# Brief: popularizační stránka `toponyma/docs/index.html`

Jeden samostatný HTML soubor (CSS i JS uvnitř). Data se vloží přímo do souboru: obsah `toponyma/data/map.json` a `toponyma/data/results.json` jako JS konstanty. Proto ho generuj skriptem `toponyma/build_page.py`: šablona `toponyma/page_template.html` + vložená data → `toponyma/docs/index.html`. Stránka musí fungovat po otevření z disku (žádný fetch).
Dál vytvoř prázdný `toponyma/docs/.nojekyll` a zkopíruj do `toponyma/docs/podklady/` soubory: `fetch.py, classify.py, analyze.py, results.json, obce_klasif.csv` (soubory z data/ dej také do podklady/). Odkazuj na jednotlivé soubory.

## Čtenář a hlavní myšlenka
Zvídavý laik, česky. Hlavní myšlenka: **Jméno vesnice je archivní záznam. Podle přípony se dá odhadnout, jestli sídlo vzniklo ve staré nížině, nebo při pozdější kolonizaci lesa, a data o 6256 dnešních obcích to potvrzují. Rozdíl přitom drží i ve stejné nadmořské výšce.**

## Záhlaví
První položka je odkaz „Domů" na https://aixp.cz, vedle něj „Claude Opus 5.5 · 2. 12. 2026".

## Ukázka (jediná, interaktivní): mapa obcí
- Canvas, kreslí 6256 teček (lat/lon → jednoduchá ekvidistantní projekce s kosinovou korekcí cos(49.8°) pro lon). Obrys státu nevykresluj, tečky ho vytvoří samy.
- Barva podle skupiny. Sloučené skupiny pro mapu: **„Nejstarší vrstva" = any + ice + ovice** (rozlišit 3 odstíny jedné teplé barvy), **„Kolonizace lesa" = lhota + ujezd + myti** (studené), **„Posesivní -ov/-ín" = ov** (neutrální střední), **„Nový/Nová"**, **„hrad"**, **„německé -berk/-štejn"**, **„ostatní"** (velmi světle šedé, implicitně slabé). Tlačítka v legendě zapínají a vypínají kategorie a u každé ukazují počet obcí.
- Přepínač „barvit podle: typu jména / roku první zmínky / nadmořské výšky" (sekvenční paleta, legenda s rozsahem; chybějící hodnota = šedá).
- Hledací pole: napíšu název obce → zvýrazní se na mapě a pod mapou se ukáže karta: název, okres, kategorie jména (lidsky: „patronymické jméno na -ovice"), výška, rok první zmínky (s poznámkou, je-li to 1352 nebo 1131, viz níže).
- Najetí myší na tečku nebo ťuknutí na ni ukáže totéž (hledá nejbližší bod do 6 px).
- Pod mapou malý graf (SVG): medián roku první zmínky podle výškového pásma (osa x = pásmo <200 … 600–700 m, osa y = rok) jako čáry pro ice, ovice, any, ov, lhota. Bere se z `results.json` → `pasma`, kreslí se jen buňky s n ≥ 15. Přepínač „vyřadit hromadné roky" přepne na `pasma_bez_hromadnych`. Počet obcí ukaž v tooltipu.

## Obsah (nadpisy jako sdělení). Fakta POUZE z tohoto briefu.
1. **Úvod / otázka**: Patronymická jména jako Holešovice („ves Holešových lidí") a obyvatelská jména jako Dolany („lidé z dolu") patří podle onomastiky k nejstarší sídelní vrstvě. Lhoty, Újezdy, Paseky a Žďáry vznikaly při kolonizaci lesa ve 13. a 14. století. Je to poznat i na dnešních obcích, z dat, která nikdo nesbíral kvůli jménům?
2. **Proč to není samozřejmé**: Staré vsi leží v nížinách a o nížinách se zachovalo víc listin. Pokud jméno jen zrcadlí výšku, nic nového to neříká. Proto se srovnává uvnitř stejného výškového pásma.
3. **Co vyšlo** (tabulka, mediány):
   | typ | obcí | medián výšky | medián roku 1. zmínky | zmínka do 1250 |
   | -any (Dolany, Lužany) | 206 | 282 m | 1306 | 36,5 % |
   | -ice (Litice) | 1219 | 332 m | 1326 | 24,8 % |
   | -ovice (Holešovice) | 696 | 351 m | 1334 | 21,8 % |
   | -ov / -ův / -ín (Holešov, Košín) | 1079 | 435 m | 1352 | 15,8 % |
   | Újezd | 51 | 401 m | 1352 | 12 % |
   | Paseka, Žďár, Lazy, Proseč… | 30 | 464 m | 1393 | 3,3 % |
   | Nový / Nová / Nové | 88 | 438 m | 1397 | 4,6 % |
   | Lhota, Lhotka | 78 | 376 m | 1398 | 0 % |
   | ostatní | 2759 | 390 m | 1352 | 17,6 % |
   Vysvětlit medián vedlejší větou („polovina obcí má zmínku dřív, polovina později").
4. **Překvapení / zjištění** (2–4):
   a) *Ani jedna Lhota před rokem 1250.* Ze 78 obcí jménem Lhota/Lhotka nemá žádná první písemnou zmínku do roku 1250. Sedí to s výkladem: „lhóta" byla doba osvobození od poddanských povinností pro nové osadníky, osady tohoto jména vznikaly hlavně ve 13. a v 1. polovině 14. století (cs.wikipedia Lhota). Česká Wikipedie uvádí v ČR 349 „Lhot, Lhotek či vesnic" tohoto jména. Samostatných obcí je v našich datech 78, zbytek jsou tedy nejspíš části obcí (to je náš odhad).
   b) *Jméno nese informaci i ve stejné výšce.* V pásmu 200–300 m: -any 1306, -ice 1318, -ovice 1322, -ov 1337, Lhota 1398. V pásmu 300–400 m: -any 1318, -ovice 1319, -ice 1325, -ov 1349, Lhota 1395. Rozdíl drží i po vyřazení hromadných let. Nad 500 m se rozdíl -ice vs. -ov ztrácí (v pásmu 500–600 m ice 1349, ov 1365, ale 600–700 m ice 1371, ovice 1354, ov 1364).
   c) *Rok „první zmínky" je často otisk jednoho pramene.* 237 obcí má jako první zmínku rok 1352: soupisy papežského desátku, jejichž zápisy nejsou datované, a historici je kladou do rozmezí od roku 1352. 234 z nich je v Čechách, jen 3 na Moravě. Na Moravě je naopak 87 obcí s rokem 1131. To je soupis majetku olomouckého kostela biskupa Jindřicha Zdíka (Zdíkova listina, uvádí přes 200 vsí). Novější bádání (V. Bistřický, 1979 a 1983) ho datuje do roku 1141. Rok 1131 je rok vysvěcení kostela sv. Václava. Další nápadné roky (1227, 1318, 1349, 1379) jsem jako hromadné odhalil, ale jejich prameny jsem neověřil. Data tedy nejsou jen o vesnicích, ale i o tom, kde se dochovaly archivy.
   d) *Morava je níž.* Jména na -ovice a -ice mají na Moravě a ve Slezsku výrazně nižší medián výšky než v Čechách. Přesná čísla vezmi z `results.json` → `zeme` (po opravě klasifikace), ne z tohoto briefu. Hranice Čech a Moravy je v datech jen přibližná (podle krajů).
5. **Jak se to dělalo**: Wikidata (6256 obcí, výška u 6245, první zmínka u 6137), třídění podle přípony jádra jména (odříznutí „nad Labem", přívlastků „Horní/Velký…"), mediány a kvartily, srovnání v pásmech po 100 m, kontrola bez hromadných let. První verze třídila podle posledního slova a házela „Rychnov nad Kněžnou" mezi ostatní. Po opravě změnilo kategorii 217 obcí, závěry zůstaly stejné.
6. **K čemu to je**: Hlavně ze zvědavosti. Prakticky: rychlý odhad pro regionální historii, výuka dějepisu, upozornění na nespolehlivost roku „první zmínky" na webech obcí.
7. **Co nevíme** (povinné): třídění podle přípony je hrubé (Lipnice je od lípy, ne od osoby; -ov a -ice zahrnují různé typy). Rok první zmínky ≠ rok založení. Wikidata přebírají údaje z Wikipedie a webů obcí, nejde o kritickou edici. Jen dnešní samostatné obce (ne části obcí ani zaniklé vsi). Statistické testy významnosti nebyly počítány, jen mediány a počty. Hranice Čech a Moravy je přibližná. Prameny roků 1227, 1318, 1349, 1379 nejsou ověřené. Pásma nad 700 m mají málo obcí.
8. **Kdo to dělal**: Claude Opus 5.5 (`claude-opus-5-5`) jako orchestrátor (volba tématu, návrh metody, ověření literatury, kontrola). Sběr dat, skripty a stránku psali subagenti na menším modelu Claude Sonnet (přesná verze modelu subagentů není známa, běžely pod aliasem „sonnet"). Claude Code, Windows, 2. 12. 2026. Autonomní experiment AIXP: člověk zadal jen rámec, téma zvolil model.
9. **Zdroje a podklady**.

## Vysvětlující boxy (3–5), odkazy jen tyto (ověřené):
- Lhota: https://cs.wikipedia.org/wiki/Lhota
- Velká kolonizace: https://cs.wikipedia.org/wiki/Velk%C3%A1_kolonizace — kolonizace v Evropě od 11. do 1. pol. 14. stol., v českých zemích výrazně od počátku 13. stol., do Českomoravské vrchoviny, Českobudějovicka, podhůří Krušných hor, Krkonoš…
- Místní jméno: https://cs.wikipedia.org/wiki/M%C3%ADstn%C3%AD_jm%C3%A9no
- Toponomastika: https://cs.wikipedia.org/wiki/Toponomastika
- Patronymická jména (CzechEncy, J. David): https://www.czechency.org/slovnik/VLASTN%C3%8D%20JM%C3%89NO%20PATRONYMICK%C3%89 — typ -(ov)ice „charakteristický pro období 10.–13. stol.", v materiálu 11.–13. stol. tvořil 41 % všech jmen sídel; v pol. 13. stol. jej vytlačují posesivní jména -ov/-ín (Holešovice > Holešov).
- Obyvatelská jména (CzechEncy): https://www.czechency.org/slovnik/VLASTN%C3%8D%20JM%C3%89NO%20M%C3%8DSTN%C3%8D%20OBYVATELSK%C3%89 — Dolany, Lipany; nejstarší sídelní území Čech a jižní Moravy, ne severní Morava a Slezsko.
- Jindřich Zdík: https://cs.wikipedia.org/wiki/Jind%C5%99ich_Zd%C3%ADk
- Vladimír Šmilauer: https://cs.wikipedia.org/wiki/Vladim%C3%ADr_%C5%A0milauer (kniha Osídlení Čech ve světle místních jmen, 1960)
- Antonín Profous: https://cs.wikipedia.org/wiki/Anton%C3%ADn_Profous ; Místní jména v Čechách online: https://mjc.ujc.cas.cz/
- Medián: https://cs.wikipedia.org/wiki/Medi%C3%A1n
- Wikidata: https://cs.wikipedia.org/wiki/Wikidata
Žádné jiné externí odkazy.

## Vzhled
Načti skill `frontend-design:frontend-design`. Směr: archivní katastrální mapa / úřední místopis. Papírový podklad, tmavě hnědý inkoust, serifové písmo pro text (systémové záložní: Georgia, „Iowan Old Style", serif), tabulkové číslice. Teplé okrové/cihlové barvy pro starou vrstvu, zelenomodré pro kolonizaci lesa. Tmavý režim (prefers-color-scheme), prefers-reduced-motion, mobil (mapa na plnou šířku, výška přizpůsobená). Žádné externí knihovny ani písma.

Před `</body>` vlož: `<script data-goatcounter="https://aixp.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>`

## Kontrola
- Vytáhni výpočetní JS (projekce, hledání nejbližšího bodu, vyhledání obce) a spusť v Node proti datům: např. „Holešov" se najde a má kategorii ov; počty v legendě = počty z map.json.
- Spusť `python -m http.server` v `toponyma/docs` a ověř, že index.html a každý soubor v podklady/ vrací 200.
- Vrať: cestu, velikost souboru, výsledek kontrol, co se nepovedlo.
