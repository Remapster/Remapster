import json
p='out/drawing.svg'; s=open(p).read()
a='L914,1010 L908,999 L896,998 Z"/>'
assert s.count(a)==1
s=s.replace(a,a[:-3]+' M940,990 L941,993 L946,994 L953,993 L954,990 L949,987 L943,988 Z"/>')
b='d="M987,1001 L991,991"/>\n'
assert s.count(b)==1
s=s.replace(b,b+'<path id="wall-11" class="rm-s-wall" data-layer="walls" d="M940,990 L943,988 L949,987 L954,990 L953,993 L946,994 L941,993 Z"/>\n')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='left-out':
        e['text']="Left out on purpose: the rock fold inside the big chamber at (1052, 896), a slope of the wall and no drop people meet, and the furnace, its pillars and the hole in the ceiling at (1206, 1056)."
h.append({"id":"cave-column","for":["decorator","reviewer"],"text":"The small closed outline at (947, 990) is a rock column from floor to ceiling, about 14 by 7 px, that people walk round on both sides (F001). Bare paper inside on purpose, no hole and no pit. The game map leaves it out. This replaces what the surveyor's cave-pillar says of its size.","applies_to":{"box":[938,985,956,996]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; r=open(p).read()
def rep(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
rep("# Report, map 200/3, round r0\n","""# Report, map 200/3, round r1

**Finding F001: fixed.** The rock column in the cave way at (947, 990) now has a small closed natural outline, wall-11, with its inside taken out of floor-4. The earlier size of 3 by 2 px was wrong: the height map has no floor there over about 14 by 6 px. The way is open on both sides of it. The game map leaves the column out.

## Round r0
""")
rep("Nothing else in the drawing changed in this run.","Nothing else in the drawing changed in round r0.")
rep("the rock pillar at (946, 991), ","")
open(p,'w').write(r)
json.dump([{"id":"F001","reply":"fixed","text":"Checked in the height map and in 3D: the column is there, about 14 by 6 px. Drawn as one closed natural outline of 7 points in the box, longer from west to east, and taken out of floor-4. The way stays open on both sides; the walls and wall-1 are as they were. The handoff left-out no longer names it, and cave-column says what it is.","changed":["wall-11","floor-4"]}],open('out/replies.json','w'),indent=2)
