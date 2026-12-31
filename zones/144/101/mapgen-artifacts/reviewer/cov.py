import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
for l in sys.stdin.read().strip().splitlines():
    c,t=l.split(': ',1)
    for k in c.split(): d['coverage'][k]=t
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']))
