import json
def h(id,who,text,box): return {"id":id,"for":who,"text":text,"applies_to":{"box":box}}
C,D,R="cartographer","decorator","reviewer"
L=[
h("pinches-open",[C,R],"The game map closes the tunnel at (232,243) and (242,248), map units. The data has walkable floor through both, past boulders, with steps under 1 yalm. The preview's wall line crosses the way at (242,248): leave it open, narrow. Not tried in the game.",[229,240,246,251]),
h("narrow-ways",[C],"Three more narrow places between boulders, at (248,227), (243,264) and (287,248), are open in the data. The preview's lines nearly meet at (243,264). The rocks in them are clutter, not walls across.",[239,224,290,268]),
h("ne-passage",[C,R],"The preview's wall lines meet in a point at (296,204) and close the passage to 143/2. That is a tracing error: the way is about 3.5 map units wide and open to the north at the data's edge, y 208.",[292,203,300,212]),
h("nw-passage",[C],"The passage to 143/2 is open to the east at the data's edge, x 224.",[219,197,225,204]),
h("exit-tunnel",[C,D],"The floor towards North Gustaberg runs on to a cut edge at (192,280). The game map fades out sooner, at about (200,268). Open end, no wall.",[191,262,206,283]),
h("lift",[C,D,R],"The brick tower and wooden frame in the water are the lift to 143/2 and 143/3, cut off 2 yalm over the floor. Traced lines in the water here belong to it, not to a wall.",[275,258,284,268]),
h("water",[C,D],"The black channel in the hall is water, as on the game map. The bed below it is floor nobody reaches; the cover does not ask for it.",[274,237,286,276]),
h("dirt-heap",[C],"The dark patch is a heap of dirt about 2 yalm high, not a pit. The floor goes on under it.",[293,229,300,235]),
h("terrace-lines",[C],"The curved lines inside the two upper caves are steps in the rock floor, not walls. Check each against the drop there. The one in the north-west cave lies in box 208,192 to 224,207.",[288,210,304,225]),
]
json.dump(L,open("out/handoff.json","w"),indent=1)
