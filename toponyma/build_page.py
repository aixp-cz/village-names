import json, shutil, pathlib

root = pathlib.Path(__file__).parent
docs = root.parent / "docs"  # kořenový docs/ pro GitHub Pages
pod = docs / "podklady"
pod.mkdir(parents=True, exist_ok=True)
(docs / ".nojekyll").write_text("")


def js(path):
    obj = json.loads((root / "data" / path).read_text(encoding="utf-8"))
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


tpl = (root / "page_template.html").read_text(encoding="utf-8")
out = tpl.replace("/*__MAP__*/", js("map.json")).replace("/*__RESULTS__*/", js("results.json"))
(docs / "index.html").write_text(out, encoding="utf-8")

for f in ["fetch.py", "classify.py", "analyze.py"]:
    shutil.copy(root / f, pod / f)
for f in (root / "data").iterdir():
    if f.is_file():
        shutil.copy(f, pod / f.name)
print("OK", (docs / "index.html").stat().st_size)
