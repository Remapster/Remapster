import json
s=open('scratch/draw.py').read()
s=s.replace("M=[('wall-tf3755',g(0,9)),('wall-t48213',g(9,10)),('wall-t6a56a',g(10,17))]","M=[('wall-tf3755',g(0,9)),('wall-t48213',g(9,10)),('wall-t6a56a',g(10,13)),('wall-1',g(13,14)),('wall-t5c2c8',g(14,17))]")
s=s.replace('''data-layer="walls" d="{P(p,False)}"/>''','''data-layer="walls"{' data-unreached="1"' if k=='wall-1' else ''} d="{P(p,False)}"/>''')
a=s.index("# the stream"); b=s.index("P=lambda"); s=s[:a]+s[b:]
open('scratch/draw.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
  if e['id']=='nw-stream-gap':
    e.clear(); e.update({'id':'nw-stream-plain-floor','for':['decorator','reviewer'],'text':'The shallow strip of water here is plain floor now, as on the game map and the other maps of the zone (F001). The floor runs through at full width, with no gap left to fill: pond-north-west and its edge are to go.','applies_to':{'box':[868,862,884,882]}})
  if e['id']=='west-pool-rim': e['text']+=' The wall round the flooded cave, wall-1, is marked as unreached, so its line is pale (F002).'
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F002','reply':'fixed','text':'wall-t6a56a is split where the floor meets the west pool, at (953,1062) and (935,1083). The part round the flooded cave is wall-1 with data-unreached="1". The wall south of the pool is wall-t5c2c8, at full strength, and so is the nook of the east pool.','changed':['wall-t6a56a','wall-1','wall-t5c2c8']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Everbloom Hollow, 86/5: cartographer, round r0\n\nThere were no remarks and no findings.\n","""# Everbloom Hollow, 86/5: cartographer, round r1

## This round
- **F002, fixed:** the wall round the flooded cave of the west pool is a line of its own now, `wall-1`, marked as unreached, so it is pale. The walls on both sides of it and the nook of the east pool keep their full strength.
- **F001 (the decorator's):** that finding wants plain floor in the way to 86/4. My floor had a gap there for the stream, so I filled it.
- There were no remarks.
""")
r=r.replace("the outer wall in three lines","the outer wall in five lines")
r=r.replace("- **Stream in the north-west:** cut out of the floor, with no wall across the passage. The game map draws plain floor.\n","- **Stream in the north-west:** plain floor, as on the game map, though the data has shallow water there.\n")
r=r.replace("- **Stream:** it is very small. Plain floor, as on the game map, may read better.\n","")
open('out/report.md','w').write(r)
