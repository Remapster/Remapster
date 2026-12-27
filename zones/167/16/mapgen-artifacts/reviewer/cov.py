import json,sys
p='out/review-delta.json'
try: d=json.load(open(p))
except Exception: d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d["coverage"].update(u.get("coverage",{})); d["new"]+=u.get("new",[])
for k in("summary","changes","remarks"):
    if k in u:d[k]=u[k]
json.dump(d,open(p,'w'),indent=1)
