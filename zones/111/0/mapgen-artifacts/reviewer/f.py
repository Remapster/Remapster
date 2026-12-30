import json
for f in json.load(open('findings.json'))['findings']:
    if f['id'] in('F008','F009','F010','F011'): print(json.dumps(f,indent=1))
