import json,sys
p='out/review-delta.json'
d=json.load(open(p))
a=sys.argv[1:]
for c,t in zip(a[::2],a[1::2]): d['coverage'][c]=t
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
