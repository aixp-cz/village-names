import csv, re, random, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
VOW = set("aeiouyáéěíóúůýě")
CONS = set("bcčdďfghjklmnňpqrřsštťvwxzž")
MYTI = ("lazy","lazce","lazec","paseka","paseky","pasek","žďár","žďárec","proseč","mýto","mýtina","mýtinka","pálená","spálen","spálov")
NEM = ("štejn","štejnec","berk","berg","burk","perk","feld","dorf","grün","man")
def classify_old(name):
    n = name.lower().strip()
    words = [w for w in re.split(r"[\s\-,()]+", n) if w]
    if not words: return "ostatni"
    posl = words[-1]
    if words[0] in ("nový","nová","nové"): return "nova"
    if any(w in ("lhota","lhotka","lhoty","lhotky") for w in words): return "lhota"
    if any(w.startswith("újezd") for w in words): return "ujezd"
    if any(w.startswith(MYTI) for w in words): return "myti"
    if any(w.startswith(("hrad","hrád")) for w in words): return "hrad"
    if posl.endswith(NEM): return "nemecke"
    if posl.endswith(("ovice","evice")): return "ovice"
    if posl.endswith("ice") or (posl.endswith("ce") and len(posl)>2 and posl[-3] in CONS): return "ice"
    if posl.endswith(("any","ané")): return "any"
    if posl.endswith(("ov","ův","ín")): return "ov"
    return "ostatni"

CUT = (" nad "," pod "," u "," v "," na "," při "," ve ")
ADJ = set("""horní dolní velký velká velké malý malá malé starý stará staré český česká české moravský moravská moravské
vysoký vysoká vysoké kostelní bílý bílá bílé černý černá černé červený červená červené německý německá německé
prostřední zadní přední svatý svatá svaté""".split())
HRAD = {"hradec","hradce","hradiště","hrádek","hrádky","hradisko"}
NEM2 = ("štejn","štejnec","berk","berg","burk","perk","feld","dorf","grün")
def core(name):
    n = " " + name.lower().strip() + " "
    cut = min([n.find(c) for c in CUT if n.find(c) >= 0] or [len(n)])
    n = n[:cut]
    n = re.split(r"\s*-\s*", n.strip())[0]
    words = [w for w in re.split(r"[\s,()]+", n) if w]
    while len(words) > 1 and words[0] in ADJ: words.pop(0)
    return words
def classify(name):
    full = [w for w in re.split(r"[\s\-,()]+", name.lower().strip()) if w]
    words = core(name)
    if not words or not full: return "ostatni"
    posl = words[-1]
    if full[0] in ("nový","nová","nové"): return "nova"
    if any(w in ("lhota","lhotka","lhoty","lhotky") for w in words): return "lhota"
    if any(w.startswith("újezd") for w in words): return "ujezd"
    if any(w.startswith(MYTI) for w in words): return "myti"
    if len(words)==1 and words[0] in HRAD: return "hrad"
    if posl.endswith(NEM2): return "nemecke"
    if posl.endswith(("ovice","evice")): return "ovice"
    if posl.endswith("ice") or (posl.endswith("ce") and len(posl)>2 and posl[-3] not in VOW and posl[-3] in CONS): return "ice"
    if posl.endswith(("any","ané")): return "any"
    if posl.endswith(("ov","ův","ín")): return "ov"
    return "ostatni"
def load():
    rows = list(csv.DictReader(open("data/obce.csv", encoding="utf-8")))
    for r in rows: r["kategorie"] = classify(r["nazev"])
    return rows
if __name__ == "__main__":
    rows = load()
    for r in rows: r["old"] = classify_old(r["nazev"])
    c = Counter(r["kategorie"] for r in rows); co = Counter(r["old"] for r in rows)
    print(f"{'kat':9}{'nove':>6}{'stare(dane)':>12}{'stare(beh)':>11}")
    given = dict(ostatni=2883,ice=1166,ov=1032,ovice=659,any=199,nova=88,lhota=79,ujezd=51,hrad=42,myti=30,nemecke=27)
    for k in given: print(f"{k:9}{c[k]:>6}{given[k]:>12}{co[k]:>11}")
    ch = [r for r in rows if r["old"]!=r["kategorie"]]
    print("zmenilo kategorii:", len(ch), "z", len(rows))
    random.seed(1)
    for r in random.sample(ch, 8): print(f"  {r['nazev']}: {r['old']} -> {r['kategorie']}  (jadro: {' '.join(core(r['nazev']))})")
