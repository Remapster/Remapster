import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.loads(sys.argv[1])
d['coverage'].update(a.get('coverage',{})); d['changes']+=a.get('changes',[]); d['new']+=a.get('new',[]); d['summary']=a.get('summary',d['summary'])
json.dump(d,open(p,'w'),indent=1)
