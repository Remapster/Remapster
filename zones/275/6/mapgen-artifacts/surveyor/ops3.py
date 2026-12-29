import json
p='out/trim.json'; d=json.load(open(p)); o=d['trims'][0]['ops']
o[1]={"op":"drop","names":["me1_enter02"],"why":"wall brackets, all 3 yalms or more over the floor: they hide the edge of the round halls and of the great hall"}
o[2]['why']="door heads, the lamps on them and the wall brackets, 3 to 28 yalms over the floor: ornaments nobody can reach"
W="ledges over the doors, 12 to 19 yalms over the floor: "
for w,b,h in [("two western halls of the north loop",[233,185,248,231],150),("two eastern halls of the north loop",[264,185,280,231],160),
 ("two northern halls of the west loop",[185,248,231,263],160),("two southern halls of the west loop",[185,281,232,295],170),
 ("hall north of the great hall",[281,233,295,247],170),("hall west of the great hall",[233,296,248,311],180),
 ("north-west door of the great hall",[270,270,277.6,277.6],180),("west door of the great hall",[265,301,270,307],190),
 ("north door of the great hall",[301,265,307,270],190),("east door of the great hall",[307,301,312,307],190),
 ("last hall in the south-east",[313,312,327,327],200)]:
    o.append({"op":"notfloor","box":b,"h":[h+12,h+19],"why":W+w})
json.dump(d,open(p,'w'),indent=1)
