import json
for f in json.load(open('findings.json'))['findings']:
    if f['id'] in('F010','F011'): print(f['id'],json.dumps(f['history'],indent=1))
r=json.load(open('round.json'));print(r.get('new_remarks'))
for h in r['handoffs']:
    if h['id'] in('ways-darker-fill','tor-hook','tor-touches-hills'): print(h['id'],h['text'])
