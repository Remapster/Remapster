import json,sys
p='out/review-delta.json';d=json.load(open(p));u=json.loads(sys.argv[1])
d['coverage'].update(u.get('coverage',{}));d['new']+=u.get('new',[])
if 'summary' in u:d['summary']=u['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
