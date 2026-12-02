import urllib.request, urllib.parse, csv, io, os
URL = "https://query.wikidata.org/sparql"
import time
def run(q, tries=3):
    for t in range(tries):
        try:
            req = urllib.request.Request(URL, data=urllib.parse.urlencode({"query": q}).encode(),
                headers={"User-Agent": "toponym-research-bot/0.1", "Accept": "text/csv"})
            raw = urllib.request.urlopen(req, timeout=300).read().decode("utf-8")
            return list(csv.DictReader(io.StringIO(raw)))
        except Exception as e:
            print("retry", e); time.sleep(5)
    raise SystemExit("query failed")
B = "?o wdt:P31 wd:Q5153359 ."
Q = {
 "base": "SELECT ?o (SAMPLE(?n) AS ?nazev) WHERE { %s OPTIONAL { ?o rdfs:label ?n FILTER(LANG(?n)='cs') } } GROUP BY ?o" % B,
 "coord": "SELECT ?o (SAMPLE(?la) AS ?lat) (SAMPLE(?lo) AS ?lon) WHERE { %s ?o p:P625/psv:P625 ?c . ?c wikibase:geoLatitude ?la ; wikibase:geoLongitude ?lo } GROUP BY ?o" % B,
 "vyska": "SELECT ?o (AVG(?v) AS ?vyska) WHERE { %s ?o wdt:P2044 ?v } GROUP BY ?o" % B,
 "zminka": "SELECT ?o (MIN(?y) AS ?zminka) WHERE { %s ?o wdt:P1249 ?d . BIND(YEAR(?d) AS ?y) } GROUP BY ?o" % B,
 "okres": "SELECT ?o (SAMPLE(?l) AS ?okres) WHERE { %s ?o wdt:P131 ?ok . ?ok rdfs:label ?l FILTER(LANG(?l)='cs') } GROUP BY ?o" % B,
 "kraj": "SELECT ?o (SAMPLE(?l) AS ?kraj) WHERE { %s ?o wdt:P131/wdt:P131 ?k . ?k wdt:P31 wd:Q38911 . ?k rdfs:label ?l FILTER(LANG(?l)='cs') } GROUP BY ?o" % B,
}
merged = {}
for name, q in Q.items():
    res = run(q)
    print(name, len(res))
    for r in res:
        qid = r["o"].rsplit("/", 1)[-1]
        merged.setdefault(qid, {}).update({k: v for k, v in r.items() if k != "o"})
rows = []
for qid, d in merged.items():
    d = dict(d); d["o"] = "x/" + qid; rows.append(d)
for r in rows:
    for k in ("nazev","lat","lon","vyska","zminka","okres","kraj"): r.setdefault(k, "")
out = []
seen = set()
for r in rows:
    qid = r["o"].rsplit("/", 1)[-1]
    if qid in seen: continue
    seen.add(qid)
    kraj = r["kraj"]
    lon = float(r["lon"]) if r["lon"] else None
    # APROXIMACE: Morava = JMK, ZLK, OLK, MSK; Vysočina s lon > 15.6 -> Morava; jinak Čechy
    if any(k in kraj for k in ("Jihomorav", "Zlín", "Olomouc", "Moravskoslez")):
        zeme = "Morava a Slezsko"
    elif "Vysočina" in kraj and lon is not None and lon > 15.6:
        zeme = "Morava a Slezsko"
    else:
        zeme = "Čechy"
    vyska = r["vyska"]
    if vyska: vyska = "%.1f" % float(vyska)
    zm = r["zminka"]
    if zm: zm = str(int(float(zm)))
    out.append(dict(qid=qid, nazev=r["nazev"], lat=r["lat"], lon=r["lon"], vyska=vyska, zminka=zm,
                    okres=r["okres"], kraj=kraj, zeme=zeme))
with open("data/obce.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
n = len(out)
print("obci:", n)
for k in ("nazev","lat","vyska","zminka","okres","kraj"):
    print(k, sum(1 for o in out if o[k]))
from collections import Counter
print(Counter(o["zeme"] for o in out)); print(Counter(o["kraj"] for o in out))
