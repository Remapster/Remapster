import json,sys
p='out/review-delta.json'
try:
    d=json.load(open(p))
    assert d.get('_r1') or 'S1' not in d['coverage']
except Exception: d={"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{},"new":[],"changes":[]}
for a in sys.argv[1:]:
    k,v=a.split('=',1); d['coverage'][k]=v
json.dump(d,open(p,'w'),indent=1)
