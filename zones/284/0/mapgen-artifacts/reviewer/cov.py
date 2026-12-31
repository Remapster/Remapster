"""cov.py CELL=words ...: add coverage words to out/review-delta.json."""
import json
import pathlib
import sys

p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {},
    "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    cell, words = a.split("=", 1)
    d["coverage"][cell] = words
p.write_text(json.dumps(d, indent=1) + "\n")
print(len(d["coverage"]), "cells")
