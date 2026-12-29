import re,json
s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("(1181,1006),(1180,1001),(1171,1002)]","(1181,1006),(1190,1000),(1180,1001),(1171,1002)]")
r("(1195,1190),(1194,1176)]\n","(1195,1190),(1206,1184),(1194,1176)]\n")
r("(1170,1240),(1174,1240)]","(1170,1240),(1170,1245),(1177,1252),(1174,1240)]")
r("(1117,1166),(1111,1174)]","(1117,1166),(1112,1157),(1103,1159),(1108,1167),(1111,1174)]")
s=re.sub(r",\n w\('wall-8'.*?\]\)\]\),\n'ledges'","]),\n'ledges'",s,flags=re.S)
s=re.sub(r"'rocks':.*?\n","",s); s=re.sub(r"R=\[\[.*?\]\]\n","",s,flags=re.S)
r(' {" ".join(d(r,1) for r in R)}','')
r("s=open('drawing.svg').read()","s=open('out/drawing.svg').read(); s=s[:s.index('<g ')]+'</svg>'")
open('scratch/draw.py','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('crack-lines','standing-rocks')]
h[0]['text']="The four closed shapes with data-pit are deep crevices in the cave wall, 16 to 24 yalm below the chamber floor. The game map leaves them out as rock and draws only cracks there; they are drawn because the chamber floor really ends there. They are no passages. Each runs a little way into the crevice and ends in a point; the crevices go on further in the rock, which is left out. No crack lines are drawn (F001)."
h.append({"id":"rocks-left-out","for":["decorator","reviewer"],"text":"Standing rocks at (1157,1032), (1150,1014) and (990,926) are left out on purpose, as on the other maps of the zone (F002). The floor runs on under them.","applies_to":{"box":[984,920,1165,1039]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The eight loose lines are gone. Each of the four pits is still one closed outline and now runs a little further into its crevice, ending in a point inside the real opening.","changed":["wall-%d"%i for i in range(4,16)]},
{"id":"F002","reply":"fixed","text":"The three rock outlines are gone and the floor is plain there.","changed":["wall-t4c9ab","wall-16","wall-17","floor-1"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Ghoyu's Reverie (129/4), round r1

## Findings
- F001, fixed: the loose crack lines behind the four pits are gone. Each pit is one closed outline that runs a little further into its crevice and ends in a point.
- F002, fixed: the outlines of the three standing rocks are gone, and the floor is plain there.

There are no remarks. Nothing else was changed.

## What is drawn
- One natural cave: floor `rm-f-floor_field`, walls `rm-s-wall`. The traced lines are classed as built, but nothing here is built.
- Six open passages with a short way past each.
- Four pits where deep crevices cut into the two eastern chambers.
- Ledges at the shelves beside the east and the north-west pit.

## Left out on purpose
- The far parts of the crevices, the traced lines in them and the crack lines of the game map.
- The standing rocks, piece P15 (the top of a low rock) and the rock shelves the surveyor removed.
- The low sills in the doorways and small rocks along the walls, which `drops` still lists.

## Unsure
- Pit or hole: the data counts the crevice bottoms near the chambers as floor, but it leads nowhere and nothing shows that a player can fall in. They are marked as pits.
- How far the pits should run on: maps 9 and 17 are not in this folder, so their length could not be compared.
""")
