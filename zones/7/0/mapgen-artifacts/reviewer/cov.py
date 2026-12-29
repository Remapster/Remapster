# usage: cov.py  < lines "CELL: words"
import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    if ':' in l:
        c,t=l.strip().split(':',1); d['coverage'][c]=t.strip()
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
