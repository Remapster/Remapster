import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
n=json.load(sys.stdin)
for k in("coverage","remarks"): d[k].update(n.get(k,{}))
for k in("new","changes"): d[k]+=n.get(k,[])
if "summary" in n: d["summary"]=n["summary"]
json.dump(d,open(p,'w'),indent=1)
