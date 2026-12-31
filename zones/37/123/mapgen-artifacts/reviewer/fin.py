import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four gates of the remark shut-gates are closed with built wall lines, and the 3D views show shut door leaves in each. All other gates looked at are open arches and drawn open, and every hall can still be reached. No findings."
d['remarks']={"cartographer:shut-gates":"followed"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
