import json
t=json.load(open("out/trim.json"))
t["trims"][1]["why"]="floor under other floor: the temple corridors under the three terraces, the two caves under the clearings, the tunnel under the swamp ground at H-8, and the ground under the fallen trunk at G-7"
t["trims"][1]["ops"][0]["why"]="the terraces and the ground over these corridors, caves and the tunnel"
json.dump(t,open("out/trim.json","w"),indent=1)
def h(i,f,s,b=None):
    d={"id":i,"for":f,"text":s}
    if b: d["applies_to"]={"box":b}
    return d
C,R,D="cartographer","reviewer","decorator"
H=[
h("two-trims",[C,R],"'jungle' is the map: all ways and clearings, with the temples' upper terraces (18 yalms). 'below' only adds the floor that lies under other floor. Use it only in the seven places its target boxes name; the rest of its picture is context, cut off along straight or slanting edges that are no walls (such as the slanting edge at 296-308, 272-298 and 319-326, 326-350)."),
h("temple-south",[C],"The terrace at 18 yalms lies over a corridor at 4 to 5 yalms with three small chambers. The terrace is in 'jungle', the corridor in 'below'.",[253,330,267,337]),
h("temple-east",[C],"The terrace at 18 yalms lies over a corridor at 4 to 5 yalms with small chambers on its east side. The terrace is in 'jungle', the corridor in 'below'.",[306,276,313,292]),
h("temple-south-east",[C],"Three floors: the pond bed at -4, the bridge and stairs over it at 1 to 6 with the corridors and the round hall at 4, and the terraces at 16 to 19.5. 'jungle' shows the uppermost, 'below' the middle one. About 5 square map units of the pond bed under the bridge show in neither.",[312.6,346.8,330.2,366]),
h("cave-east-clearing",[C],"A cave at -8 to -14 runs under the clearing (ground at 0) and comes up at (300, 268). In 'jungle' only its mouth shows, as a dark gap in the ground; the cave is in 'below'. The game map does not show it.",[282,266,302,281]),
h("cave-south-east-clearing",[C],"A cave at -9 to -14 runs under the clearing (ground at 0) and comes up at (332, 340). In 'jungle' only its mouth shows; the cave is in 'below'. The game map does not show it.",[327,338,350,353]),
h("tunnel-under-swamp",[C],"A tunnel at -5 to -10 passes under the swamp ground (2 to 8.5). The tunnel is in 'below', the ground in 'jungle'.",[239.9,265.8,250.4,269.4]),
h("fallen-trunk",[C],"A fallen trunk one can walk over crosses the swamp floor, which is at -10. The trunk is in 'jungle', the floor under it in 'below'.",[228,235.6,231.4,242.3]),
h("double-bank-lines",[C],"In the clearings the wall lines come double: the outer one is the edge of the ground, the inner one the foot of the bank, which rises about 1 to 4 yalms and counts as walkable in places. waist_yalm 2 and cliff_drop_yalm 3 did not change this, so the defaults stay."),
h("swamp-edges",[C],"In the swamps of the west and at H-8 the cut leaves ground tiles past the walls, with straight tile edges. They are not the shore of the floor: take the edge from the wall lines and walkable.geojson. The thin straight strokes on empty paper, such as at (144-166, 256), are ends of the leaf roof, no walls."),
h("loose-ground",[C,R],"Ten squares of ground lie apart from the map, as at (192-200, 347-352), (272-280, 312-320), (288-296, 363-368), (316-320, 296-304) and (336-344, 363-368): ends of ground tiles behind the banks. No path reaches them, the game map does not draw them, and they are not a part of the place. I suggest leaving them out; the trim does not mark them, so the pictures show them."),
h("dead-ends",[C,D],"Tunnels that end in a dark hole: (190, 251), (157, 285), (244, 291), (277, 363), (339, 325), (349, 346), (364, 317), (284, 269). The data has no exit there. They may be shafts one drops down or comes out of; I could not tell which."),
h("springs",[C,D],"The black shapes at (299, 236) and (364, 332) are the water of Bloodlet Spring and Teardrop Spring."),
h("removed-shapes",[R],"The game map draws woods around all clearings. The trims remove the trees and the leaf roof, since they hide the floor. They are to be drawn as woods (canopy). Mount Yuhtunga is kept in 'jungle': it hides no floor."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report: 124/0, Yhoator Jungle, r0

No feedback and no findings this round.

## Trims

- **jungle**: everything open to the sky, with the upper terraces of the temples. One cut, 3 yalms over the floor, takes away the leaf roof, the trees and the tunnel ceilings. Mount Yuhtunga is kept, because the game map draws it and it hides nothing.
- **below**: floor under other floor. The temple corridors under the three terraces, two caves under the clearings at I-8 and J-11, a tunnel under the swamp ground at H-8, and the ground under a fallen trunk at G-7.

## Cover

Passed: jungle COVJ, below COVB, all reached floor COVA. "Floor no picture shows" lists nothing of 20 square map units or more.

## Tried and left

`waist_yalm` 2 and `cliff_drop_yalm` 3 hardly changed the wall lines, so tracing stays at the defaults.

## Unsure

- Eight tunnels end in a dark hole. The data has no exit there; they may be shafts.
- Ten loose squares of ground lie behind the banks. I suggest not drawing them; they are not marked in the trim.
- The clearings have double bank lines. How much of the inner one to draw is for the cartographer.
""")
