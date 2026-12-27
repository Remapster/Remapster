import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
d["coverage"].update(a.get("coverage",{})); d["new"]+=a.get("new",[])
d["changes"]+=a.get("changes",[])
if "summary" in a: d["summary"]=a["summary"]
json.dump(d,open(p,'w'),indent=1)
