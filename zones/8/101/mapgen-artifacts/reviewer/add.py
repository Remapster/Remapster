import json, os, sys
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'out', 'review-delta.json')
d = json.load(open(p)) if os.path.exists(p) else {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
d['coverage'].update(json.loads(sys.argv[1]))
json.dump(d, open(p, 'w'), indent=1)
print(len(d['coverage']))
