import json,re
src=open('scratch/w.py').read().split('# water drawn as a pit')[0]
exec(src)
why={
"F001":"The pit mark and its brown fill are gone from the south court.",
"F002":"The pool is green with an edge line, like the pools of 66/5. Its edge is thinner and straighter than theirs, which is a new low finding.",
"F003":"No pit is left; wall-6 is the rock wall behind the pond only.",
"F004":"The pond is green, with a thin edge on the floor's side, as on 66/3.",
"F005":"The arrow is gone and the ramp beside it is open.",
"F006":"The bridges stand at all corners of the halls, with floor, faint gully lines and a solid inner edge, as on 66/4.",
"F007":"The bridges stand at all corners of the halls, with floor, faint gully lines and the ledge as inner edge, as on 66/4.",
"F008":"The bridges stand at all corners of the halls, with floor and faint gully lines. They have no edge line, which is a new low finding.",
"F009":"The bridges stand at all corners of the halls, with floor and faint gully lines. They have no edge line, which is a new low finding.",
"F010":"The bridges stand at the corners of the halls, with floor and gully lines. They have no edge line, which is a new low finding.",
"F011":"The ten bridges are light laid floor now and read as bridges.",
"F012":"Two short faint lines run under each bridge, as on 66/4.",
"F020":"The deck has eight sides and the hut on it six, as in 3D from above.",
"F021":"The jar is drawn as on 66/2 and 66/7, clear of the wall.",
"F022":"jar-cell has the same line and size as the other jars.",
"F023":"clay-jar is gone.",
"F024":"The trees are drawn with the same conifer as on 66/9.",
"F025":"Both trees are drawn with the same conifer as on 66/9.",
"F026":"Seven trees are drawn, clear of the lines, with the same conifer as on 66/9.",
"F027":"Five trees are drawn, clear of the lines, with the same conifer as on 66/9.",
"F028":"Five trees are drawn, clear of the lines, with the same conifer as on 66/9.",
"F029":"Five of the seven trees are drawn. The other two have no clear spot near their trunks, and the halls read like those of the other maps without them.",
"F030":"Three of the seven trees are drawn. The other four would cover lines or stand 17 px or more from their trunks, so leaving them out is fine.",
"F031":"Seven trees are drawn, clear of the lines, with the same conifer as on 66/9."}
for i in range(13,20): why[f"F0{i}"]="The sides of all ways past the passages are dashed and fade out, and the mouths are open, as on 66/6, 66/7 and 66/9."
C=[dict(id=k,status="accepted" if k in("F029","F030") else "fixed",why=why[k]) for k in sorted(why)]

for m,b,a in((6,[790,850,1198,1130],(947,859)),(8,[820,945,1230,1228],(848,953)),(10,[786,787,1202,1132],(880,794))):
    f(m,"cartographer",b,[],"low","design","The small wooden bridges have no edge line towards the hall",
     "The ledge line stops on both sides of each small bridge at the hall corners, so the light floor lies between open line ends. On 66/1, 66/2, 66/3, 66/4, 66/5, 66/7 and 66/9 a solid line closes the bridge towards the hall, and a bridge has solid edges (F-07). Join the two ledge ends with a line along the bridge's inner edge, as on 66/4 at (944, 861)."
     +(" The gully's sides between the bridge and the hall wall are short solid stubs here, e.g. at (876, 789); on the other maps they are faint or left out. Leave them out (Z-01)." if m==10 else " The faint lines under it stay (Z-01)."),at=a)
f(7,"decorator",[996,1124,1116,1244],["pool-south"],"low","design","The pool's edge is thinner and more angular than on 66/5",
 "pool-south has straight sides with sharp corners and a line about half as wide as the pools of 66/5, which have the same shape. There the edge is a line of its own on decorations with rounded bends (pond-edge-north-pool); here fill and edge are one shape on water, and the floor covers the outer half of the line. Draw the edge as on 66/5 (Z-01).")
f(7,"decorator",[830,914,858,943],["hut-west"],"low","design","The hut shows only a part of its deck, 66/3 shows all of it",
 "The building is the same as on 66/3, turned by a quarter. 66/3 now draws its whole eight-sided deck, 26 px wide, and the six-sided hut on it; hut-west is a narrow piece of the deck, without the hut. In 3D from above the hut's middle is at about (845, 928) and its long side runs from west to east. Draw it as on 66/3, with the deck 26 px wide round that middle, and check its place in 3D (Z-01).")
f(1,"cartographer",[754,957,1227,1158],[f"wall-{i}" for i in range(101,108)],"low","readability","Rings of the tree trunks show through the trees",
 "wall-101 to wall-107 are small rings at the trunks of the big trees. The trees are drawn now, and each ring shows as a dark circle in the middle of a crown. No other map but 66/9 has such rings, and there the tree stands with its foot in the ring. Take the seven rings out and close the floor there; the trees show where the trunks are (Z-01).",at=(771,960))
f(9,"decorator",[903,846,1168,1220],["tree-1","tree-2","tree-6"],"low","design","Three trees lie over ledges, on the other maps all stand clear",
 "The crown of tree-1 covers the end of a ledge beside a ramp, tree-2 the raised corner and its ledge, and tree-6 a ledge and a wooden bridge. On the eight other maps with trees each stands clear of all lines, moved by some px where needed. Move these three likewise, at 90 % of the size if that helps, or leave out one that finds no clear spot within about 25 px (Z-01).",at=(918,872))

json.dump({"format":"remapster-review-delta/1",
"summary":"The findings of the last review are settled: water, small bridges, tunnel sides, trees and jars are now the same kind of thing on all ten maps, and the passages still meet and are open. What is left are blemishes: the small bridges on 66/6, 66/8 and 66/10 have no edge line, the pool and the hut of 66/7 differ a little from their likes, and the trees of 66/1 and 66/9 sit less cleanly than the others.",
"new":N,"changes":C},open("out/review-delta.json","w"),indent=1)
d=json.load(open('findings.json'))
ids={x['id'] for x in d['findings'] if x['status']=='open'}
print(len(N),len(C),ids-set(why),set(why)-ids)
for n in N: print(n['map'],n['cell'],n['severity'],n['role'],n['title'])
