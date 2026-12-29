import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d['coverage'].update(json.loads(sys.argv[1]))
if len(sys.argv)>2: d['new']+=json.loads(sys.argv[2])
if len(sys.argv)>3: d['summary']=sys.argv[3]
json.dump(d,open(p,'w'),indent=1)
