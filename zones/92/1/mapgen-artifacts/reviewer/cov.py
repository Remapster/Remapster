import json,sys
p='out/review-delta.json';d=json.load(open(p))
for a in sys.argv[1:]:
    c,t=a.split('=',1);d['coverage'][c]=t
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
