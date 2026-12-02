import csv, json, sys, random, statistics as st
from collections import defaultdict
from classify import load
sys.stdout.reconfigure(encoding="utf-8")
rows = load()
for r in rows:
    r["v"] = float(r["vyska"]) if r["vyska"] else None
    r["z"] = int(r["zminka"]) if r["zminka"] else None
with open("data/obce_klasif.csv","w",encoding="utf-8",newline="") as f:
    cols = ["qid","nazev","lat","lon","vyska","zminka","okres","kraj","zeme","kategorie"]
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for r in rows: w.writerow({c:r[c] for c in cols})
CATS = ["nova","lhota","ujezd","myti","hrad","nemecke","ovice","ice","any","ov","ostatni"]
def q(xs):
    if not xs: return None
    if len(xs)<2: return [xs[0]]*3
    a = st.quantiles(xs, n=4, method="inclusive"); return [round(a[0],1), round(a[1],1), round(a[2],1)]
def med(xs): return round(st.median(xs),1) if xs else None
res = {"kategorie":{}, "pasma":{}, "zeme":{}, "hist":{}}
print(f"{'kat':8}{'n':>6}{'nV':>6} {'vyska Q1/med/Q3':>20}{'nZ':>6} {'zminka Q1/med/Q3':>20}{'<=1250':>8}{'<=1350':>8}")
for c in CATS:
    rs = [r for r in rows if r["kategorie"]==c]
    vs = [r["v"] for r in rs if r["v"] is not None]; zs = [r["z"] for r in rs if r["z"] is not None]
    d = {"n":len(rs),"n_vyska":len(vs),"vyska_q":q(vs),"n_zminka":len(zs),"zminka_q":q(zs),
         "podil_do_1250": round(sum(z<=1250 for z in zs)/len(zs),3) if zs else None,
         "podil_do_1350": round(sum(z<=1350 for z in zs)/len(zs),3) if zs else None}
    res["kategorie"][c]=d
    print(f"{c:8}{d['n']:>6}{d['n_vyska']:>6} {str(d['vyska_q']):>20}{d['n_zminka']:>6} {str(d['zminka_q']):>20}{d['podil_do_1250']!s:>8}{d['podil_do_1350']!s:>8}")
# pasma
def band(v):
    if v<200: return "<200"
    if v>=700: return ">=700"
    lo=int(v//100)*100; return f"{lo}-{lo+100}"
BANDS=["<200","200-300","300-400","400-500","500-600","600-700",">=700"]
PC=["ice","ovice","any","ov","lhota","ujezd","myti"]
cell=defaultdict(list); bn=defaultdict(int)
for r in rows:
    if r["v"] is None or r["z"] is None: continue
    cell[(band(r["v"]),r["kategorie"])].append(r["z"])
print("\nMedian roku zmínky: pásmo x kategorie (n>=15), v závorce n")
print(f"{'pasmo':9}"+"".join(f"{c:>12}" for c in PC))
for b in BANDS:
    line=f"{b:9}"; res["pasma"][b]={}
    for c in PC:
        xs=cell[(b,c)]
        if len(xs)>=15:
            res["pasma"][b][c]={"n":len(xs),"median":med(xs)}; line+=f"{med(xs):>7.0f}({len(xs):>3})"
        else:
            line+=f"{'-':>7}({len(xs):>3})"
    print(line)
print("\nZeme x kategorie: median vyska / median zminka (n)")
for zeme in ("Čechy","Morava a Slezsko"):
    res["zeme"][zeme]={}
    print(zeme)
    for c in CATS:
        rs=[r for r in rows if r["kategorie"]==c and r["zeme"]==zeme]
        vs=[r["v"] for r in rs if r["v"] is not None]; zs=[r["z"] for r in rs if r["z"] is not None]
        res["zeme"][zeme][c]={"n":len(rs),"median_vyska":med(vs),"median_zminka":med(zs),"n_zminka":len(zs)}
        print(f"  {c:8} n={len(rs):>4} vyska={med(vs)} zminka={med(zs)} (nZ={len(zs)})")
H=["ice","ovice","lhota","ov"]
bins=list(range(0,2000,50))
print("\nHistogram roku zmínky (po 50 letech)")
for c in H:
    zs=[r["z"] for r in rows if r["kategorie"]==c and r["z"] is not None]
    h=defaultdict(int)
    for z in zs: h[z//50*50]+=1
    res["hist"][c]={str(b):h[b] for b in sorted(h)}
    print(c, {b:h[b] for b in sorted(h)})

# --- hromadne roky
MASS=[1352,1131,1227,1318,1349,1379]
print("\nHromadne roky: podil obci (s rokem zminky) podle kategorie, %")
res["hromadne"]={}
zr=[r for r in rows if r["z"] is not None]
print(f"{'kat':9}"+"".join(f"{y:>8}" for y in MASS))
for c in CATS+["VSE"]:
    rs=[r for r in zr if c=="VSE" or r["kategorie"]==c]
    line=f"{c:9}"
    for y in MASS:
        p=100*sum(r["z"]==y for r in rs)/len(rs) if rs else 0
        res["hromadne"].setdefault(str(y),{})[c]=round(p,2); line+=f"{p:>8.2f}"
    print(line+f"   (n={len(rs)})")
print("\nHromadne roky podle zeme (% , pocet)")
for zeme in ("Čechy","Morava a Slezsko"):
    rs=[r for r in zr if r["zeme"]==zeme]
    print(zeme,f"(n={len(rs)})", {y:(round(100*sum(r['z']==y for r in rs)/len(rs),2), sum(r['z']==y for r in rs)) for y in MASS})
print("\nPocty roku celkem:", {y:sum(r['z']==y for r in zr) for y in MASS})
random.seed(2)
for y in MASS:
    rs=[r for r in zr if r["z"]==y]
    print(f"{y}: "+"; ".join(f"{r['nazev']} ({r['okres']}, {r['kategorie']})" for r in random.sample(rs,min(5,len(rs)))))
# --- robustnost
def pasmo_table(excl, title):
    cell=defaultdict(list)
    for r in rows:
        if r["v"] is None or r["z"] is None or r["z"] in excl: continue
        cell[(band(r["v"]),r["kategorie"])].append(r["z"])
    print("\n"+title); print(f"{'pasmo':9}"+"".join(f"{c:>12}" for c in PC))
    out={}
    for b in BANDS:
        line=f"{b:9}"; out[b]={}
        for c in PC:
            xs=cell[(b,c)]
            if len(xs)>=15: out[b][c]={"n":len(xs),"median":med(xs)}; line+=f"{med(xs):>7.0f}({len(xs):>3})"
            else: line+=f"{'-':>7}({len(xs):>3})"
        print(line)
    return out
res["pasma_bez_hromadnych"]=pasmo_table(set(MASS),"Pasmo x kategorie po vyrazeni roku "+str(MASS))
# --- map
CODE={c:i for i,c in enumerate(CATS)}
m=[[r["nazev"],round(float(r["lat"]),4),round(float(r["lon"]),4),int(r["v"]) if r["v"] is not None else None,r["z"],CODE[r["kategorie"]],r["okres"]] for r in rows]
json.dump({"kategorie":CATS,"data":m},open("data/map.json","w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
print("\nmap.json:",len(m),"obci; kody:",CODE)
json.dump(res,open("data/results.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
