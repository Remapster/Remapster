import json
for h in json.load(open('round.json'))['handoffs']:
    if h['from']!='surveyor': print(h['from'],h['id'],h.get('at'),h.get('for'),h.get('applies_to'),h['text'],'\n')
