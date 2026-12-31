import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=sys.argv[1:]
for i in range(0,len(a),2): d["coverage"][a[i]]=a[i+1]
json.dump(d,open(p,'w'),indent=1)
