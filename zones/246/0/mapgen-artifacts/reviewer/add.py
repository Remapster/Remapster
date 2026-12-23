import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
d["coverage"].update(a.get("coverage",{}));d["notes"].update(a.get("notes",{}))
d["new"]+=a.get("new",[])
if "summary" in a:d["summary"]=a["summary"]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d["coverage"]),len(d["new"]))
