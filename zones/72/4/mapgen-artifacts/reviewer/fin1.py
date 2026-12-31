import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-8']='unchanged: east way and middle chamber, their doorways open'
d['coverage']['I-9']='unchanged: west half of the east chamber'
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
i=s.index('## Routes')
s='''# Review r1, map 72/4 (Alzadaal Undersea Ruins), regeneration ticket #785

The way into Silver Sea Remnants now has its name (F010 fixed), and nothing else on the map changed. Nothing new, and no finding is open. The three changed remarks were followed already in r0. F010 is no duplicate of F002: one is about the missing name, the other about the width of the stairs at the same spot.

'''+s[i:]
a='but nothing says that this is the way into Silver Sea Remnants. Raised.'
assert a in s
s=s.replace(a,'and the name beside them now says that this is the way into Silver Sea Remnants (F010, cleared up).')
open(p,'w').write(s)
