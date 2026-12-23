import json, os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'review-delta.json')
d = json.load(open(p)) if os.path.exists(p) else {"format": "remapster-review-delta/1", "summary": "", "notes": {}, "coverage": {}, "new": [], "changes": []}
a = json.load(sys.stdin)
d["coverage"].update(a.get("coverage", {}))
for n in a.get("new", []):
    d["new"] = [x for x in d["new"] if x["title"] != n["title"]] + [n]
for c in a.get("changes", []):
    d["changes"] = [x for x in d["changes"] if x["id"] != c["id"]] + [c]
if "summary" in a: d["summary"] = a["summary"]
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d["coverage"]), "cells", len(d["new"]), "findings")
