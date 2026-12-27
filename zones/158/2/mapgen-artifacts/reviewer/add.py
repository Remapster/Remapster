import json,sys
p='out/review-delta.json';d=json.load(open(p));a=json.load(open(sys.argv[1]))
d['coverage'].update(a.get('coverage',{}));d['new']+=a.get('new',[])
if 'summary' in a:d['summary']=a['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
