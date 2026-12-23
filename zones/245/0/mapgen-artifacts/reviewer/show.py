import json
r=json.load(open('round.json'))
for k,v in r.items():
    if k!='handoffs' and k!='new_remarks': print(k,':',json.dumps(v)[:600])
print('NEW',json.dumps(r.get('new_remarks'),indent=0)[:9000])
for h in r['handoffs']: print('\n#',h['from'],h['id'],h.get('for'),json.dumps(h.get('applies_to')),'\n',h['text'])
