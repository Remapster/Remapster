import json
r=json.load(open('round.json')); print(json.dumps(r['new_remarks']), r.get('why'))
for h in r['handoffs']: 
    if h['from']!='surveyor': print(json.dumps(h))
