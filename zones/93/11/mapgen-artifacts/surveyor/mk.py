import json,sys
a=float(sys.argv[1])
P=["ti_tua_br2","ti_tua_cr2","ramp02"]
nf=lambda b,w:{"op":"notfloor","box":b,"h":[3.9,6.6],"why":w}
W="tops of the timber props and folds of the tunnel ceiling, 4 to 6 yalms over the tunnel floor; nobody gets there"
ops=[{"op":"cut","above":a,"why":"the rock ceiling of the cavern, the tunnels and the east chamber"},
{"op":"drop","names":P,"why":"the timber props with crossbeams, and their lamps, that stand across the tunnels people walk through"},
{"op":"drop","names":["yagura1"],"why":"the wooden scaffold in the cavern: floor goes on under its platform; the game map does not draw it"},
{"op":"drop","names":["kn_dr_rock_h"],"why":"the rock door at the west passage (to 93/10): the way is an opening, its floor runs on"},
{"op":"keep","names":["raku_00","kn_roc_trp01"],"why":"the rubble heap and a boulder in the cavern: solid, nobody walks under them; the cut would slice off their tops"},
{"op":"notfloor","names":["yagura1"],"why":"platform of the wooden scaffold, no way up"},
nf([230,246,245.4,256.5],W+" (west tunnel)"),
nf([266.7,246,276.4,250],W+" (east tunnel)"),
nf([276.4,243.5,286,253],"tops of the plank fence and folds of the ceiling along the wall of the east chamber, 4 to 5 yalms up; nobody gets there"),
nf([246,266,266,288.2],W+" (south tunnel)")]
json.dump({"format":"remapster-trim/2","trims":[{"name":"cave","why":"the whole mine: the cavern, its pool, the tunnels and the east chamber; one floor, nothing walkable lies over it","target":[{"source":"main","level":0}],"ops":ops}]},open("out/trim.json","w"),indent=1)
