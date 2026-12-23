import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[]}
u=json.load(sys.stdin)
for k,v in u.items():
    if k in('coverage','notes'): d[k].update(v)
    elif k in('new','changes'): d[k]+=v
    else: d[k]=v
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
