import json,sys
p='out/review-delta.json';d=json.load(open(p));n=json.load(sys.stdin)
for k,v in n.items():
    if isinstance(v,dict): d[k].update(v)
    elif isinstance(v,list): d[k]+=v
    else: d[k]=v
json.dump(d,open(p,'w'),indent=1)
