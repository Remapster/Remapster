import json,sys
p='out/review-delta.json'
try:d=json.load(open(p))
except FileNotFoundError:d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
d['coverage'].update(u.get('coverage',{}));d['new']+=u.get('new',[]);d['changes']+=u.get('changes',[])
if 'summary' in u:d['summary']=u['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d['coverage']),len(d['new']))
