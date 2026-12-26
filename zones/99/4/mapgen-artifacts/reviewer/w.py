import json,os,sys
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d.update({k:v for k,v in json.load(sys.stdin).items() if k!='coverage'}) if False else None
x=json.load(sys.stdin)
d['coverage'].update(x.pop('coverage',{})); d.update(x)
json.dump(d,open(p,'w'),indent=1)
