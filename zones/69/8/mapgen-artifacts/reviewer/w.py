import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
n=json.load(sys.stdin)
d["coverage"].update(n.get("coverage",{}));d["new"]+=n.get("new",[])
if "summary" in n:d["summary"]=n["summary"]
json.dump(d,open(p,'w'),indent=1)
