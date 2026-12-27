import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
x=json.load(sys.stdin)
d["coverage"].update(x.get("coverage",{}))
d["new"]+=x.get("new",[])
d["changes"]+=x.get("changes",[])
if "summary" in x: d["summary"]=x["summary"]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d["coverage"]),len(d["new"]))
