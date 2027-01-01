import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The teleport from Cirdas Caverns has no name, as the remark teleport-name asks, and nothing of the map was lost. The maze, its arenas, dead ends and three tunnels match the height map in all 38 cells; both exits are reachable and both labels are clear. One low point goes to the editors: nothing shows how people get into the closed arena of Yumcax."
d['remarks']={"decorator:teleport-name":"followed: no name stands at (1065,1469) in H-11, nor at the data's own marker at (1152,1388) in I-11",
"decorator:ticket-2026-12-31":"followed: checked first and left as it is, since teleport-name settles that people only arrive there; the handoff teleport-arrival-only says so"}
d['new']=[{"role":"data","cell":"E-9/d3","box":[664,1140,704,1200],"ids":["wall-52","wall-53"],"severity":"low","category":"missing",
"title":"No jump shows the way into the closed arena of Yumcax",
"text":"The way into the arena is closed at wall-52 and wall-53, as the remark arena-closed asks, and those walls are right. The same remark says that players enter with a key item. E-13 (2026-12-31) has a red dashed line for the way into a battlefield and out again, and E-14 a key at its end for a key item; the map has neither, so a player sees a closed path and an arena with no way in. Right would be an entry for it in the zone's jumps.json, from the place where people use the key item to the place in the arena where they arrive, with the key. Neither place is in the data I have, so an editor has to say them, or say that this arena needs no jump."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
