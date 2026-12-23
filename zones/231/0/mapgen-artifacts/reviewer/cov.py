import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","notes":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin.read().strip().splitlines():
    k,v=l.split('|',1); d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1)
