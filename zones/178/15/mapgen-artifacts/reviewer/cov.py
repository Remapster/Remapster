"""cov.py CELL "words" [CELL "words" ...]: adds cell words to out/review-delta.json."""
import json, os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "review-delta.json")
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
a = sys.argv[1:]
d["coverage"].update(zip(a[::2], a[1::2]))
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells")
