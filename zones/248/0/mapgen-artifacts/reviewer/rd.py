import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
n=json.load(sys.stdin)
d["coverage"].update(n.get("coverage",{}))
for f in n.get("new",[]):
    d["new"]=[g for g in d["new"] if g["title"]!=f["title"]]+[f]
d["changes"]+=n.get("changes",[])
if n.get("summary"): d["summary"]=n["summary"]
json.dump(d,open(p,"w"),indent=1)
