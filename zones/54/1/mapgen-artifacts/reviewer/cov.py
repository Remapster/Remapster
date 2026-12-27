import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
x=json.load(sys.stdin)
d['coverage'].update(x.get('c',{}))
for n in x.get('n',[]):
    d['new']=[o for o in d['new'] if o['title']!=n['title']]+[n]
for c in x.get('ch',[]):
    d['changes']=[o for o in d['changes'] if o['id']!=c['id']]+[c]
if 's' in x: d['summary']=x['s']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
