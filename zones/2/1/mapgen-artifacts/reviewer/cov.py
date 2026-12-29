import json, os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'review-delta.json')
d = {"format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
if os.path.exists(p):
    d = json.load(open(p, encoding='utf-8'))
for a in sys.argv[1:]:
    c, t = a.split('=', 1)
    d['coverage'][c] = t
json.dump(d, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(d['coverage']), 'cells')
