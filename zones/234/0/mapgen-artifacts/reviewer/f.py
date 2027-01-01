import json
d=json.load(open('findings.json'))
for f in d['findings'][14:]: print(json.dumps(f,indent=0)[:3500])
