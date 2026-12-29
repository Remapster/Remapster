import json, sys
p = 'out/review-delta.json'
d = json.load(open(p))
for a in sys.argv[1:]:
    c, w = a.split('=', 1)
    d['coverage'][c] = w
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print(len(d['coverage']))
