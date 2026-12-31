"""Add cell words: cov.py CELL "words" [CELL "words" ...]"""
import json
import os
import sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "review-delta.json")
d = {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
if os.path.exists(P):
    d = json.load(open(P))
a = sys.argv[1:]
for c, w in zip(a[::2], a[1::2]):
    d["coverage"][c] = w
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells")
