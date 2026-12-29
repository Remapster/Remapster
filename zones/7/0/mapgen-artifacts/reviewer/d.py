import json
r=json.load(open('round.json'))
print({k:v for k,v in r.items() if k not in('handoffs','new_remarks')})
print(json.dumps(r.get('new_remarks'),indent=1))
for h in r['handoffs']:
    if h['from'] in('decorator','compose') : print(h['id'],h.get('applies_to',{}).get('box'),h['for'],h.get('meant'),h['text'],'\n')
