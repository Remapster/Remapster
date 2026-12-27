import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.loads(sys.stdin.read())
for k,v in a.items():
    if isinstance(d.get(k),dict): d[k].update(v)
    else: d[k]=v
json.dump(d,open(p,'w'),indent=1)
