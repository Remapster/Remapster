import json
p='out/review-delta.json'; d=json.load(open(p))
t=d['new'][2]['text']
a="has terrain for the first, second and third of those in the south, at (496,1003), (408,1168) and (444,1310)."
assert a in t
d['new'][2]['text']=t.replace(a,"has terrain for three of them, all but the one at (528,785).")
json.dump(d,open(p,'w'),indent=1)
