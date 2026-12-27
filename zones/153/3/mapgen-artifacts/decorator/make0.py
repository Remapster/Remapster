import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
# west pond: shores from the floor's edge, sides on the walls
wn=P("627,1272 642,1263 652,1273 665,1274 680,1261 709,1263 716,1256 724,1256 730,1249 741,1249 749,1255 762,1258")
we=P("764,1270 778,1279 771,1300 774,1318 772,1335 782,1350 776,1364 772,1382 772,1391 779,1408 764,1419")
ws=P("766,1434 749,1433 740,1439 730,1439 716,1432 709,1425 680,1427 665,1414 652,1415 645,1423 636,1425 627,1414")
ww=P("626,1406 610,1401 598,1407 588,1402 580,1405 554,1404 541,1398 524,1381 508,1364 508,1322 525,1306 541,1289 554,1284 580,1283 589,1287 600,1281 618,1288 626,1282")
isl=P("613,1339 614,1352 624,1363 642,1370 667,1372 689,1390 717,1390 729,1377 736,1357 735,1324 727,1308 714,1297 686,1299 667,1316 642,1318 624,1325")
# stream and pool
s1=P("1033,659 1017,684 1010,690 1000,691 990,684 983,673 962,664 946,671 938,667")
hill=P("935,631 941,620 931,610 906,600 877,602 866,600 858,613 862,628 859,666 871,675")
s2=P("882,674 903,680 908,689 907,712 901,725 902,748 907,762 907,779")
shelf=P("892,786 888,797")
s3=P("894,805 881,818 870,813 859,802 856,788 859,779 872,773 885,747 886,698 880,691 864,690 850,683 839,673 852,645 851,627 844,611 847,595 853,589 869,590 883,584 895,584 911,591 935,590 941,602 955,615 968,614 975,599 984,590 1004,583 1017,589 1029,602 1030,606")
mouth=P("1036,621 1036,647")
def w(i,c,p,l='water'): return f'<path id="{i}" class="{c}" data-layer="{l}" d="{p}"/>'
E='rm-s-water_edge'
def arrow(i,x,y,a): return f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-44}" y="{y-21}" width="112" height="40"'+(f' transform="rotate({a} {x} {y})"' if a else '')+'/>'
add={
'north-chamber':[w('water-stream','rm-f-pond',d(s1+hill+s2+shelf+s3+mouth+P("1035,652"),1)),
 w('shore-stream-east',E,d(s1)),w('shore-stream-south',E,d(s2)),w('shore-stream-west',E,d(s3)),w('shore-stream-mouth',E,d(mouth))],
'west-chamber':[w('water-west-pond','rm-f-pond',d(wn+we+ws+ww,1)),
 w('shore-pond-north',E,d(wn)),w('shore-pond-south',E,d(ws)),w('shore-pond-island',E,d(isl,1))],
'south-tunnels':[arrow('drop-west-ledge',896,1407,0)],
'south-east-tunnels':[arrow('drop-east-ledge',1155,1285,180)],
}
s=open('decor.svg').read()
for g,L in add.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+'\n'.join(L)+'\n',s); assert n==1
open('out/decor.svg','w').write(s)
