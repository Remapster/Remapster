"""add.py: merge a JSON object {coverage, new, summary} from stdin into out/review-delta.json"""
import json, sys, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "out" / "review-delta.json"
d = json.loads(p.read_text()) if p.exists() else {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
x = json.load(sys.stdin)
d["coverage"].update(x.get("coverage", {}))
for n in x.get("new", []):
    d["new"] = [o for o in d["new"] if o["title"] != n["title"]] + [n]
for c in x.get("changes", []):
    d["changes"] = [o for o in d["changes"] if o["id"] != c["id"]] + [c]
if x.get("summary"): d["summary"] = x["summary"]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(d["coverage"]), "cells,", len(d["new"]), "findings")
