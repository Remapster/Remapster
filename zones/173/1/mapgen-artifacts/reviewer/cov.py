import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {}
d.setdefault("format","remapster-review-delta/1")
for k,v in (("summary",""),("notes",{}),("coverage",{}),("new",[]),("changes",[])): d.setdefault(k,v)
x=json.load(sys.stdin)
d["coverage"].update(x.get("coverage",{})); d["new"]+=x.get("new",[])
if "summary" in x: d["summary"]=x["summary"]
json.dump(d,open(p,'w'),indent=1)
