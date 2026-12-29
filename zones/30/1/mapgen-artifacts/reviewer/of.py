import json
f=json.load(open('findings.json')); print(json.dumps(f['rounds'],indent=0)[-900:])
for x in f['findings']:
    if x['id'] in('F005','F006','F007'): print(json.dumps(x,indent=1))
r=json.load(open('round.json')); print(r['new_remarks'],r['remarks'],r.get('why'),r.get('loop'),r.get('review'))
for h in r['handoffs']:
    if h['from']!='surveyor': print(json.dumps(h))
