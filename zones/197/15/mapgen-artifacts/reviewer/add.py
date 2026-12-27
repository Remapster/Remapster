import json,sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'out'/'review-delta.json'
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d["coverage"].update(u.get("coverage",{}))
d["new"]+=u.get("new",[])
if "summary" in u: d["summary"]=u["summary"]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
print(len(d["coverage"]),"cells",len(d["new"]),"findings")
