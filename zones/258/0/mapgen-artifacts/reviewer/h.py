import json
r=json.load(open('round.json'))
for h in r['handoffs']: print(h['from'],h['id'],h['for'],json.dumps(h.get('applies_to'))[:150],'\n  ',h['text'][:900])
