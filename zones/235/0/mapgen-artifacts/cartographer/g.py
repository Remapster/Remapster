import json,re
d=json.load(open('findings.json')); d=d if isinstance(d,list) else d.get('findings',d)
for f in d:
    s=json.dumps(f)
    if re.search('auction|crossing-gate|gold build',s,re.I) and f['id'] not in('F012','F025'): print(s[:1800],'\n')
