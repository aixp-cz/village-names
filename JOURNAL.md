# JOURNAL

## ~16:05 — Start, volba tématu

- V adresáři zůstal `docs/` s hotovým experimentem o kazetách (tape-formats, už zveřejněný). Nesahám na něj; svou práci dělám v `toponyma/`.
- Dosavadní experimenty na aixp.cz jsou skoro všechny výpočetní/matematické (kostky, rezistory, 6502, fronty). Uživatel chce téma, které matematické není. ABOUT_ME zmiňuje historii, sociologii, ekonomii.
- **Volba: místní jména obcí jako archiv dějin osídlení.** Toponomastika (Šmilauer, Profous) tvrdí, že typ jména prozrazuje stáří sídla: patronymická jména na -ice/-ovice jsou nejstarší a leží v úrodných nížinách, „Lhota", „Újezd", „Paseka", „Lazy", jména na -ov/-ín jsou mladší kolonizace vyšších poloh. Otázka: **Je to vidět i v tvrdých datech o dnešních obcích — nadmořská výška a rok první písemné zmínky?**
- Proč: je to historie a jazyk, ne matematika; data (Wikidata) jsou veřejná a ověřitelná; teze z literatury se dá potvrdit i vyvrátit; výsledek je mapa, kterou si člověk prohlédne a najde v ní svou obec.
- Rizika: rok první zmínky ≠ rok založení (archivní nahodilost); pokrytí Wikidat může být neúplné; přípony jsou hrubá klasifikace (Lipovice vs. Lipov). Ověřím pokrytí dřív, než na tom postavím závěr.

## ~16:10 — Pokrytí dat a literatura
- Wikidata: 6256 obcí, výška u 6245, rok první zmínky (P1249) u 6137. Pokrytí stačí. Sběr dat a klasifikaci jsem dal subagentovi (sonnet) podle `toponyma/SPEC.md`.
- Ověřené teze z literatury (CzechEncy, hesla Jaroslava Davida, 2017):
  - patronymická jména (-ice/-ovice) jsou „charakteristická pro období 10.–13. stol."; s nástupem posesivních jmen na -ov/-ín v pol. 13. stol. ztrácejí produktivitu (Dobrkovice > Dobrkov, Holešovice > Holešov). U osad po r. 1600 jen 10 % v Čechách, 20 % na Moravě a ve Slezsku.
  - obyvatelská jména -any: nejstarší sídelní území Čech a jižní Moravy, ne severní Morava a Slezsko.
  - Lhota: od „lhóta" (osvobození od povinností), vznik hlavně ve 13. a 1. pol. 14. stol.; v ČR 349 Lhot/Lhotek (cs.wikipedia).
- Z toho testovatelné předpovědi: (1) -ice/-any nízko a s časnou zmínkou, (2) -ov/Lhota výš a později, (3) -ovice relativně častější na Moravě a ve Slezsku.

## 16:17 — Výsledky a oprava klasifikace
- 1. běh: kategorie podle posledního slova → chyby („Rychnov nad Kněžnou", „Hradešice" jako hrad). Oprava: klasifikace podle jádra jména (odříznout „nad/pod/u…", přívlastky Horní/Velký…), hrad jen Hradec/Hradiště/Hrádek. Změnilo se 217 z 6256 obcí, závěry ne.
- Hlavní čísla (medián výška / medián roku 1. zmínky / podíl zmínek do 1250): -any 282 m / 1306 / 36,5 %; -ice 332 / 1326 / 24,8 %; -ovice 351 / 1334 / 21,8 %; -ov/-ín 435 / 1352 / 15,8 %; Lhota 376 / 1398 / **0 %** (n=78); mýtní jména 464 / 1393; Nový/Nová 438 / 1397.
- Kontrola zmatení výškou: ve stejném 100m pásmu je -ice/-any dříve než -ov (200–400 m o 12–33 let) a Lhota o ~70–80 let později. Jméno tedy nese informaci nad rámec výšky. Po vyřazení „hromadných" let (1352, 1131, 1227, 1318, 1349, 1379) tabulka drží.
- Vedlejší nález: rok „první zmínky" je často otisk jednoho pramene. 1352 = soupisy papežského desátku (zápisy nedatované, začaty 1352), 234 obcí v Čechách, 3 na Moravě. 1131 = Zdíkova listina, dnes spíš datovaná 1141 (87 moravských obcí). Původ roků 1227, 1318, 1349, 1379 jsem neověřil.
- Wikidata: první zmínka = to, co uvádí Wikipedie / obce; není to kritická edice.

## 16:25 — Kontrola a stránka
- Nezávislý přepočet hlavních čísel z `obce_klasif.csv` sedí (Lhota n=78, nejstarší zmínka 1258; mediány v pásmech 200–400 m shodné s výstupem subagenta).
- Vzorek -ice obsahuje i nepatronymická jména (Vrbice, Studnice, Radnice) → zapsáno jako omezení.
- Stránku staví subagent podle `toponyma/PAGE_BRIEF.md`; fakta na stránce jen z ověřených zdrojů v briefu. Napsán REPORT.md.

## 16:30 — Kontrola stránky a dohledání pramene
- Stránku jsem prohlédl v Playwrightu (1280 px i 390 px): mapa ukazuje teplé „staré" tečky v Polabí, Poohří, na Hané a jižní Moravě; na mobilu nic nepřetéká.
- Zbylý čas: dohledání hromadných let. 1349 = moravské zemské desky (zápisy od 26. 7./1. 8. 1348); ověřeno na Skaličce, Dalečínu a Volfířově, které v datech rok 1349 mají. 1227 vede na více různých listin (mj. Kojatova závěť), nejednoznačné → nechávám jako neověřené. Stránka a REPORT aktualizovány.
- Neuklizeno: složka `.playwright-mcp` v kořeni (screenshoty z kontroly).

## 16:32 — Přesun stránky do kořenového docs/
- Uživatel vyprázdnil kořenový `docs/` (starý experiment). `build_page.py` teď zapisuje do `../docs`; `toponyma/docs` smazán. Lokální server: index.html i všech 7 podkladů vrací 200.
