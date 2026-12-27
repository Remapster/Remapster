import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in ('stair-tops-look-open','south-exit-sides')]
for e in h:
    if e['id']=='spirals-differ':
        e['text']=e['text'].split(' They end at')[0]+" They end at the cartographer's line at u 704, the edge of the stairs 12 yalms up; the way in from the hall is the open foot on the east side."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a,b=s.split('## Unsure')
b='\n'.join(l for l in b.split('\n') if 'stair-tops-look-open' not in l and 'south-exit-sides' not in l)
s=a.replace('round r0','round r1')+'## Unsure'+b.rstrip()+"""

## Round r1
No findings for the decorator. The floorplan changed in two places I had asked about:
- The top end of each spiral now has a line (F001). My last tread of each lay under it, so both are taken out.
- The sides of the south exit are plain now (F002). Nothing of mine had to change.
"""
open(p,'w').write(s)
