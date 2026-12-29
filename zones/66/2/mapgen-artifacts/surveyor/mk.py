import json
t={"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole map: the open cavern in the west, the tunnels and the cells in the east; they lie side by side, so one trim shows them all",
"target":[{"source":"main"}],
"ops":[
{"op":"notfloor","box":[170,220,204.5,276],"h":[3,14],"why":"planted ledges and hilltops of the cavern's rim, some 7 yalms sheer above the walkway (-3.5): nobody can reach them"},
{"op":"notfloor","box":[204.5,238,222,276],"h":[3,14],"why":"the same rim, its south-east part"},
{"op":"notfloor","names":["door_waku1","fu_rz4tua","fu_rz4tub"],"h":[3,8],"why":"tops of the wooden door frames and of the rings where two tunnel pieces meet, up under the ceiling"},
{"op":"notfloor","names":["rogoku_base_h","_tank_base"],"why":"the three jar-shaped cages and the clay stove: objects standing on the floor"},
{"op":"cut","above":4,"why":"cave ceilings, the treetops and the rim over the floor"},
{"op":"cut","h":2,"box":[202,238,210,246.5],"why":"last slivers of the planted ledge in the inner corner; the walkway there lies at -3.5"}]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
