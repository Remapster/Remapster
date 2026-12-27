import json
C=["cartographer","reviewer"]; A=["cartographer","decorator","reviewer"]
def e(i,f,t,b=None):
    d={"id":i,"for":f,"text":t}
    if b: d["applies_to"]={"box":b}
    return d
L=[
e("one-trim",C,"One trim, ruins, shows all floor. Nothing people walk on lies over other floor. The pieces of levels 1 and 2 in the brief (P4, P6 and so on, 'crosses the floor') are tops of walls, ceilings, window arches and pillars: draw no bridges, no bars and no dashed walls for them."),
e("nothing-removed",["reviewer"],"The trim removes only ceilings, upper walls and the upper ends of pillars. No shape the game map draws is gone."),
e("hall-drops",A,"In each of the three halls the end by the great window lies about 4.5 yalms below the rest: north and south 4 down to -0.5, east 0 down to -4.5. The edge runs straight from the side walls and bows out round the middle. It is a sheer drop with no stairs: a ledge. The game map does not draw it. Only the east hall has lifts in the data (east-lifts).",[223,177,351,367]),
e("east-lifts",A,"Doors _20r and _20s of the brief are two platforms, 4 by 4 yalms, at (330.5, 266.5) and (330.5, 277.5), beside the drop of the east hall. They look like the lifts between its two heights; the data does not say so outright.",[327,263,334,281]),
e("window-ring",C,"The curved strip outside each great window (about 4 to 6 map units wide, up to the grey rim) is no floor. The hall ends at the inner curve, along the window's pillars, as on the game map; the preview also traces the strip's outer edges.",[217,170,358,374]),
e("seabed",C,"The dark banks and purple corals beyond the three great windows are the sea floor seen through the glass. Nobody gets there and the game map leaves them out: draw nothing."),
e("west-stair",C,"The corridor west of the east hall, behind the door _20m (297.5, 272), goes up a stair from 0 to 4 yalms and ends at a closed door at x 281. No floor lies behind it, so it ends with a wall. The game map draws only its first piece, to about x 294; the data has floor to x 281.",[280,268,306,276]),
e("teal-discs",["cartographer","decorator","reviewer"],"The teal discs in five chambers, at (208, 272), (224, 256), (224, 288), (256, 256) and (256, 288), and in the east hall at (337, 272) are the tops of low round platforms, 0.5 to 1 yalm high. The brief has teleporters at the four chambers off the middle axis. They are not water."),
e("stairs",["decorator","reviewer"],"Straight corridors with a stair of 4 yalms: centred at (224, 224), (224, 320), (240, 256), (240, 288), (288, 240), (288, 304) and (288, 272); the higher end is the west one. The two north-south corridors at (176, 272) and (256, 272) are flat."),
]
json.dump(L,open('out/handoff.json','w'),indent=1)
