import json
def r(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C,D,R="cartographer","decorator","reviewer"
h=[
r("one-storey",[C,R],"All floor is one storey. The upper-level pieces the brief lists (P2, P7, P8 and the rest, 3 to 16 yalms up) are mouldings, wall tops, arches and pole tops, not bridges: no floor-L1 and no walls-hidden for them.",[200,207,281,295]),
r("low-terrace",[C,D,R],"The south end is a terrace at -4.5, 4.5 yalms under the hall (0). The hall ends at a parapet with a rounded balcony, a drop of 4.5 yalms and a ledge line. No stairs or ramp lead down in the data's shapes; the data counts the terrace as reached. The game map draws no line at the drop.",[242,278,271,294]),
r("outer-ring",[C,R],"South of the pillars of the arcade the picture goes on with a strip of floor, a rim and rock. The data has no walkable floor there and the game map ends at the arcade: end the map at the arc of the arcade, about v 294 at its middle. The two outer arcs and the end walls in the wall lines are scenery.",[233,285,279,301]),
r("north-stairs",[C,D,R],"Behind the door at (256, 240) a stairway climbs north from 0 to a landing at 4, before a closed door at (256, 224). The game map stops at the first door, but the data has walkable floor here, so the trim shows it.",[253,224,259,240]),
r("closed-doors",[C,R],"The doors at (280, 264) and (256, 224) have closed leaves and no floor of this map behind them. The brief lists no exit and no door for either.",[253,224,281,267]),
r("false-openings",[C,R],"Small stubs stick out behind the walls of the square chambers at (224, 208), (232, 216), (200, 232), (216, 232) and (232, 248), and on the corridors and the hall. Seen from inside, the walls of all three chambers are whole there. Draw no opening at them. The real ways between chambers and corridors are the narrow doorways at (216, 216), (208, 224), (224, 224), (208, 240), (216, 248), (224, 240), (224, 256) and (232, 264).",[200,207,233,267]),
r("wall-walks",[C],"The strips along the walls of the corridors and the hall are raised about 0.5 yalm, a low step and not a wall. The walls stand at their outer side.",[205,213,281,280]),
r("basins",[D,R],"Three square bases with a round, water-coloured top: two in the hall at (245.5, 274.5) and (266.5, 274.5), one on the balcony at (256, 281). Four thin poles stand round each; the trim cuts their upper ends or leaves them, no floor is lost.",[242,271,270,284]),
r("removed-shapes",[R],"The trim removes ceilings, vaults, arches, upper walls and the upper shafts of the pillars. The game map draws none of them.",[200,207,281,295]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
