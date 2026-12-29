import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in progress","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    l=l.strip()
    if l:
        k,v=l.split(': ',1)
        for c in k.split(): d['coverage'][c]=v
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
