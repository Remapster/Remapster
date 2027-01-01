"""Add cells' words to out/review-delta.json: cov.py "H-8=words" ..."""
import json
import pathlib
import sys

p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {},
    "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    cells, words = a.split("=", 1)
    for c in cells.split(","):
        d["coverage"][c] = words
p.write_text(json.dumps(d, indent=1) + "\n")
print(len(d["coverage"]), "cells")
