"""Merge a JSON object from stdin into out/review-delta.json: coverage and notes are updated, new and changes are appended."""
import json
import os
import sys

P = "out/review-delta.json"
d = {"format": "remapster-review-delta/1", "summary": "", "notes": {}, "coverage": {}, "new": [], "changes": []}
if os.path.exists(P):
    d = json.load(open(P))
x = json.load(sys.stdin)
for k in ("coverage", "notes"):
    d[k].update(x.get(k, {}))
for k in ("new", "changes"):
    d[k] += x.get(k, [])
if "summary" in x:
    d["summary"] = x["summary"]
json.dump(d, open(P, "w"), indent=1)
print(len(d["coverage"]), "cells", len(d["new"]), "new")
