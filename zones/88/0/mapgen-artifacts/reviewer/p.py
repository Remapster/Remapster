import json
r=json.load(open('round.json'))
for h in r['handoffs']: print(h['id'],h['from'],h['at'],h.get('applies_to'),'\n  ',h['text'])
print({k:v for k,v in r.items() if k!='handoffs'})
