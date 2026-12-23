import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[]}
x=json.load(sys.stdin)
d['coverage'].update(x.get('c',{}));d['new']+=x.get('n',[])
d['changes']+=x.get('ch',[])
if 's' in x:d['summary']=x['s']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['new']))
