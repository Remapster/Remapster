O="504,520 519,499 610,500 701,502 780,511 905,511 1010,505 1110,508 1212,509 1338,505 1468,508 1549,490 1572,512 1578,560 1578,751 1569,801 1573,862 1565,920 1565,998 1556,1035 1562,1070 1555,1145 1565,1200 1562,1262 1554,1290 1571,1370 1566,1451 1577,1490 1575,1523 1500,1555 1400,1552 1282,1553 1027,1556 955,1551 811,1548 750,1543 654,1537 542,1541 506,1530 500,1511 481,1490 484,1440 494,1365 479,1325 477,1275 489,1250 480,1160 494,1095 484,1070 478,1020 488,985 483,915 484,870 501,840 503,735 484,685 474,625 500,590".split()
M="784,851 824,830 858,796 900,788 988,781 1049,780 1126,775 1215,796 1231,833 1272,850 1292,890 1296,950 1308,1020 1297,1068 1295,1145 1271,1180 1266,1207 1209,1260 1165,1275 1100,1270 1012,1279 918,1279 860,1254 832,1226 788,1202 781,1168 796,1096 791,1056 811,1040 810,1003 793,990 796,955 784,940".split()
d=lambda r:'M'+' L'.join(r)+' Z'
g=f'''<g id="henge" data-name="Reisenjima Henge">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d(O)} {d(M[::-1])}"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="{d(O)}"/>
<path id="wall-2" class="rm-s-wall" data-layer="walls" d="{d(M)}"/>
</g>
'''
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
from shapely.geometry import shape,Polygon
import json
P=lambda r:Polygon([tuple(map(int,p.split(','))) for p in r])
f=P(O).difference(P(M)); w=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
for n,a in(('walkable not drawn',w.difference(f)),('drawn not walkable',f.difference(w))):
    print(n,round(a.area/40.96),[(round(x.area/40.96),[round(v) for v in x.bounds]) for x in sorted(getattr(a,'geoms',[a]),key=lambda x:-x.area)[:8]])
for n,r,k in(('outer',O,0),('mound',M,2)):
    g=w if w.geom_type=='Polygon' else w.geoms[0]
    from shapely.geometry import Point
    R=Polygon(([g.exterior]+list(g.interiors))[k])
    A,B=P(r).exterior,R.exterior
    for c in 'px':
        S,T=(A,B) if c=='p' else (B,A)
        L=sorted(((S.interpolate(t).distance(T)/6.4,round(S.interpolate(t).x),round(S.interpolate(t).y)) for t in range(0,int(S.length),4)),reverse=True)
        print(n,c,L[:3])
