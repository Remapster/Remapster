import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    if ':' in l:
        k,v=l.strip().split(':',1); d['coverage'][k]=v.strip()
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
