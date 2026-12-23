import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {}
d.setdefault('format','remapster-review-delta/1');d.setdefault('summary','')
for k,v in (('notes',{}),('coverage',{}),('new',[]),('changes',[])): d.setdefault(k,v)
a=json.load(sys.stdin)
d['coverage'].update(a.get('coverage',{}));d['new']+=a.get('new',[])
if 'summary' in a:d['summary']=a['summary']
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']),len(d['new']))
