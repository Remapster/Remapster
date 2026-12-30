import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"south-pier","for":["decorator","reviewer"],"text":"The closed shape east of the south ramp is a stone pier that carries the arches (F006), as on the game map. It is no floor and no hole. A second pier of about the same width stands south of the arch, at about y 1178 to 1203, against the hall's south wall. The game map leaves that one out, like those of the north hall, so it is not drawn.","applies_to":{"box":[1316,1128,1330,1204]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F006","reply":"fixed","text":"The pier is one closed outline now, about (1317,1130) to (1328,1155), joined to wall-12: straight built lines on its south and east sides (wall-25), a natural line at its north end (wall-26). Its floor is taken out of floor-12, and wall-12 and floor-14 got shared points there. I took its corners from 3D views: it ends at x 1328, where the game map draws it to about 1334. The way to the boulders stays open. A second pier stands south of the arch, about y 1178 to 1203; the game map leaves it out, so I did not draw it. Say so if you want it.","changed":["wall-25","wall-26","wall-12","floor-12","floor-14"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
a="- The small pillar beside each ramp, about 9 square yalms.\n"; assert a in s
s=s.replace(a,"- The stone piers beside each ramp. The one the game map draws was added later, see F006 below.\n")
s=s.rstrip()+"""

## Round r1
- F006, fixed: the stone pier beside the south ramp is a closed outline, with no floor inside. Its south and east sides are built and straight, its north end is natural. I took its corners from 3D views, so it is about 6 px narrower than on the game map.
- Nothing else changed.
- Unsure: a second pier stands south of the arch in the same hall, at about y 1178 to 1203. The game map leaves it out, so I did too.
"""
open(p,'w').write(s)
