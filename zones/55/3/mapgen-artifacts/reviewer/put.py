import json,sys
p='out/review-delta.json';d=json.load(open(p));n=json.load(sys.stdin)
d['coverage'].update(n.get('coverage',{}));d['new']+=n.get('new',[]);d['summary']=n.get('summary',d['summary'])
json.dump(d,open(p,'w'),indent=1)
