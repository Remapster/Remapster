import json
d=json.load(open('round.json'))
print({k:(v if len(str(v))<800 else '...') for k,v in d.items()})
print(json.dumps(d.get('new_remarks'),indent=1))
for h in d['handoffs']:
    print(h['from'],h['id'],h.get('at'),h.get('applies_to'),'\n  ',h['text'][:900])
