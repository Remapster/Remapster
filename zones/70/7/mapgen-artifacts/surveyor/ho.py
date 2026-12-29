import json
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
c,r,d="cartographer","reviewer","decorator"
o=[
h("tunnel",[c,r,d],"The track runs through a rock tunnel here (floor 0, roof about 9 yalm). The track trim cuts the rock away. The game map draws no way here: the track just ends at both mouths. It is a covered way, so the style guide's two dashed sides fit.",[310,215,392,246]),
h("bridge",[c,r],"The track trim removes the bridge so that the track under it shows; the upper trim has it (floor 13.5 to 15). It leads from a door in the north rock to a door in the south rock. The game map draws it.",[171,300,178,340]),
h("grandstand",[c,r],"Two floors, one over the other. The track trim shows the long terrace at 4.5 yalm, with five door niches at its back. The upper trim shows the five boxes (11.5, rising to 14.5) that hang over the back of the terrace. Take the terrace from track and the boxes from upper. The dividing walls between the boxes are cut off, with openings near v 346 to 351. The gold canopies are in no trim; the game map draws five plain panels in this place.",[182,326,258,368]),
h("green-under-buildings",[c],"In the track trim the grass south of the terrace (from v 336) and the grass between v 296.8 and 305.4 north of the track is a ground sheet inside closed buildings. Nobody walks there: do not draw it as floor. The traced lines at v 292 and v 348 are only the ends of that sheet.",[183,292,257,349]),
h("gold-building",[c,r,d],"Closed building the game map fills with gold; its doors are shut. Its roof is in the upper trim, there with the cones and bells of its four round towers cut off. In the track trim its foot shows instead, because its upper wall hangs over a walkable porch (v 305.5 to 308).",[183,293,257,311]),
h("pits",[c,r,d],"Two deep pits, floor about 13 yalm under the track, no water in the data. The game map paints both green. The track hangs over their edge, so a strip of the pit floor (about 134 square map units) shows in no trim; the track has to win there. The preview has no wall line along most of the pits' edge beside the track: a ledge is missing there.",[355,275,424,347]),
h("backdrop",[c,r],"The mountains in the east (sal_back meshes, about 25 to 80 yalm up) are dropped from both trims and marked as not floor: backdrop, not joined to the track's floor, and not on the game map.",[383,254,505,475]),
h("lake-west",[c,r],"Water at -22. The land west and south-west of it ends in straight lines where the data ends; those are no walls. The game map draws neither this western land nor its shore.",[0,128,184,273]),
h("box-corridors",[c,r],"Each of the five boxes has a short corridor south (14.5) that ends in black. The brief lists no exit there. The game map does not draw them.",[188,355,252,368]),
]
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Survey of 70/7, Chocobo Circuit, round r0

The cover passes: track 98.9%, upper 99.96%, all floor 98.2%. There were no remarks and no findings.

## Trims

- **track**: the race track with its tunnel, the ground beside it, the two pits and the terrace at the foot of the grandstand (4.5 yalm). Everything more than 3 yalm over that floor is cut: the tunnel's rock, the bridge, the boxes, canopies and tree tops. The two bends that hang over the pits are kept.
- **upper**: what stands over the track: the five boxes of the grandstand, the bridge, and the roof of the closed building opposite. The canopies are cut.

Two trims are needed because the bridge, and the boxes over the back of the terrace, lie over other floor.

## Marked as not floor

These figures are out of the cover, in square map units:

- 3978: backdrop mountains in the east, also dropped from both trims
- 1510: the ground sheet inside the base of the grandstand
- 967 and 626: roofs, awnings and sills of the closed building, and the ground sheet inside it
- 383: wall tops, door roofs and canopies of the grandstand
- 176: tree tops

## Unsure

- The data counts the ground inside the two buildings and the backdrop mountains as reached floor. I judged by the pictures (shut doors, closed walls, height) that nobody walks there. Without these marks the cover fails.
- About 134 square map units of the larger pit's floor lie under the track and show in no trim.
- Whether players can get into the pits at all is not known. The game map paints them green, the data has bare rock and no water.
- The rock banks along the track count as floor in the data, up to about 22 yalm. I left them in: I did not check where people can climb. Wall lines may therefore run along the back of a bank and not at its foot.
- A cut near the smaller pit opens a narrow strip of its floor at (360, 280) under the rock. It is real data, but may look odd.
- The corridors behind the boxes end in black; the brief names no exit there.
''')
