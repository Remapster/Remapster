"""usage: cov.py file.json : merge {coverage, new, remarks, summary} into out/review-delta.json"""
import json, os, sys
p = 'out/review-delta.json'
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
a = json.load(open(sys.argv[1]))
d['coverage'].update(a.get('coverage', {}))
d['remarks'].update(a.get('remarks', {}))
for n in a.get('new', []):
    d['new'] = [x for x in d['new'] if x['title'] != n['title']] + [n]
if a.get('summary'):
    d['summary'] = a['summary']
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d['coverage']), 'cells', len(d['new']), 'new')
