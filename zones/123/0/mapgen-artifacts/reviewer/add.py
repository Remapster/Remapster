import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"Review under way.","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.load(sys.stdin)
d["coverage"].update(i.get("coverage",{}))
d["new"]+=i.get("new",[])
if "summary" in i: d["summary"]=i["summary"]
json.dump(d,open(p,"w"),indent=1)
print(len(d["coverage"]),"cells",len(d["new"]),"new")
