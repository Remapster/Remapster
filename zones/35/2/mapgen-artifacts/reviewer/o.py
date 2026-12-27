import json
d=json.load(open('findings.json')); fs=d['findings'] if isinstance(d,dict) else d
for f in [x for x in fs if x["id"]=="F005"]: print(json.dumps(f,indent=0,ensure_ascii=False)[:3500]); print('----')
