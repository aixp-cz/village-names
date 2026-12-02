# Spec: typy místních jmen vs. výška a první zmínka

Pracovní adresář: `toponyma/`. Python 3 (jen stdlib + případně `requests`, není-li, použij `urllib`).

## 1. fetch.py → `data/obce.csv`
Wikidata SPARQL (`https://query.wikidata.org/sparql`, hlavička `User-Agent: toponym-research-bot/0.1`, `Accept: text/csv`).
Všechny `?o wdt:P31 wd:Q5153359` (obec v Česku). Sloupce: `qid, nazev` (česká rdfs:label), `lat, lon` (P625), `vyska` (P2044, m; při více hodnotách vezmi první/průměr), `zminka` (P1249 – rok, `YEAR()`; při více hodnotách MIN), `okres` (P131 label, cs), `kraj` pokud jde snadno (jinak vynech).
Očekávání: ~6256 obcí, výška u ~6245, zmínka u ~6137. Deduplikuj na jeden řádek na qid. Ověř počty a vypiš je.
Přidej sloupec `zeme` = Čechy / Morava a Slezsko — podle kraje (Jihomoravský, Zlínský, Olomoucký, Moravskoslezský = Morava; Vysočina a Jihočeský/Pardubický jsou smíšené → pokud kraj nedává jasnou odpověď, použij jednoduchou aproximaci: zeměpisná délka > 15.6 a zároveň kraj Vysočina → Morava; jinak Čechy). Označ to v kódu jako aproximaci.

## 2. classify.py — kategorie podle jména (pořadí pravidel = priorita, první shoda vyhrává)
Pracuj s celým názvem, malými písmeny. `prvni` = první slovo, `posl` = poslední slovo.
1. `nova` — název začíná „Nový ", „Nová ", „Nové " (mladé sídlo nebo přejmenování)
2. `lhota` — některé slovo je lhota|lhotka|lhoty|lhotky
3. `ujezd` — slovo začíná „újezd"
4. `myti` (mýcení/klučení lesa) — slovo začíná: lazy, lázek?, paseka, paseky, pasek, žďár, mýto, proseč, lazec, lazce, laz, klučov, ruda? (ne). Použij: `lazy|lazce|lazec|paseka|paseky|pasek|žďár|žďárec|proseč|mýto|mýtina|mýtinka|pálená|spálen|spálov`
5. `hrad` — slovo začíná hrad|hrád (Hradec, Hradiště, Hrádek)
6. `nemecke` — posl končí na štejn|štejnec|berk|berg|burk|perk|feld|dorf|grün|man
7. `ovice` — posl končí „ovice" nebo „evice"
8. `ice` — posl končí „ice" nebo „ce" a předchozí znak je souhláska (Litice, Pavlice, Lhotice spadne do lhota? ne – jen přesné slovo lhota…; ok)
9. `any` — posl končí „any" nebo „ané" (obyvatelská jména: Lužany, Dobřany)
10. `ov` — posl končí „ov", „ův", „ín", „in", „ina" ne. Použij: ov|ův|ín|ín
11. `ostatni`
Vypiš počty a 10 náhodných příkladů z každé kategorie (seed 1) pro ruční kontrolu.

## 3. analyze.py → `data/results.json` + výpis
Pro každou kategorii: n, medián a kvartily výšky, medián a kvartily roku první zmínky, podíl obcí se zmínkou do roku 1250 (včetně), podíl do 1350.
Navíc **kontrola zmatení** (hlavní otázka: je jméno jen zástupcem výšky, nebo nese informaci samo?):
- Rozděl obce do výškových pásem po 100 m (do 200, 200–300, …, nad 700). V každém pásmu medián roku zmínky pro kategorie `ice`, `ovice`, `any`, `ov`, `lhota`, `ujezd`, `myti` (jen kde n ≥ 15). Tabulka pásmo × kategorie.
- Totéž odděleně pro Čechy a pro Moravu+Slezsko (jen celkový medián zmínky a výšky podle kategorie).
- Histogram roku první zmínky po 50 letech pro `ice`, `ovice`, `lhota`, `ov` (pro graf).
Ulož `data/obce_klasif.csv` (všechny sloupce + kategorie) a `data/results.json`.

## Výstup pro orchestrátora
Krátké shrnutí: počty, tabulky (výška, zmínka podle kategorie; pásmo × kategorie), nápadné anomálie a chyby klasifikace, které jsi viděl v příkladech. Nic si nevymýšlej; čísla jen z běhu skriptů.
