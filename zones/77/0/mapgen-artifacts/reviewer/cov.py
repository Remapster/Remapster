"""cov.py CELL=words ... : add coverage words to out/review-delta.json"""
import json, pathlib, sys
p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    cells, words = a.split("=", 1)
    for c in cells.split(","):
        d["coverage"][c] = words
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["coverage"]), "cells")
