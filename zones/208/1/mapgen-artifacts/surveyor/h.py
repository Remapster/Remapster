import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
c,r,d="cartographer","reviewer","decorator"
h=[
e("great-hall-pillars",[c,r],"Two square brick pillars, about 9 by 9 map units, stand from floor to ceiling in the great hall. The trim cuts them off, so the picture shows floor inside their outlines and walkable.geojson has floor there too. They are solid: draw both as closed walls. The game map does not draw them.",[299,169.5,309,208.5]),
e("great-hall-broken-floor",[c,r],"The south end of the great hall has caved in: from the slabs at about 8 yalm the ground falls to about 1 yalm, where the two tunnels enter. The lines traced inside the hall here are the edges of the broken slabs, not walls of the hall.",[284,212,326,230]),
e("square-hall-broken-floor",[c,r],"As in the great hall, the south end of the square hall has caved in, from slabs at about 0 yalm down to about -7 yalm in the south-east corner. The lines inside are edges of broken slabs.",[156,306,197,326]),
e("ways-the-game-map-leaves-out",[c,r],"Walkable floor in the data that the game map does not draw: the winding tunnel west of the square hall, with the exit to Cloister of Tremors and a home point, the short way south out of the square hall to map 208/2, and the tunnel south of the south hall. It is real floor and shows in the trim.",[80,216,293,457]),
e("tremors-tunnel-end",[c,r],"The zone line to Cloister of Tremors lies in the tunnel at about (94, 251). The floor runs on north past it and ends at x 80 in a straight edge, where the data stops. That edge is no wall.",[80,216,102,256]),
e("desert-corridor-ends",[c,r],"At both exits to Eastern Altepa Desert the corridor runs on past the zone line, which lies at (125, 160) and (384, 143), turns a corner and ends in a straight edge at the end of the data: at y 144 in the west, at x 400 in the east. These edges are open, no walls.",[91,111,400,165]),
e("south-shaft",[c,d,r],"The tunnel south of the south hall ends under a round shaft that goes up into the dark, with a ledge about 15 yalm over the floor. The trim removes the shaft and the ledge. The floor below is a plain dead end; it is no pit in the floor. Whether people drop in through the shaft, the data here does not say.",[279,440,292,458]),
e("boulders",[c,d,r],"The dark grey shapes on the cave floor are boulders and roots, some with a glowing red hole. The cut at 3 yalm takes the tops off the tall ones, so some look like rings with floor inside: they are solid. The one at (285, 295) reaches up to the cave ceiling, 12 yalm over the floor.",[225,280,295,325]),
e("cornices-and-beams",[c,r],"Nearly all of level 1 is no floor: cornices along the stone walls about 6 yalm up (also where they run across a corridor, as P215, P214, P240 in the brief), the beams under the ceiling of the south-east chamber (P5) and the poles in the two west chambers (P38 to P42). The other pieces are tops of boulders. The trim removes the cornices, beams and poles. None is a bridge: floor-L1 needs no bar and walls-hidden no line for them. The game map draws none of them.",[90,87,401,430])]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 208/1 Quicksand Caves, r0

## Trims

One trim, `caves`. The map has one storey of real floor (level 0, one connected piece). A single cut at 3 yalm over the floor takes off the cave ceilings and the stone roofs.

Cover: passed. 99.3% of the trim's target and 98.15% of all floor show. The gate is 98%, so the second figure is close. What is missing is mostly small floor under and on boulders, and thin strips along walls.

Twelve `notfloor` boxes take out things that count as floor in the data but are none:

- cornices along the stone walls, about 6 yalm up (7 boxes)
- beams under the ceiling of the south-east chamber, and poles hung in the two west chambers (2)
- the ledge inside the shaft in the south, about 15 yalm up (1)
- the inside of the two brick pillars of the great hall (2)

Each kind was looked at in 3D, though not every length of cornice. "Floor no picture shows" lists 7 places, all of them in these boxes.

The target is level 0 alone. With level 1 in it the cover of all floor was higher (98.96%), but strips of cornice hid real floor at the corridor corners.

The wall lines use the default tracing. In the preview the outline is complete to the eye, and open at the data's edges.

## Remarks and findings

None in this round.

## Unsure

- The shaft over the south tunnel: whether people drop in there. Its ledge counts as reached in the data.
- The brief says that P215, P214, P240, P5 and others cross the floor and are to be drawn as bars. They are cornices and beams, and I advise against drawing them (`cornices-and-beams`).
- Boulder tops stay in the count as floor, since some are low. They are untargeted.
""")
