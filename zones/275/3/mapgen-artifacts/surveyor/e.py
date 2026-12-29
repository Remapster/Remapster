import json
d=json.load(open('out/trim.json'))
d['trims'][0]['ops']+=[
 {"op":"notfloor","names":["me1_enter01","me1_enter02"],"why":"flat tops of the door heads and of the wall brackets, about 8 yalm or more over the floor of the round rooms and halls"},
 {"op":"notfloor","names":["me1_wal_obj08","me1_wl_st03b"],"why":"ledges and tops of the wall blocks in the two sides of the west hall, 6 to 18 yalm over its floor; nobody gets up there"},
 {"op":"notfloor","box":[256.5,179,261,192.5],"h":[215,217],"why":"top of the hall's shell over the west side of the north-east hall, 26 yalm up; collision only, nothing is drawn there"},
 {"op":"notfloor","box":[286.5,218,300.2,222.3],"h":[215,217],"why":"the same shell top over the south side of the north-east hall"}]
json.dump(d,open('out/trim.json','w'),indent=1)
