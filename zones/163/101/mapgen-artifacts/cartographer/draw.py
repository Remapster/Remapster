import re
from shapely.geometry import Polygon
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# rim clockwise-ish: (area, id, points); each starts where the last ended
rim=[
('tunnel','wall-tc8c32',"1288,1273 1288,1262 1286,1255 1286,1228 1320,1226 1325,1208"),
('tunnel','wall-tunnel-east',"1325,1208 1324,1122 1308,1068 1296,986 1270,932 1243,905 1222,878 1214,851 1214,823 1197,795 1193,769 1202,712"),
('round-chamber','wall-chamber-north-east',"1202,712 1225,687 1226,633 1218,604 1154,534 1065,447 1036,432 1011,419 957,419 930,438 875,452"),
('round-chamber','wall-tf7236',"875,452 848,448 821,431"),
('west-tunnel','wall-west-tunnel',"821,431 793,431 767,423 739,404 693,392 598,393 562,406 528,436 518,461 520,486 530,510 570,522 645,524"),
('west-tunnel','wall-te1685',"645,524 693,520 739,535 764,551"),
('round-chamber','wall-chamber-south-west',"764,551 769,574 743,633 744,690 756,722 820,792 903,873 930,887 957,901 1011,901 1056,873 1087,872"),
('tunnel','wall-tunnel-west',"1087,872 1120,913 1153,959 1165,1000 1172,1050 1178,1110 1190,1150 1190,1208"),
('tunnel','wall-gate-north-west',"1190,1208 1196,1226 1229,1228 1231,1255 1226,1262 1226,1273"),
('south-cave','wall-t34e36',"1226,1273 1226,1284 1231,1291 1230,1319 1197,1321 1172,1335 1156,1338 1140,1356"),
('south-cave','wall-south-cave',"1140,1356 1102,1384 1097,1448 1086,1476 1088,1510 1104,1545 1137,1594 1195,1633 1230,1653 1256,1639 1282,1635 1310,1652 1337,1635 1367,1598 1420,1553 1461,1542 1528,1542 1528,1410 1474,1409 1419,1417"),
('south-cave','wall-te17a0',"1419,1417 1371,1392 1359,1379 1355,1339 1344,1333 1321,1320 1286,1320 1285,1291 1288,1284 1288,1273"),
]
pil=[
('wall-ta24a5',"1146,637 1126,631 1120,606 1130,591 1147,578 1163,588 1178,605 1166,626"),
('wall-t9cc7d',"822,683 842,689 848,714 838,729 821,742 805,732 790,715 802,694"),
('wall-t859eb',"802,626 790,605 805,588 821,578 838,591 848,606 842,631 822,640"),
('wall-pillar-1',"901,500 912,483 928,474 949,478 960,498 951,512 929,524 911,519"),
('wall-pillar-2',"1008,498 1019,478 1038,474 1060,483 1068,500 1057,518 1041,524 1017,512"),
('wall-pillar-3',"901,817 912,802 928,796 950,807 960,822 950,841 927,846 907,836"),
('wall-pillar-4',"1004,822 1014,804 1036,799 1055,805 1064,826 1054,844 1035,853 1014,845"),
('wall-pillar-5',"1121,713 1133,692 1148,684 1165,694 1170,716 1158,739 1141,744 1125,732"),
('wall-column-1',"857,586 866,583 874,587 876,595 870,601 861,600 856,594"),
('wall-column-2',"906,536 914,532 922,536 924,544 918,551 909,551 904,544"),
]
ledge="842,631 859,638 876,629 897,606 919,592 939,566 952,549 963,532 967,518 960,498"
loop=[]
for i,(a,n,s) in enumerate(rim):
    p=P(s); assert P(rim[i-1][2])[-1]==p[0],n
    loop+=p[:-1]
assert Polygon(loop).is_valid
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
def ori(p,cw):
    return p if Polygon(p).exterior.is_ccw==cw else p[::-1]
d=D(ori(loop,True))+' Z'
for n,s in pil:
    assert Polygon(P(s)).is_valid and Polygon(loop).contains(Polygon(P(s))),n
    d+=' '+D(ori(P(s),False))+' Z'
names=[('round-chamber','Round chamber'),('west-tunnel','West tunnel'),('tunnel','Tunnel'),('south-cave','South cave')]
o=''
for a,t in names:
    o+=f'<g id="{a}" data-name="{t}">\n'
    if a=='round-chamber': o+=f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d}"/>\n'
    for b,n,s in rim:
        if a==b: o+=f'<path id="{n}" class="rm-s-wall" data-layer="walls" d="{D(P(s))}"/>\n'
    if a=='round-chamber':
        for n,s in pil: o+=f'<path id="{n}" class="rm-s-wall" data-layer="walls" d="{D(P(s))} Z"/>\n'
        o+=f'<path id="ledge-stage" class="rm-s-wall" data-layer="walls" d="{D(P(ledge))}"/>\n'
    o+='</g>\n'
t=open('out/drawing.svg').read()
t=t[:t.index('</defs>')+7]+'\n'+o+'</svg>\n'
open('out/drawing.svg','w').write(t)
t=open('out/drawing.svg').read(); n=0
def f(m):
    global n
    if re.match(r'wall-t(c8c32|f7236|e1685|34e36|e17a0|a24a5|9cc7d|859eb)$',m[1]): return m[0]
    n+=1; return f'id="wall-{n}"'
t=re.sub(r'id="(wall-[^"]+)"',f,t).replace('ledge-stage','ledge-1')
open('out/drawing.svg','w').write(t)
