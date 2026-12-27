"""cov.py '{"H-8": "words"}': add words to the coverage of out/review-delta.json."""
import json, os, sys
p = 'out/review-delta.json'
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {},
    "coverage": {}, "new": [], "changes": []}
d['coverage'].update(json.loads(sys.argv[1]))
json.dump(d, open(p, 'w'), indent=1)
print(len(d['coverage']))
