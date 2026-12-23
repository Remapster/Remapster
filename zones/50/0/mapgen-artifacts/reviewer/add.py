import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d['coverage'].update(u.get('coverage',{}))
d['notes'].update(u.get('notes',{}))
d['new']+=u.get('new',[])
d['changes']+=u.get('changes',[])
if 'summary' in u: d['summary']=u['summary']
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),len(d['new']))
