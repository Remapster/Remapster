import json,sys,pathlib
p=pathlib.Path('out/review-delta.json')
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d["coverage"].update(u.get("coverage",{})); d["new"]+=u.get("new",[])
if "summary" in u: d["summary"]=u["summary"]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)); print(len(d["coverage"]),len(d["new"]))
