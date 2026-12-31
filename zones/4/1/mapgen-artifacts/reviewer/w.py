import json,sys,os
p='out/review-delta.json'
d=json.load(open(p)) if os.path.exists(p) else {"format":"remapster-review-delta/1","summary":"","remarks":{},"coverage":{},"new":[],"changes":[]}
a=json.load(sys.stdin)
for k in('coverage','remarks'): d[k].update(a.get(k,{}))
for k in('new','changes'): d[k]+=a.get(k,[])
if 'summary' in a: d['summary']=a['summary']
json.dump(d,open(p,'w'),indent=1)
