import json,sys
p='out/review-delta.json'; d=json.load(open(p)); f=json.load(sys.stdin)
d["new"]=[x for x in d["new"] if x["title"]!=f["title"]]+[f]
json.dump(d,open(p,'w'),indent=1); print(len(d["new"]))
