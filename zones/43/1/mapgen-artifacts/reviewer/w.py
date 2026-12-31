import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
d["coverage"].update(a.get("c",{})); d["new"]+=a.get("n",[]); d["changes"]+=a.get("x",[]); d["remarks"].update(a.get("r",{}))
if a.get("s"): d["summary"]=a["s"]
json.dump(d,open(p,'w'),indent=1)
print(len(d["coverage"]),"cells",len(d["new"]),"new")
