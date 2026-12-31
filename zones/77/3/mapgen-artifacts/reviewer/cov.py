import json, os, sys
p = 'out/review-delta.json'
d = json.load(open(p)) if os.path.exists(p) else {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    c, t = a.split('=', 1)
    d['coverage'][c] = t
json.dump(d, open(p, 'w'), indent=1)
print(len(d['coverage']))
