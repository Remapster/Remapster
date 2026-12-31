import json,sys
p='out/review-delta.json';d=json.load(open(p))
a=sys.argv[1:]
d['coverage'].update(zip(a[::2],a[1::2]))
json.dump(d,open(p,'w'),indent=1)
