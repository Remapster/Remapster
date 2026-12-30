import json,sys
p='out/review-delta.json';d=json.load(open(p))
for a in sys.argv[1:]:
    k,v=a.split('=',1)
    for c in k.split(','): d['coverage'][c]=v
json.dump(d,open(p,'w'),indent=1)
