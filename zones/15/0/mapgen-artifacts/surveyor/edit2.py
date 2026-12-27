import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='hilltops-count-as-floor':
        a,b=x['text'].split('The trim marks the tops')
        x['text']=a+"The tops of the free-standing hills at (180, 241), (235, 212), (312, 165) and (352, 180), of the rim and of the hills in the south are no floor, though the data counts them."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; t=open(p).read()
i=t.index('- Not floor (new in r4)'); j=t.index('- Seven hidden')
t=t[:i]+"- Tried and taken back in r4: marking the tops of four free-standing hills as not floor. The cover passed with it too, but the wall lines around those hills got gaps. The trim is the same as in r3.\n"+t[j:]
t=t.replace('98.3% of','98.1% of').replace('- Seven hidden places','- Eight hidden places').replace('- The tops of the rim and the southern hills still count','- The tops of all hills and of the rim count')
open(p,'w').write(t)
