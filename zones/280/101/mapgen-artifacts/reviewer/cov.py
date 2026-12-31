import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=sys.argv[1:]
d['coverage'].update(zip(a[::2],a[1::2]))
json.dump(d,open(p,'w'),indent=1)
print(len(d['coverage']))
