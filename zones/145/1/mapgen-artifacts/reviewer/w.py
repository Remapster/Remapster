import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"In work.","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.load(sys.stdin)
d["coverage"].update(i.get("c",{})); d["new"]+=i.get("n",[])
if "s" in i: d["summary"]=i["s"]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
print(len(d["coverage"]),len(d["new"]))
