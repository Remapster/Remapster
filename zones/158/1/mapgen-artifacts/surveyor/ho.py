import json
C=["cartographer","reviewer"]
def r(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
h=[
r("ramps-west",C,"A spiral ramp. The corridor meets its foot at 143.5 (trim tenth-floor); it climbs one turn to about 156 to 160 and leads to map 158/2 (trim ramps). Its last part lies over its own foot in the south-west. The dashed ring in the tenth-floor picture is the foot of the outer wall, not a line of its own. The game map leaves this ramp out.",[193,288,223,319]),
r("ramps-east",C,"A spiral ramp like the west one, up to about 158 to 162 and map 158/2. Its last part, in the north-east, lies over the mouth of the corridor and the foot of the ramp: see tenth-floor for what is under it, ramps for what is on top. The game map leaves this ramp out.",[289,287,323,319]),
r("lift",C,"The round plate in the great hall, flush with the floor at 143.5, is a lift platform. The data has it as doors _4e2 and _4e3 lying in the floor. The hall floor runs on round it.",[250,250,262,262]),
r("shaft-ledge",C,"Under the hall floor lies a ledge at 112 to 127 round the lift shaft (trim lift-shaft). The brief's passages to 158/4 are here. It ends in a straight edge at x 256 because the data is cut there: no wall. The game map does not show it.",[241,247,266,271]),
r("shaft-bottom",C,"The data has floor at 78.9 to 81 at the foot of the shaft, 78 square map units, but no geometry is drawn there, not even in the whole zone: probably the lift platform at its lowest stop. No trim can show it, so it is left out of the lift-shaft target and the cover lists it as floor no picture shows.",[250.5,250.5,261.5,261.5]),
r("alcove",["cartographer","decorator","reviewer"],"The dark alcove south-east of the hall, 3 yalms lower (140.2). The game map draws it in grey-green, unlike the floor, and the data flags it as water; the brief says plain ground. Players do not reach it by the data. It is in the tenth-floor picture; whether it is water needs a look.",[278,276,297,298]),
r("hall-pocket",C,"A pocket in the hall's north-west wall. Under it the picture shows rock of the shaft some 20 yalms below, so the traced line winds round it. The game map runs the hall's wall past it on the outside.",[243,246,255,256]),
r("bend-gap-1",C,"No wall line on the outer side where the corridor meets the hall, at any cut height or tracing setting tried. The wall is there: follow the edge of the floor. The same holds for bend-gap-2 to bend-gap-7.",[294,189,301,197]),
r("bend-gap-2",C,"As bend-gap-1.",[262,220,270,229]),
r("bend-gap-3",C,"As bend-gap-1.",[212,219,220,228]),
r("bend-gap-4",C,"As bend-gap-1.",[188,211,197,219]),
r("bend-gap-5",C,"As bend-gap-1.",[315,211,324,219]),
r("bend-gap-6",C,"As bend-gap-1.",[188,293,197,301]),
r("bend-gap-7",C,"As bend-gap-1.",[315,293,324,301]),
r("wall-shelves",C,"The ramps trim also counts narrow shelves on the corridor walls, 5 to 7 yalms above the corridor floor. They are ledges of the rock, not ways. They lie along all corridors; this box is one example.",[187,218,198,239]),
r("warp",["cartographer","decorator","reviewer"],"The round platform at 145.9 with a step to the south-east, 2 yalms over the hall floor. The game map draws it as a ring with a small square; it stays in the picture.",[195,195,210,210]),
{"id":"nothing-removed","for":["reviewer"],"text":"The tenth-floor trim removes no shape that the game map draws. It takes away ceilings, bulging upper walls and the upper turns of the two ramps, which the game map leaves out."},
]
json.dump(h,open("out/handoff.json","w"),indent=1)
