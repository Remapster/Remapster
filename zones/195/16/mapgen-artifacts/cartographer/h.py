import json
r=['decorator','reviewer']
def e(i,t,b,w=r,**k): return dict(id=i,**{'for':w},text=t,applies_to={'box':b},**k)
arrows=[([790,1158,826,1194],(811,1172),'north-east'),([1286,838,1320,874],(1301,852),'north-west'),([1430,902,1464,936],(1452,917),'north-east'),([1222,1240,1258,1273],(1236,1259),'south-west'),([1415,1480,1448,1514],(1429,1492),'north-west')]
h=[e(f'one-way-drop-{i+1}',f'Ledge across the whole mouth of the tunnel: the tunnel lies 3 to 4 yalms over the cave (measured on the heights). People can drop into the cave, not climb back. The game map does not show it. A red arrow belongs here, crossing the edge at {p}, pointing {d}.',b,meant=True) for i,(b,p,d) in enumerate(arrows)]
for n,p,b in (('northwest','northwest part, exit z5f2',[380,470,676,870]),('west','west part, exit z5f0',[140,988,364,1194]),('southwest','southwest part, exit z5fa',[726,1046,932,1268])):
    h.append(e('own-part-'+n,f'The {p}, is a part of its own: no way on this map joins it to the rest, on the game map neither. No wall is missing an opening.',b,meant=True))
h+=[e('exit-z5f8-behind-drops','Exit z5f8 is joined to the rest only by drops that work one way (ledge-4 and ledge-5), so reach calls it shut. That is so in the heights.',[1300,1040,1324,1130],meant=True),
e('exit-z5f4-behind-drop','Exit z5f4 is joined to the rest only by a drop that works one way (ledge-2), so reach calls it shut. That is so in the heights.',[940,918,964,938],meant=True),
e('cave-shelves','Short curved lines inside seven round caves are the edge of a rock shelf 2.7 yalms high. The line ends in the open where the shelf slopes down. The other six are at (612,742), (602,804), (155,1062), (1319,1240), (1370,1000), (1639,936). The game map leaves them out.',[1374,1100,1396,1134]),
e('exit-over-cave','The corner of the exit corridor (28 yalms) lies over the bend of the cave (2 to 5 yalms). They do not join. The short faint line in the corridor is the cave wall under it.',[1300,1108,1326,1132]),
e('spiral-one-wall','The curled way and the way to map 195/17 are two dead ends with thin rock between. The rock is only 1 to 6 px wide, so one wall line stands for it.',[1474,1470,1540,1534]),
e('doorways','Chamber doorways are drawn 8 px wide: the wall opening measures 9.5 px and the stone frame in it leaves 6.5 px. The corridors are 12 px.',[1608,1224,1784,1400]),
e('chamber-recess','A block about 2 yalms deep in one wall of the large chambers is left out and the wall ruled straight, as on the game map: at (497,608), (241,1120), (1137,864), (1615,864), (1696,1231), (1696,1393).',[456,584,504,632]),
e('way-past-exits','The way past each exit is a straight piece of 32 px. In the data the corridor turns a corner there; the game map does not show that turn.',[520,470,556,490]),
e('platforms-and-coffins','Not drawn, for the decorator to use or leave: low stepped platforms in the middle of the three chambers at y 1312 (x 1632, 1696, 1760), 1.5 yalms at their corners, and stone coffins in the other chambers.',[1616,1296,1776,1328]),
e('lit-squares','Small framed squares lie on the floor near some cave dead ends, such as (661,805), (167,1001), (919,1255), (1240,800), (1440,854), (1376,1513). I did not find out what they are. No line is drawn for them.',[654,798,672,816])]
json.dump(h,open('out/handoff.json','w'),indent=1)
