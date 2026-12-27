import json
A=["decorator","reviewer"]
def h(id,text,box,to=A,meant=False):
    d={"id":id,"for":to,"text":text,"applies_to":{"box":box}}
    if meant: d["meant"]=True
    return d
H=[
h("gorge-northwest-closed","The gorge at C-5/D-5: no path reaches its floor in the data, and its banks are steep all round. It is drawn as floor inside a closed ledge, as the game map draws it, not as a pit. Its rim lines keep full strength, as they are the drops beside walked floor.",[385,518,536,730],meant=True),
h("gorge-west-closed","The gorge at E-8/F-9: the same as the gorge at C-5. No path reaches its floor; closed ledge, plain floor, no pit mark.",[583,1000,730,1208],meant=True),
h("ledges-round-gorges","Known difference from the game map: long ledges on the open ground round the gorges, 4 to 7 yalms high in the height map. The game map leaves them out, but players have to walk round them. The gaps are meant, they are the ways through: (493,771), (669,819), (802,926), (1246,787), (572,1100), (700,1248), (1043,1213), (1437,1333). A small one may be left at (408,708).",[400,530,1550,1425]),
h("basin-g11","The low ledge at G-11 shuts off the ground west of it: in the height map and in 3D it is one rock face about 6 yalms high from rock to rock, so no gap is drawn. The walkable data does run across it. Not sure whether players get up there somewhere.",[818,1331,892,1426],["reviewer"],True),
h("gorge-ramps","Two gorges have a walk down between two ledges: F-7 from (793,752) north, H-6 from (1045,854) west. The south gorge at K-6 is open at its south-west tip (1293,882); the slope there is steep. The gorge at H-10 and the north gorge at K-6 are entered only by tunnels and caves.",[700,680,1525,890]),
h("tunnel-east","The tunnel between the two gorges at K-6 runs under the rock, so the solid rock walls cross its dashed sides. It is one way, not cut.",[1416,650,1526,748],meant=True),
h("cave-h10-under-ledge","The cave way from the gorge at H-10 runs under a ledge of the ground above; the ledge crosses its dashed sides on purpose.",[1033,1214,1078,1260],meant=True),
h("cave-exit-h6","The cave way at (976,874) ends at the pond: the way on past the exit runs under the water, so no floor is drawn past it.",[966,852,1006,892]),
h("ponds-open","The floor has a hole without a line for each of the four waters: the lake at H-7, the pond at (976,880), and the ponds at (1360,1425) and (1487,1328). They need their water and shore. The brief's 'no water' for the last two is wrong: the texture map shows dark water and the game map a green pond at each.",[960,870,1500,1440],["decorator"]),
h("crag-of-holla","The walls show what stops a player: the closed middle with its arm to the east, and the four corner feet. The white body reaches further, about (1291,971) to (1429,1109), and people walk under its edge. The landmark goes on top. The three small telepoint stands, at (1360,976), (1296,1040) and (1360,1104), and the six posts beside the arm have no wall; steps lead off each stand.",[1284,958,1486,1122]),
h("fallen-shard","The long shape is a fallen white piece of the Crag, which the game map does not draw. It needs the look of the Crag to make sense.",[1520,1052,1571,1098]),
h("hollow-rock","A short dead-end hollow inside the rock, drawn as a covered way with one mouth. The same for the cave with the pale stone at (893,1392). Neither is an exit.",[1124,836,1142,866],meant=True),
h("terrain-end-e10","At E-10 the ground runs on to the end of the data at x 577. It is no exit, and the game map closes it, so a wall is drawn there.",[575,1277,612,1302]),
h("high-shelves","Shelves on top of the cliffs, with straight outer edges, count as walkable in the data but lie behind the rock wall. They are left out as hilltops nobody reaches.",[320,440,1632,1510],["reviewer"]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# La Theine Plateau, map 102/0, round r0

First drawing. There were no findings and no remarks.

## What I drew

- The outer rock wall, open at the three exits to West Ronfaure, Jugner Forest and Valkurm Dunes, and six rocks inside the plateau. The lines come from the traced ones, joined and straightened. They fit the texture map, and mostly the game map too.
- The seven gorges, one ledge along the top of each bank. Two have a walk down, one is open at its tip, two are entered by tunnels or caves only, and two are never reached.
- The two tunnels between gorges, the three cave ways to Ordelle's Caves, a dead-end cave and a hollow in the rock, all as covered ways. The game map shows none of them.
- The Crag of Holla: its closed middle, the arm to the east and the four corner feet, and the fallen white piece east of it.

## Different from the game map on purpose

- Long ledges on the open ground round the gorges, 4 to 7 yalms high. Players have to walk round them. The gaps in them are the ways through.
- The gorges are wider than on the game map, as in the height map.

## Moved or left out on purpose

- Short straight traced lines on the open plateau: the ground beside them is level.
- Lower and middle lines of the stepped gorge banks: one line for each bank.
- Shelves on top of the cliffs, which the data counts as walkable.
- The outline runs round rock at the foot of the cliffs where it stood just off the traced line.
- At E-10 a wall closes the ground where the data ends.

## Unsure

- The basin at G-11, west of (860,1370), comes out closed: the ledge is one rock face in 3D, but the walkable data runs across it.
- The two gorges at C-5 and E-8 could be marked as pits by the letter of W-12. I kept them as floor, as the game map draws all gorges alike.
- The slope into the south gorge at K-6, at (1293,882), is steep: about 40 to 45 degrees.
- The ledges make this map busier than the game map. If the editors want it calmer, they are all in the group `ledges`.
- The way past the cave exit at (976,874) is not drawn, as it lies under the pond.

## Checks

`reach` finds all six exits. The islands it lists are explained in the handoff. The loose ends that `lint` lists are the ends of ledges at ramps and gaps, and of the cave ways. `drops` still lists many places: most of those I looked at are the steps within the gorge banks, the shelves on the cliffs and the Crag itself. I did not go through them all.
""")
