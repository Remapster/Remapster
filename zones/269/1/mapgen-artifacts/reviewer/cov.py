import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d['coverage'].update(u.get('coverage',{})); d['new']+=u.get('new',[])
for k in('summary',):
    if k in u:d[k]=u[k]
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),len(d['new']))
