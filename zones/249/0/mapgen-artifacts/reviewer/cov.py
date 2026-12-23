import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"In progress.","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d["coverage"].update(u.get("coverage",{}))
d["new"]+=u.get("new",[])
if "summary" in u: d["summary"]=u["summary"]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d["coverage"]),"cells",len(d["new"]),"new")
