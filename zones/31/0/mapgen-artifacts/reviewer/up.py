import json,sys
p='out/review-delta.json';d=json.load(open(p));u=json.load(sys.stdin)
d['coverage'].update(u.get('coverage',{}));d['new']+=u.get('new',[]);d['changes']+=u.get('changes',[])
for k in('summary',):
    if k in u:d[k]=u[k]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
