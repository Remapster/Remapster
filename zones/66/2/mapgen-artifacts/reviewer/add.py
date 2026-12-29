import json,sys
p='out/review-delta.json'; d=json.load(open(p)); a=json.load(sys.stdin)
d['coverage'].update(a.get('coverage',{})); d['new']+=a.get('new',[]); d['changes']+=a.get('changes',[])
if 'summary' in a: d['summary']=a['summary']
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
