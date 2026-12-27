"""cov.py CELL=words ...   add coverage; --new FILE.json appends findings."""
import json, sys, os
p = os.path.join(os.path.dirname(__file__), '..', 'out', 'review-delta.json')
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
a = sys.argv[1:]
if a and a[0] == '--new':
    d["new"] += json.load(open(a[1])); a = a[2:]
for x in a:
    k, v = x.split('=', 1); d["coverage"][k] = v
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells", len(d["new"]), "findings")
