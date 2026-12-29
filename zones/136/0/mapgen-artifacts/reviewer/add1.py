import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
i=json.load(sys.stdin)
d['coverage'].update(i.get('coverage',{}));d['new']+=i.get('new',[])
if 'summary' in i:d['summary']=i['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d['coverage']),len(d['new']))
d=json.load(open(p));d['changes']+=i.get('changes',[]);json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
