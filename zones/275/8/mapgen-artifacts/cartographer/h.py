import json
def b(i,f,t,x,m=False):
    d={"id":i,"for":f,"text":t,"applies_to":{"box":x}}
    if m:d["meant"]=True
    return d
dr=["decorator","reviewer"]
json.dump([
b("corridor-width",["reviewer"],"The corridors are 12 px (7.5 yalm) between their walls, and the door boxes are as wide. The floor in the data runs on 3 px under each wall, and the game map draws the corridors about 20 px wide. The walls stand where the 3D view has them. The same goes for the closed sides of the five round chambers.",[763,746,1126,1286]),
b("ramp-ledges",dr,"Both ramps lie between ledges. The north-west hall falls from 168 to 160 going east; its two ledges start free where the ramp begins to fall, so their open ends are meant. The south hall rises from 170 to 178 going south. Ramps have no steps, so no stairs belong there. The game map draws both halls as plain rectangles.",[835,685,947,787]),
b("south-ramp",dr,"The slanted walls of the south ramp end at two solid pillars, drawn as closed diamonds with no floor inside. The game map has neither. Short walls at y 1184 close the raised floor behind the ramp.",[1101,1157,1267,1244]),
b("middle-hall-bulges",["reviewer"],"The four small V shapes are the hall's walls bulging inward, about 6 yalm deep, seen in the 3D view. The game map leaves them out.",[1037,877,1139,979]),
b("roots",dr,"Big yellow roots stand here from floor to ceiling, in broken floor. The gap is filled by the roots, so it is drawn as plain floor and not as a pit. A landmark would explain the spot; the game map draws none.",[852,1016,876,1040]),
b("low-benches",["reviewer"],"Low sloped benches 1 to 1.6 yalm high along the hall walls, the two low plinths by the south niche and the strips of floor behind the hall walls have no line. The game map has none either.",[744,672,1276,1336]),
b("south-niche",dr,"The niche in the south wall holds a pointed shrine. No way leads on.",[1168,1310,1200,1330]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report: map 275/8, Outer Ra'Kaznar [U1], round r0

First drawing. There were no remarks and no findings.

## Drawn
- Three halls, five round chambers of one shape, the corridors between them, and seven passages to maps 4, 5, 6, 7 and 9, all open.
- All walls are built and straight. There are no rooms: people walk through every door.
- Ledges beside the ramps in the north-west and south halls, and two solid pillars in the south hall.
- Tone: mapgen's own heights. Its smallest scale cannot shade both the chambers at 150 yalm and the south hall at 180 without patches inside a hall, so only the low chambers are darker.

## Moved or left out on purpose
- Corridors are 12 px wide, as between their walls in 3D. The game map draws about 20 px, and the traced floor 18 px.
- The halls have their true shape, with slanted corners, narrower middles and wall bulges, where the game map has rectangles.
- Left out: strips of floor behind the hall walls, low benches and plinths along the walls, brackets and door frames.
- The narrow clefts beside the north-west ramp are simplified to a small corner on each side.

## Unsure
- Whether the benches along the walls (up to 1.6 yalm) can be walked on. They have no line.
- Whether the roots in the north-west chamber need a landmark. The floor there is plain.
- Whether people can reach the passages at the doors that look shut in 3D; they are drawn open, as the brief lists them.
""")
