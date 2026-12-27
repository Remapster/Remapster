"""rv.py cov CELL WORDS [CELL WORDS ...] | rv.py new < finding.json | rv.py summary TEXT"""
import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out/review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
a = sys.argv[1:]
if a[0] == "cov":
    for c, w in zip(a[1::2], a[2::2]): d["coverage"][c] = w
elif a[0] == "new":
    x = json.load(sys.stdin); d["new"] += x if isinstance(x, list) else [x]
elif a[0] == "summary": d["summary"] = a[1]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["coverage"]), "cells,", len(d["new"]), "findings")
