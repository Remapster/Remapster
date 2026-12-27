import json,sys,pathlib
p=pathlib.Path('out/review-delta.json')
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.loads(sys.stdin.read())
d["coverage"].update(i.get("coverage",{}))
d["new"]+=i.get("new",[])
d["changes"]+=i.get("changes",[])
if "summary" in i:d["summary"]=i["summary"]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
print(len(d["coverage"]),"cells",len(d["new"]),"new")
