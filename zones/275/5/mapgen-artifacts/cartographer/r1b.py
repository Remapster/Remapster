import json
s=open('scratch/draw.py').read()
s=s.replace("src=open('drawing.svg').read()","src=open('drawing.svg').read()\nsrc=src[:src.index('</defs>')+7]+'\\n</svg>\\n'",1)
open('scratch/draw.py','w').write(s)
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='inner-wall-line']
h.insert(0,{"id":"corridor-width","for":["decorator","reviewer"],"text":"Corridors are 18 px wide and the round chambers full octagons 54 px across, on the edge of the walkable floor, as on the zone's other maps (F003). They narrow to 12 px only at the doorways to the halls and at the doors at their ends. In 3D the foot of the visible wall stands about 2 px further in.","applies_to":{"box":[911,687,1158,1254]}})
for x in h:
    if x['id']=='open-ways': x['text']+=" All seven have solid sides, data-covered no (F005)."
    if x['id']=='wall-feet': x['text']=x['text'].replace("low feet in the corners of the round chambers","low feet round the walls of the chambers")
json.dump(h,open('out/handoff.json','w'),indent=1)
n='wall-t552fa wall-1 wall-t72aad wall-t721f7 wall-t22a3b wall-t7c8e5 wall-t71e76 wall-t34607 wall-tbacc2 floor-4 floor-6 floor-8 floor-9 floor-10 floor-16 floor-17 floor-18 floor-19'.split()
json.dump([
{"id":"F003","reply":"fixed","text":"The corridor walls stand on the edge of the walkable floor, 18 px apart, and both chambers are full octagons 54 px across with slanted sides that run to the corridors' mouths. Only the doorways to the halls and the doors at the corridors' ends are 12 px wide. I drew no doorway where a corridor meets a chamber: 3D shows a door frame there too, but the walkable floor keeps its full width.","changed":n},
{"id":"F001","reply":"partly","text":"All seven ways past now look alike and stay open, as asked, but solid and not dashed: F005 asks for data-covered=\"no\" on the other five, to match the zone's other maps. Both findings cannot be met to the letter, so floor-20 and floor-5 have \"no\" as well.","changed":["floor-20","floor-5"]},
{"id":"F005","reply":"fixed","text":"data-covered=\"no\" on the five floors named, and on floor-5 and floor-20 so that all seven are the same.","changed":["floor-3","floor-7","floor-14","floor-15","floor-21","floor-5","floor-20"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Outer Ra'Kaznar [U1], 275/5: cartographer, r1

## Findings
- F003, fixed: corridors 18 px wide and full octagons 54 px across, on the edge of the walkable floor. Only the doorways to the halls and the end doors are 12 px.
- F005, fixed: the ways past have solid sides.
- F001, partly: all seven ways past look alike and stay open, but solid. It asked for dashed sides on two, F005 for solid ones on the other five; F005 speaks for the whole zone.

## As before
- The large hall has its true shape: cut corners, a ramp between two terraces, solid blocks at its foot. The game map has a plain rectangle.
- Left out: plinth ends behind the halls, wall ornaments, buttress feet and the low feet round the chambers' walls.
- The heights for the floor tone are not set; mapgen's own are in use.

## Unsure
- The way at (1073,1180): a shut gate in 3D with nothing behind it, but the brief lists a passage to 275/0. Drawn open.
- Where a corridor meets a chamber, 3D shows a door frame about 12 px wide. None is drawn, as F003 asks.
- In 3D the visible foot of the corridor walls stands about 2 px further in than the walkable floor's edge.
""")
