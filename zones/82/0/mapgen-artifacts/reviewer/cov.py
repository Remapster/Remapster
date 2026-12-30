import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) and os.path.exists('scratch/started') else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
open('scratch/started','w').close()
d['coverage'].update(json.load(sys.stdin))
json.dump(d,open(p,'w'),indent=1)
