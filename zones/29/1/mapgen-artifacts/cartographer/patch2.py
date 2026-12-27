import json
R='./'
p=R+'scratch/build.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('1494,1256 1508,1262 1519,1273 1526,1286 1545,1294','1494,1256 1503,1255 1512,1259 1525,1265')
r("gsx=P('1558,1312 1561,1326 1560,1342')","gsx=P('1525,1265 1533,1284 1549,1289 1562,1313 1561,1326 1562,1342')")
r("def seg(old","coast=coast[coast.index((1525,1265)):]\ndef seg(old")
r("wall(gs+gsx)","wall(gs)")
r("+[wall(pear,True,True)","+[wall(gsx,u=True),wall(pear,True,True)")
r("se=P('1550,1290 ","se=P('1525,1265 1546,1268 1550,1280 1550,1290 ")
r('1485,1265 1500,1269 1510,1281 1517,1295 1540,1305 1547,1326','1485,1264 1506,1267 1516,1275 1523,1292 1544,1301 1551,1324')
open(p,'w').write(s)
h=json.load(open(R+'out/handoff.json'))
for e in h:
    if e['id']=='southeast-floor-end':
        e['id']='shelves-past-the-ledges'
        e['text']='At about (1525,1265) and (945,1256) the foot of the cliff meets the outer edge of the island, with a ledge of about 4 yalms at the south-east one. The floor closes there. The level shelves beyond have no floor data past about y 1290; only their pale lines are drawn, as on the game map. The walkable data has a narrow strip past each ledge that is left out.'
json.dump(h,open(R+'out/handoff.json','w'),indent=1)
