import json
d=json.load(open("findings.json"))
for f in d["findings"]:
    if f["status"]=="open": print(json.dumps(f,indent=1))
r=json.load(open("round.json")); print(r["new_remarks"])
for h in r["handoffs"]:
    if h["at"]>="2026-12-30": print(json.dumps(h))
