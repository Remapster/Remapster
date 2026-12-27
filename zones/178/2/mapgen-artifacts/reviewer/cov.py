import json,sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'out/review-delta.json'
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    k,v=a.split('=',1)
    for c in k.split(','): d["coverage"][c]=v
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
print(len(d["coverage"]),"cells")
