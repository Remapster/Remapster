"""Merge coverage words, given as CELL=words arguments, into out/review-delta.json."""
import json
import pathlib
import sys

p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    k, v = a.split("=", 1)
    d["coverage"][k] = v
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["coverage"]), "cells")
