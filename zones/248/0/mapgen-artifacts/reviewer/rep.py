import json
for f in json.load(open('findings.json'))['findings']:
    if f['status']=='open' or f['id'] in('F004','F005'): print(json.dumps(f,indent=1))
for h in json.load(open('round.json'))['handoffs']:
    if h['from']=='decorator' and h.get('at','')>='2026-12-31': print(h['id'],h.get('applies_to'),h['text'],'\n')
