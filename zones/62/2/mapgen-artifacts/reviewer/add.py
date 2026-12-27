import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
n=json.load(sys.stdin)
d["coverage"].update(n.get("coverage",{}))
for k in ("summary","new"):
    if k in n: d[k]=n[k] if k=="summary" else d[k]+n[k]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
print(len(d["coverage"]),"cells",len(d["new"]),"findings")
