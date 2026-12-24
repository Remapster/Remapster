import json
d=json.load(open('out/trim.json'))
s,l,g=d['trims']
g['ops']+=[{"op":"notfloor","ids":["361:8","361:21","0:1675"],"why":"the ceiling panels of the Cathedral's top room, 6 yalms over its floor: nobody gets on top of them"},
 {"op":"notfloor","box":[365,180,435,236],"h":[12,40],"why":"cornices, capitals, statues and roofs of the Cathedral, over its highest floor (11)"}]
s['ops'].insert(2,{"op":"drop","ids":["0:1663","0:1664","0:1666","0:1667"],"why":"the eaves of the two guild fronts, which overhang the landings and the way to the guild doors"})
json.dump(d,open('out/trim.json','w'),indent=1)
