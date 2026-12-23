import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d.update({k:v for k,v in (x.split('=',1) for x in sys.argv[1:] if x.startswith('summary='))})
for a in sys.argv[1:]:
    k,v=a.split('=',1)
    if k!='summary': d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1)
