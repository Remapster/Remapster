import json
for f in json.load(open('findings.json'))['findings']:
    print(f['id'],f.get('loop'),f['status'],f['role'],f['cell'],f['box'],f['severity'],f['title'])
    if f.get('loop',0)>=2: print('    ',f['history'][-1].get('by'),f['history'][-1]['text'][:200])
print()
for h in json.load(open('round.json'))['handoffs']:
    if h['from'] =='decorator' or h['from']=='cartographer': print(h['id'],h['from'],h['applies_to'],h['text'],'\n')
r=json.load(open('round.json')); print({k:v for k,v in r.items() if k!='handoffs'})
