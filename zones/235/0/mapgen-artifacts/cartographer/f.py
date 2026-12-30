import json
d=json.load(open('findings.json')); d=d if isinstance(d,list) else d.get('findings',d)
for f in d:
    if f['id'] in('F053','F012','F025','F046'): print(json.dumps(f)[:2500])
