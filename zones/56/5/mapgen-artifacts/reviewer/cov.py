import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
d.update({k:v for k,v in json.load(sys.stdin).items() if k not in("coverage","add")} if 0 else {})
i=json.load(sys.stdin)
d["coverage"].update(i.get("coverage",{})); d["new"]+=i.get("add",[])
if "summary" in i: d["summary"]=i["summary"]
json.dump(d,open(p,'w'),indent=1)
