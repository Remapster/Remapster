"""add.py '<json>': merge coverage / new / summary into out/review-delta.json"""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, 'out', 'review-delta.json')
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
a = json.loads(sys.argv[1])
d["coverage"].update(a.get("coverage", {}))
for f in a.get("new", []):
    d["new"] = [g for g in d["new"] if g["title"] != f["title"]] + [f]
if "summary" in a:
    d["summary"] = a["summary"]
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells,", len(d["new"]), "findings")
