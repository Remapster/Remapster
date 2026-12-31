# usage: cov.py  < json {"coverage":{},"new":[]}  merges into out/review-delta.json
import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.load(sys.stdin)
d['coverage'].update(i.get('coverage',{})); d['new']+=i.get('new',[])
if 'summary' in i: d['summary']=i['summary']
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),len(d['new']))
