import json
for f in json.load(open('findings.json'))['findings']:
  if f['role']=='cartographer': print(f['id'],f['cell'],f['box'],f['status'],f['text'],'\n')
