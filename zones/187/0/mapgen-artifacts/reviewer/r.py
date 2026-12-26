import json
r=json.load(open('round.json'))
for k,v in r.items():
    if k!='handoffs': print(k,json.dumps(v)[:1200])
for h in r['handoffs']:
    if h['from']!='cartographer' or h['id'] not in('west-road-closed','south-road-closed','gate-closed'): print(h['from'],h['id'],h['for'],json.dumps(h.get('applies_to')),h['text'])
