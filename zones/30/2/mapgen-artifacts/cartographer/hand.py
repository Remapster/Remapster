import json,re
s=open('out/drawing.svg').read();H=[]
def e(i,fo,t,box=None,**k):
    d={'id':i,'for':fo,'text':t}
    if box: d['applies_to']={'box':box}
    H.append({**d,**k})
R=['decorator','reviewer']
for a,body in re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',s,re.S):
    m=re.search(r'data-layer="floor-L0"[^>]* d="M([^Z]+)Z',body)
    if not m: continue
    p=[tuple(map(int,x.split(','))) for x in m[1].strip().split(' L')]
    b=[min(x for x,_ in p)-1,min(y for _,y in p)-1,max(x for x,_ in p)+1,max(y for _,y in p)+1]
    e('cut-off-'+a,['reviewer'],'This floor is cut off from all other floor by drops or open air, in the 3D too. The brief lists no exit on this map. No break in the wall is missing.',b,meant=True)
e('two-valleys-closed',R,'The game map draws a walkway through two short valleys, at (1055, 1047) and (1190, 1120). The height map and the 3D show ground at 15 yalm there, as high as the plateau, with a rock face of about 5 yalm at each end. They are drawn closed, after the data.',[1025,1035,1205,1155])
e('pale-lines',R,'Pale lines (data-unreached) are the tops of the cliffs, the high terraces, the north edge and the low land the game map leaves unfilled. They are lines only, with no floor, as on the game map. Their open north ends are where the 3D or the game map stops.',[840,735,1590,1300])
e('central-floor-from-heights',['reviewer'],'The walkable data has no floor for the central land. Its floor here is the low ground (about -5 to 3.5 yalm) out to the edge of the grass, taken from the height map and checked against the filled parts of the game map.',[776,846,1492,1272])
e('pit-k9',R,'Open air round a rock pillar: a pit, with the pillar as the second closed part of its line. No floor of this map lies below.',[1320,1096,1368,1144])
e('island-outlines',['reviewer'],'The islands follow the edge of their grass, so on those with a sloping rim the line lies outside the walkable data.',[420,940,1662,1458])
e('mound-f10',R,'The oval in the island at F-10 is a mound nobody walks on, not a hole: high ground inside a ledge.',[704,1246,798,1312])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Riverne - Site #A01, map 30/2: cartographer, r0

There was no feedback and there were no findings.

## Drawn
- The central land as five separate pieces of floor: the low ground at the foot of the plateau. The walkable data has none of it, so the shapes come from the height map; the filled parts of the game map show which land is walked.
- The 16 floating islands with walkable floor, each along the edge of its grass. The one at F-10 has a ledge round its mound.
- A pit round the rock pillar at K-9.
- Pale lines with no floor for what nobody reaches: cliff tops, high terraces, the north edge, the land at G-6 and L-7, the pocket at H-9 and I-9, two land pieces at K-10.

## Left out on purpose
- The loose floating rocks, the land around (600, 840) and the lone floor tile at K-7. The game map draws none of them.
- The straight ends of the 3D in the north: no walls there.
- The traced lines. The edges were measured again from the height map, so the ids are new.

## Unsure
- Two valleys that the game map draws as walkways, at (1055, 1047) and (1190, 1120), are closed here: the 3D shows rock faces of about 5 yalm. If players do walk there, three pieces of the central land join.
- Whether players reach all five pieces of the central land. The data cannot say.
- Whether G-6 and L-7 should have floor. The game map leaves them unfilled.
- The two zone markers at (636, 940) and (1764, 1105) lie on no drawn floor. The brief lists no exits.
''')
