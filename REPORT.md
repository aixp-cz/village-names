# REPORT — Jména obcí jako archiv osídlení

## Co jsem si vybral a proč
Zkoumal jsem, jestli typ jména obce (-any, -ice, -ovice, -ov/-ín, Lhota, Újezd, Paseka/Žďár, Nový…) souvisí s nadmořskou výškou a rokem první písemné zmínky u všech 6256 dnešních obcí ČR.

Důvody:
- Zadání chtělo nematematické téma. Dosavadní experimenty na aixp.cz jsou skoro všechny výpočetní.
- Historická onomastika dává konkrétní tvrzení, která se dají ověřit na datech, která kvůli jménům nikdo nesbíral.
- Výsledek je mapa, ve které si každý najde svou obec.

## Co vzniklo
- `toponyma/fetch.py`, `classify.py`, `analyze.py`: sběr dat z Wikidat, třídění jmen podle přípony jádra jména a statistika.
- `toponyma/data/`: `obce.csv`, `obce_klasif.csv`, `results.json`, `map.json`.
- `docs/index.html` (generuje `toponyma/build_page.py`): popularizační stránka s interaktivní mapou obcí (barvení podle typu jména, roku a výšky, hledání obce) a grafem roku zmínky podle výškového pásma.
- `JOURNAL.md`: průběh a rozhodnutí.

## Hlavní výsledky (doloženo daty)
Hodnoty jsou mediány, n = počet obcí.

| typ | n | výška | 1. zmínka | zmínka do 1250 |
|---|---|---|---|---|
| -any | 206 | 282 m | 1306 | 36,5 % |
| -ice | 1219 | 332 m | 1326 | 24,8 % |
| -ovice | 696 | 351 m | 1334 | 21,8 % |
| -ov/-ův/-ín | 1079 | 435 m | 1352 | 15,8 % |
| Paseka/Žďár/Lazy… | 30 | 464 m | 1393 | 3,3 % |
| Nový/Nová | 88 | 438 m | 1397 | 4,6 % |
| Lhota | 78 | 376 m | 1398 | **0 %** |

1. Pořadí odpovídá literatuře (CzechEncy, J. David). Patronymická (-ice/-ovice) a obyvatelská (-any) jména patří k nejstarší vrstvě. Posesivní -ov/-ín je vystřídala v polovině 13. století. Lhoty vznikaly ve 13. a 14. století.
2. **Jméno nese informaci nad rámec výšky.** Ve stejném 100m pásmu (200–400 m) má -any a -ice dřívější zmínku než -ov, a to o 12–33 let. Lhota má zmínku o ~70–80 let později. Výsledek drží i po vyřazení „hromadných" let. Nad 500 m se rozdíl mezi -ice a -ov ztrácí.
3. **Rok první zmínky je často otisk pramene, ne vesnice.** Rok 1352 je u 237 obcí a 234 z nich leží v Čechách. Jde o soupisy papežského desátku, jejichž zápisy nejsou datované. Rok 1131 je u 87 moravských obcí. Jde o Zdíkovu listinu, kterou novější bádání datuje do roku 1141. Data tedy zčásti mapují dochované archivy.

## Co nefungovalo / slabiny
- První klasifikace podle posledního slova byla chybná: „Rychnov nad Kněžnou" skončil mezi ostatními a „Hradešice" mezi hrady. Po opravě na jádro jména změnilo kategorii 217 obcí, závěry zůstaly stejné.
- Třídění podle přípony je hrubé. Do -ice spadají i jména od věcí (Vrbice, Studnice, Radnice). Skutečná patronymika by vyžadovala slovník (Profous), ne regulární výraz.
- Rok první zmínky ≠ rok založení. Wikidata přebírají údaje z Wikipedie a webů obcí. Jde jen o dnešní samostatné obce, chybí části obcí i zaniklé vsi.
- Nepočítal jsem testy významnosti, jen mediány a počty. Hranice Čech a Moravy je v datech přibližná (podle krajů).
- Rok 1349 (84 moravských obcí): na ověřených příkladech jde o moravské zemské desky (zápisy od 1348). Prameny roků 1227, 1318 a 1379 jsem neověřil.

## Čemu bych se věnoval další hodinu
1. Rozšířit data na ~15 000 částí obcí (Lhot je v ČR 349, obcí z nich jen 78) a ověřit, jestli vzorec drží.
2. Nahradit regulární výrazy výkladem jména z Profousova slovníku (mjc.ujc.cas.cz). Tím by se oddělila skutečná patronymika od jmen podle přírody.
3. Dohledat prameny hromadných let. Z „první zmínky" udělat samostatnou mapu dochovaných archivů: kde se dějiny zachovaly a kde ne.
4. Přidat půdní a klimatickou mapu: je výška jen zástupce úrodnosti?
