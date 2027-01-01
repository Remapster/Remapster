import json,sys
p='out/review-delta.json'
try:d=json.load(open(p))
except Exception:d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
for k,v in u.items():
    if isinstance(v,dict): d[k].update(v)
    else: d[k]=v
json.dump(d,open(p,'w'),indent=1)
