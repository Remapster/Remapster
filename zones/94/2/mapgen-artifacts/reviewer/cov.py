"""cov.py CELL=words ... : merge coverage words into out/review-delta.json"""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, "out", "review-delta.json")
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {},
    "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    k, v = a.split("=", 1)
    d["coverage"][k] = v
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells")
