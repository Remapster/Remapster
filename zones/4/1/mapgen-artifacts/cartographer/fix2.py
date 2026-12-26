s=open('scratch/build.py').read()
for a,b in [("wall(B,'wall-t91ba3',tun,layer='walls-hidden')","wall(B,'wall-t91ba3',P('912,1338 903,1340 888,1339'),layer='walls-hidden');wall(B,None,P('912,1332 903,1335 891,1335 885,1333'),layer='walls-hidden')"),
 ("822,861 818,872 813,874","822,860 817,869 811,874"),("'817,877 811,889","'820,878 813,889")]:
    assert a in s,a
    s=s.replace(a,b)
open('scratch/build.py','w').write(s)
import json
H=[]
def h(i,to,t,box,meant=0):
    e={"id":i,"for":to,"text":t,"applies_to":{"box":box}}
    if meant:e["meant"]=True
    H.append(e)
DR=["decorator","reviewer"]
h("ferry",DR,"No floor is drawn for the deck south of the pier (data floor behind door _04s, ferry marker at 1069,924). By F-05 a ship at a quay is a landmark, with paper colour inside. It lies at about 1051,908 to 1081,939; the pier is left open toward it. The marker lies on the ship, not on floor.",[1048,904,1084,942])
h("pier-size",DR,"The walkways of the pier are 3 px wide in the data. They are drawn 5 px wide, with the thinner water edge line, so that floor shows between the lines. The square walkway is a ring; water shows through its middle (1037,892 to 1045,900).",[1030,885,1075,908])
h("coast-merged",DR,"At the two lookouts beside the docks, and along the other high floor by the sea, the top of the cliff and the shore are 3 to 8 px apart. One line stands for both. Water goes right up to it.",[1010,866,1140,890])
h("headlands",DR,"The headlands and the island have a coast line and, as on the game map, a line where the hills begin, but no floor: nobody reaches them (F-05). They stay bare paper. This is land, not water.",[900,865,1300,1441])
h("coast-ends",DR,"The coast ends in the open at 1296,930 and 1076,1440, and the hill line at 1270,896: the data ends there. The game map fades the sea out near these ends.",[1040,890,1300,1441])
h("blind-tunnels",DR,"The north-west and south-west tunnels are covered ways (E-08). The data has floor to their ends but no exit there, so the ends are open and have no label. All three tunnels are drawn about 8 px wide; in the data they are 4 to 7 px.",[712,712,770,1312])
h("south-tunnel",DR,"The upper way (floor-L1) runs over a low tunnel. Its dashed sides start at the beach at 912,1335 and end blind in the west at about 885,1335; the data has a small round end up to 876,1328, which is left out because it would lie across the solid walls.",[872,1322,916,1344])
h("beach-rock",DR,"The rock between the beach and the sloping way (hole in the floor at 911 to 918, 1310 to 1333) is drawn as part of the one ledge between them, not as an outline of its own.",[906,1302,928,1338])
h("terrace-ledge",DR,"The angled line on the northern path is the edge of a terrace 2 to 7 yalms high. The game map does not draw it. People walk round both of its ends.",[878,776,920,820])
h("docks-slope",DR,"The gap between the two ledges above the docks, at 1081 to 1097, 846, is the slope down to them. It has to stay open.",[1078,838,1102,858])
h("sea-stacks",["decorator","reviewer"],"Rocks stand in the sea here in the data, up to 15 px wide. The game map shows none, so none is outlined. The decorator may add a few.",[930,1220,1000,1390])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bibiki Bay, map 4/1, round r0

First drawing. There were no remarks and no findings.

## What is drawn
- One floor from the exit to Buburimu Peninsula past the Sunset Docks, along the northern and western paths to the south, with natural walls. Only the pier is laid floor.
- The drop round the docks, open at the slope down to them, and the terrace edge on the northern path.
- The south end on two levels: the upper way on level 1, the low tunnel under it with dashed sides.
- The three tunnels as covered ways. The way past the exit goes on in `context`.
- The coast, the island and the headlands as lines without floor.

## Moved or left out on purpose
- Narrow ways are 1 to 3 px wider than the traced lines, so that their floor shows between the walls. The pier and the tunnels are widened too.
- Cliff top and shore are one line where they are 3 to 8 px apart.
- The straight traced lines at the cut edges of the terrain (t09b03, t32761, t9ee97, tb9ddd, tca72b, tdbd46, tf4f94, tf6cbd) are left out: they are no walls. So is ta8cf9, a short stray in the western path.
- t4f631, a step of 1 to 1.5 yalms and 8 px long at the docks, is left out: people walk round it, and it read as a stray mark.
- No floor for the ferry: it is a landmark.
- The rocks in the southern bay are not outlined; the game map shows none.
- The round blind end of the low tunnel is left out.

## Unsure
- Whether the north-west and south-west tunnels should be drawn to their ends. The game map shows only their first few px, and the data names no exit there.
- Whether the lines between headlands and hills should be as strong as the coast.
- Whether the low tunnel at the south end leads anywhere in the game. The data ends it blind.
- The two ledges above the docks end in the open on both sides of the slope; the exact upper ends are my reading of the heights.
''')
