import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) and '--new' not in sys.argv else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin:
    if l.strip():
        k,v=l.strip().split(': ',1); d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1)
