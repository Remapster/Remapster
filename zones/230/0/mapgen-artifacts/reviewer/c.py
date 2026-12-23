import json,os,sys
# usage: c.py '<json: {"coverage":{},"new":[],"notes":{},"summary":""}>'
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","notes":{},"coverage":{},"new":[],"changes":[]}
a=json.loads(sys.stdin.read())
d["coverage"].update(a.get("coverage",{})); d["notes"].update(a.get("notes",{}))
d["new"]+=a.get("new",[]); d["changes"]+=a.get("changes",[])
if "summary" in a: d["summary"]=a["summary"]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False); print(len(d["coverage"]),len(d["new"]))
