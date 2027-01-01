import json,sys,os
p='out/review-delta.json'; r=json.load(open('round.json'))['review']
d=json.load(open(p)) if os.path.exists(p) else {}
if '--new' in sys.argv: d={"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d['coverage'].update(json.load(sys.stdin)); json.dump(d,open(p,'w'),indent=1)
