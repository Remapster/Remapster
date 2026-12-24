import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.load(sys.stdin)
d['coverage'].update(i.get('coverage',{}))
t={n['title'] for n in i.get('new',[])}
d['new']=[n for n in d['new'] if n['title'] not in t]+i.get('new',[])
if 'summary' in i:d['summary']=i['summary']
json.dump(d,open(p,'w'),indent=1)
