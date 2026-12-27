import json
C=["cartographer","reviewer"]
def h(i,t,b=None,f=C):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":b}
    return d
o=[
h("two-trims","Take the whole map from the trim canal. The trim lower-corridor is the same map without the ramp down from the middle hall; use it only for the lower corridor (floor about -13) and the round room (-13.9) under that ramp. In lower-corridor the ramp is missing between the middle hall and (264, 272): that gap is ours, the ramp is real floor.",[246,244,270,272]),
h("lower-corridor-artefact-lines","The preview of lower-corridor has a few lines of its own along the middle hall and across the cut end of the ramp at about (264, 271). They come from the removed ramp and are no walls.",[230,260,268,282],["cartographer"]),
h("deep-tunnels","The deep tunnels (bed about -21.5, narrow ledges at -19.8 along both sides) and their round basins are not on the game map, but they are in the data and mostly reached. Each has its floor in the trim canal."),
h("unreached-west","The data finds no path to the deep tunnels and basins west of the south-west hall (first box: applies_to), to the one east of it (221, 306 to 238, 318), or to the channel through that hall between them. The game map does not draw the tunnels. In 3D the channel looks open at the west mouth, so players may be able to get there by a drop: treat it as floor nobody reaches (F-03) unless an editor says otherwise.",[114,260,194,318]),
h("bridges-over-channel","At the mouths of the deep tunnels a bridge at -16 crosses the channel: (225, 216), (255, 328), (280, 302), (200, 257), (303, 248), and in the east hall (314, 260) and (314, 284). The channel runs on under each, hidden for a few map units. That is the floor still hidden in the cover."),
h("tubes-removed","Two dark slanting tubes join the middle hall to the round halls north-west and south-east of it, above the floor. They are cut away: the game map does not draw them and the data has no reached floor in them. The openings left in the walls of the halls are where they joined, not doors.",[226,256,256,288]),
h("furnished-room","The small room with a bed and bookshelves has three doors: west, south and east. Its furniture stays in the picture and is no wall.",[247,244,252,252]),
h("warp-pads","The square at the middle of the round rooms at (264, 232) and (264, 264) is a warp pad (mesh warp01). It rises to about 2.5 yalms over the floor at its middle, and the data counts its top as floor. It is a fixture in the room, not a wall; the traced lines around it are its edges.",[260,228,268,268]),
]
json.dump(o,open("out/handoff.json","w"),indent=1)
