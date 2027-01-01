import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
n=json.load(sys.stdin)
d["coverage"].update(n.pop("coverage",{})); d.update(n)
json.dump(d,open(p,'w'),indent=1)
