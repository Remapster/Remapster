import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
x=json.load(sys.stdin)
d["coverage"].update(x.get("c",{})); d["changes"]+=x.get("ch",[]); d["new"]+=x.get("n",[])
if "s" in x: d["summary"]=x["s"]
json.dump(d,open(p,"w"),indent=1)
