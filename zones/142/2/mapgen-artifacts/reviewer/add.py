import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for k,v in json.load(sys.stdin).items():
    if isinstance(d[k],dict): d[k].update(v)
    elif isinstance(d[k],list): d[k]+=v
    else: d[k]=v
json.dump(d,open(p,'w'),indent=1)
