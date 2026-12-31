import json
p='out/trim.json';d=json.load(open(p))
u=d['trims'][1]
u['why']="what lies under the halls trim: the floor beneath the edge of the two balconies, and the bottoms of the two warp shafts. The exclude boxes are the corners of the shafts' square floor data that lie outside the drawn shaft: nothing is drawn there"
for b in ([217,314.4,220,316.4],[217,325.4,220,327.6],[217,308,218,334],[226.4,308,232.6,309.8],[226.4,332,232.6,334],[240.9,308,242,334],
          [291.8,314.4,295,316.4],[291.8,325.4,295,327.6],[279.4,308,285.6,309.8],[279.4,332,285.6,334],[270,308,270.8,334]):
    u['exclude'].append({"source":"main","box":b,"h":[138,157.5]})
d['trims'][0]['ops'][0]['why']="the ceilings 8 to 20 yalms up, and the walls from 2 yalms on, as their mouldings lean in over the floor from 2.6 yalms"
json.dump(d,open(p,'w'),indent=1)
