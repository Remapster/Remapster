import json
d=json.load(open('findings.json')); print(json.dumps([f for f in d['findings'] if f['id']=='F002'],indent=1))
r=json.load(open('round.json')); print(r['new_remarks'],json.dumps([h for h in r['handoffs'] if h['at']>='2026-12-31'],indent=1))
