import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin);d['coverage'].update(a.get('c',{}));d['new']+=a.get('n',[]);d['changes']+=a.get('g',[])
if 's' in a:d['summary']=a['s']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d['coverage']),len(d['new']),len(d['changes']))
