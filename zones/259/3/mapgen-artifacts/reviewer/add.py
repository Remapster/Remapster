import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
d.update({k:v for k,v in json.loads(sys.argv[1]).items() if k!="coverage"})
d["coverage"].update(json.loads(sys.argv[1]).get("coverage",{}))
json.dump(d,open(p,'w'),indent=1)
