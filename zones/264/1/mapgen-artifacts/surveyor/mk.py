import json,sys
hill=len(sys.argv)>1 and sys.argv[1]=='hill'
d=json.load(open('scratch/base.json'))
o=d['trims'][0]['ops']
o.append({"op":"drop","ids":["0:2433","0:705"],"why":"the two giant fallen roots along the hills north and east of the north arena; ground lies under them"})
o.append({"op":"drop","names":["yok_tree00","yok_stb_tre5","yok_tree02","yok_kirikabu01","_yok_sida8"],"why":"tree trunks, root arches over the ways, the hollow stump and the giant flowers; the ground runs on under them"})
o.append({"op":"notfloor","names":["yok_ne_long1","yok_tree00","yok_stb_tre3","yok_stb_tre5","yok_stb_tre6","yok_kirikabu01","yok_ne03","yok_wl_is02","_yok_poi1"],"why":"tops of trunks, roots and plants over the ground, not floor"})
if hill: o.append({"op":"notfloor","box":[200,200,305,325],"h":[3,40],"why":"hilltops round the valley"})
json.dump(d,open('out/trim.json','w'),indent=1)
