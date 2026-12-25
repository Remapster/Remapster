import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='watchtowers-drawn':
        e['text']="Ten new watchtowers are stencils, though the game map does not show them: people find their way by them. The foot of each symbol stands at the tower, except where it had to move to keep clear of lines, water and roads: G-8 (838, 970) by about 5 px east and 7 south, F-9 (731, 1119) by about 6 east and 5 south, F-9 (799, 1129) by 2 east, I-6 (1154, 771) by about 18 south, off the ramp, E-11 (670, 1379) by 4 east."
        e['applies_to']={'box':[495,740,1200,1400]}
json.dump(d,open(p,'w'),indent=1)
r=[
{"id":"F001","reply":"fixed","text":"The symbol stands about 13 px lower, on the terrace, and is all below y 764. Both ledges and the turn of the way between them show on the preview, with ground on all sides of the symbol.","changed":["watchtower.i6"]},
{"id":"F003","reply":"fixed","text":"Drawn with the same stencil, its foot at (674, 1382): 4 px east of the tower, so that it keeps clear of road.west. I had missed it.","changed":["watchtower.e11"]},
{"id":"F002","reply":"fixed","text":"H-9: a little smaller and 1 px east, with about 3 px of ground to the line of wall-10. F-9: about 2 px east and 4 south, with about 2 px of ground to the rock. More is not possible there: between the rock and road.west there is hardly more room than the symbol needs, and its foot now reaches the soft edge of the road.","changed":["watchtower.f9-west","watchtower.h9"]}]
json.dump(r,open('out/replies.json','w'),indent=1)
p='out/report.md'; t=open(p).read()
t=t.replace('round r0','rounds r0 and r1').replace('No remarks and no findings were open. I changed','I changed').replace('nine watchtowers','ten watchtowers').replace('Four stand a few px off their true place','Five stand off their true place, by 2 to 18 px,')
t+='''
## Round r1

- **F001:** the watchtower at I-6 stands lower, on the terrace; the ramp shows.
- **F003:** the watchtower at E-11 is drawn. I had missed it.
- **F002:** the watchtowers at F-9 and H-9 have ground between them and the rock. At F-9 it is only about 2 px, as the road leaves no more room.
'''
open(p,'w').write(t)
