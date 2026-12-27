"""usage: w.py 'H-8=words' ...   adds words on cells to out/review-delta.json"""
import json, os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'review-delta.json')
d = json.load(open(p)) if os.path.exists(p) else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    k, v = a.split('=', 1)
    d['coverage'][k] = v
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d['coverage']))
