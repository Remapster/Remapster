import json,sys,pathlib
p=pathlib.Path('out/review-delta.json')
d=json.loads(p.read_text()) if p.exists() else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    k,v=a.split('=',1); d['coverage'][k]=v
p.write_text(json.dumps(d,indent=1))
print(len(d['coverage']))
