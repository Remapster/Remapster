import json,sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'out/review-delta.json'
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    c,t=a.split('=',1); d['coverage'][c]=t
p.write_text(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
print(len(d['coverage']))
