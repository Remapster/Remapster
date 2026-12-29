import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"In progress.","remarks":{},"coverage":{},"new":[],"changes":[]}
u=json.loads(sys.argv[1])
d['coverage'].update(u.pop('coverage',{}));d.update(u)
json.dump(d,open(p,'w'),indent=1)
