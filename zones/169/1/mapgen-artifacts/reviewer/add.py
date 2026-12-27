import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
d["coverage"].update(a.get("coverage",{})); d["new"]+=a.get("new",[])
if "summary" in a: d["summary"]=a["summary"]
json.dump(d,open(p,'w'),indent=1); print(len(d["coverage"]),"cells",len(d["new"]),"findings")
