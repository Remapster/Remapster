import json
d=json.load(open('findings.json'))
for f in d['findings']:
    if f['id'] in('F007','F008','F009','F010'): print(f['id'],f['role'],f['status'],f['severity'],json.dumps(f['history'][1:],indent=1))
r=json.load(open('round.json'))
print(r['new_remarks'])
for h in r['handoffs']:
    if h['at']>='2026-12-31': print(h['from'],h['id'],h.get('for'),h['text'],'\n')
