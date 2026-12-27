"""cov.py: reads {cell: words} JSON on stdin and merges it into out/review-delta.json."""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(root, "out", "review-delta.json")
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {},
    "coverage": {}, "new": [], "changes": []}
d["coverage"].update(json.load(sys.stdin))
json.dump(d, open(p, "w"), indent=1)
print(len(d["coverage"]), "cells")
