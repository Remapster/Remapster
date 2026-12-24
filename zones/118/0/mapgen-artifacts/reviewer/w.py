import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.loads(sys.stdin.read())
d['changes']+=u.get('changes',[])
d['coverage'].update(u.get('coverage',{}));d['new']+=u.get('new',[])
if 'summary' in u:d['summary']=u['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
