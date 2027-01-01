import json
R=["decorator","reviewer"]
H=[
("arena",R,"The reached floor: the grass disc (-2 yalms), the stone steps at its east rim and the lower cave (about 0) with its closed chamber. The data has no exit, so the rim has no opening. It is meant that nothing leads out.",[983,890,1613,1182],True),
("gap",R+["editor"],"The black gap round the disc is a pit (W-12, data-pit): the bottom is a black plane at -32 yalms, and the 3D view from the rim shows black. No unseen wall is recorded along the rim, and nobody has tried it in the game. The closed shapes in it are free rock pillars, bare paper inside (F-05). The disc meets the south cliff from x 1077 to 1110, so the pit is in two parts.",[877,795,1382,1290],False),
("west-terrace",R+["editor"],"The west terrace (4 to 14 yalms) is drawn pale as a part nobody reaches (F-03), with its ledges and two side clefts. No way between it and the disc was found. If players do arrive there, its lines should have full strength.",[509,823,963,1206],True),
("north-cave",R,"The cave high in the north cliff (12 yalms) is pale: nobody was found to reach it. Its mouth is a drop to the gap, and it is closed at y 576 because the terrain ends there with no exit or passage.",[1084,576,1170,828],True),
("upper-cave",["reviewer","editor","decorator"],"Left out on purpose: the upper cave (P19, floor 16 yalms) lies right over the lower cave, with nearly the same outline, and nobody was found to reach it. Drawn as a bar it would hide the reached cave and dash its walls. This differs from the brief, which asks for a bar on floor-L1.",[1288,979,1501,1091],False),
("steps",["decorator"],"Stone steps lead from the disc up into the lower cave, climbing east from about -2 to 0 yalms. The floor is left plain there.",[1277,1000,1322,1042],False),
("outer-rock",R,"No floor is drawn for the bare rock strips in the far west, the small shelves on the cliffs and the cliff tops: steep or unreached rock. The straight stepped outline of the black plane is no wall. The boulder at the terrace's southwest is drawn; the high one northwest of it, wedged in the outer cliffs, is not.",[416,576,672,1472],False)]
out=[]
for i,f,t,b,m in H:
    e={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if m:e["meant"]=True
    out.append(e)
json.dump(out,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Monarch Linn (31/101), cartographer, round r0

There were no remarks and no findings. The map has no game map, so shapes come from the texture and height maps and the 3D views.

## Drawn
- At full strength: the grass disc, the steps at its east rim, the lower cave with its closed chamber and one rock column.
- The black gap round the disc as a pit (W-12), with the free rock pillars standing in it as bare paper (F-05).
- Pale, as parts nobody reaches (F-03): the west terrace with its ledges and two clefts, and the north cave.

## Left out on purpose
- The upper cave. It lies right over the lower one and would hide it. The brief asks for it as a bar.
- The outer rock strips in the west, small shelves on the cliffs, the outline of the black plane, and narrow clefts at the foot of the cliffs.

## Moved or simplified
- Some pillars and cliff feet are shifted by a few px so that lines do not touch. The two small pillars at H-7 share one outline.
- The lines are drawn anew from the traced ones, with ids of their own, because the pit needs closed outlines.
- Tone: main floor -2 yalms, highest 28, so that the disc is the plain colour.

## Unsure
- Whether players ever stand on the west terrace. The data gives no way.
- Whether something in the game keeps people from falling into the gap.
- Whether the editors want the upper cave shown.
''')
